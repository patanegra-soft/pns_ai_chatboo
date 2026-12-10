# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
# Copyright (C) 2026 Patanegra Soft <https://patanegra.com>
"""A reply is never read as CSV: prose with commas stays prose."""
from __future__ import annotations

from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
_STACKS = ('owl1', 'owl2', 'owl3')


def _formatters(st):
    return (_ROOT / 'stacks' / st / 'pns_ai_chatboo' / 'static' / 'src' / 'js'
            / 'chatboo_formatters.js').read_text(encoding='utf-8')


def test_formatters_do_not_guess_csv():
    for st in _STACKS:
        js = _formatters(st)
        assert 'looksLikeCsv' not in js, st
        assert 'formatCSV' not in js, st
