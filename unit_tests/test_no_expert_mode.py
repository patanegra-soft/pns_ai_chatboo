# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
# Copyright (C) 2026 Patanegra Soft <https://patanegra.com>
"""No expert chips: a pack enters a turn through the question, like any other."""
from __future__ import annotations

from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
_STACKS = ('owl1', 'owl2', 'owl3')


def _sources():
    yield _ROOT / 'common' / 'models' / 'chatboo_session.py'
    yield _ROOT / 'common' / 'models' / 'chatboo_async_request.py'
    for stack in _STACKS:
        addon = _ROOT / 'stacks' / stack / 'pns_ai_chatboo'
        yield addon / 'controllers' / 'chatboo.py'
        for ext in ('js', 'xml', 'css'):
            yield from (addon / 'static' / 'src').rglob('*.%s' % ext)


def _without_fossil_list(text):
    """The source minus the ``_FOSSIL_COLUMNS`` line, which names what ``init`` drops."""
    return '\n'.join(
        line for line in text.split('\n')
        if not line.lstrip().startswith('_FOSSIL_COLUMNS = ')
    )


def test_no_expert_chip_route_field_or_switch():
    for path in _sources():
        text = _without_fossil_list(path.read_text(encoding='utf-8'))
        for needle in ('/chatboo/experts', 'expert_codes', '_experts_asked',
                       'pickedExperts', 'o_chatboo_expert'):
            assert needle not in text, '%s still has %s' % (path, needle)


def test_the_expert_column_is_dropped_on_update():
    """Odoo 14 runs no leftover migration: ``init`` drops the column on ``-u``."""
    text = (_ROOT / 'common' / 'models' / 'chatboo_session.py').read_text(
        encoding='utf-8')
    fossils = text.split('_FOSSIL_COLUMNS = ', 1)[1].split('\n', 1)[0]
    assert "'expert_codes'" in fossils
