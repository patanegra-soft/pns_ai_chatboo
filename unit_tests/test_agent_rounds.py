# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
# Copyright (C) 2026 Patanegra Soft <https://patanegra.com>
"""Chatboo gets twenty rounds on each update, unless a person set another number."""
from __future__ import annotations

import ast
import xml.etree.ElementTree as ET
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
_STAMP = _ROOT / 'common' / 'data' / 'ai_agent_conversational.xml'


def _write_call():
    root = ET.parse(_STAMP).getroot()
    assert root.get('noupdate') in (None, '0'), 'Each update must run it.'
    calls = [f for f in root.iter('function') if f.get('model') == 'ai.agent']
    assert len(calls) == 1
    return calls[0]


def test_only_a_chatboo_on_the_default_moves_to_twenty():
    call = _write_call()
    assert call.get('name') == 'write'
    target, values = list(call.iter('value'))
    domain = ast.literal_eval(target.get('search'))
    assert ('code', '=', 'pns_ai_chatboo') in domain
    assert ('max_agent_rounds', 'in', (0, 10)) in domain, 'A number set by hand stays.'
    assert ast.literal_eval(values.get('eval')) == {'max_agent_rounds': 20}


def test_the_stamp_loads_after_the_seed():
    manifest = (_ROOT / 'stacks' / 'owl1' / 'pns_ai_chatboo' / '__manifest__.py').read_text(encoding='utf-8')
    assert manifest.index('data/ai_agent_data.xml') < manifest.index('data/ai_agent_conversational.xml')
