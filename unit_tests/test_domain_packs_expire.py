# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
# Copyright (C) 2026 Patanegra Soft <https://patanegra.com>
"""Packs a turn left do not ride into a session picked up the next day.

They age out with the same TTL as the cached rows; a pack that came in for
one sentence stuck for a whole day of «same subject» answers before.
"""
from __future__ import annotations

from pathlib import Path

_COMMON = Path(__file__).resolve().parents[1] / 'common' / 'models'
_SESSION = (_COMMON / 'chatboo_session.py').read_text(encoding='utf-8')
_REQUEST = (_COMMON / 'chatboo_async_request.py').read_text(encoding='utf-8')


def _body(src, name):
    return src.split('def %s' % name, 1)[1].split('\n    def ', 1)[0]


def test_packs_are_saved_with_their_time():
    assert 'last_domain_date = fields.Datetime(' in _SESSION
    save = _REQUEST.split("'last_domain_codes': (", 1)[1].split('})', 1)[0]
    assert "'last_domain_date': (" in save
    assert 'fields.Datetime.now() if domain_codes else False' in save


def test_old_packs_are_not_carried():
    body = _body(_SESSION, 'get_last_domain_payload')
    assert 'ttl = self._query_data_ttl_hours()' in body
    assert 'not self.last_domain_date' in body
    assert body.index('timedelta(hours=ttl)') < body.index('parse_domain_ages(')
