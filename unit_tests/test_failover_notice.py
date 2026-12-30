# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
# Copyright (C) 2026 Patanegra Soft <https://patanegra.com>
"""When a backup provider answers, the bubble says so, live and after a reload."""
from pathlib import Path

import pytest

_ROOT = Path(__file__).resolve().parents[1]
_KEY = 'failover_notice'


def _read(*parts):
    return _ROOT.joinpath(*parts).read_text(encoding='utf-8')


def test_the_worker_keeps_the_notice_for_both_clients():
    saved = _read('common', 'models', 'chatboo_async_request.py').split(
        'def _save_to_session', 1)[1]
    assert saved.count("'%s': _dm.get('%s') or ''" % (_KEY, _KEY)) == 2


def test_owl1_paints_it_live_and_from_history():
    js = _read('stacks', 'owl1', 'pns_ai_chatboo', 'static', 'src', 'js',
               'chatboo_component_v2.js')
    assert js.count('%s: __meta.%s' % (_KEY, _KEY)) == 2
    assert 't-esc="msg.model_details.%s"' % _KEY in js


@pytest.mark.parametrize('stack,out', [('owl2', 't-esc'), ('owl3', 't-out')])
def test_owl2_and_owl3_paint_it(stack, out):
    xml = _read('stacks', stack, 'pns_ai_chatboo', 'static', 'src', 'xml',
                'chatboo_app.xml')
    assert 't-if="msg.meta.%s"' % _KEY in xml
    assert '%s="msg.meta.%s"' % (out, _KEY) in xml
