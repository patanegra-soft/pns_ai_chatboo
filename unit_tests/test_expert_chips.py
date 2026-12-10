# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
# Copyright (C) 2026 Patanegra Soft <https://patanegra.com>
"""Expert chips: picked on the session, sent to the engine on every turn."""
from __future__ import annotations

from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
_SESSION = (_ROOT / 'common' / 'models' / 'chatboo_session.py').read_text(encoding='utf-8')
_REQUEST = (_ROOT / 'common' / 'models' / 'chatboo_async_request.py').read_text(encoding='utf-8')
_STACKS = ('owl1', 'owl2', 'owl3')


def _method(src, name):
    return src.split('    def %s(' % name, 1)[1].split('\n    def ', 1)[0]


def test_a_sentence_asks_for_an_expert_through_the_decision_chain():
    asked = _method(_SESSION, '_experts_asked')
    decision = _method(_SESSION, '_expert_decision')
    assert "self.env['ai.context'].expert_catalog()" in asked
    assert 're.escape(' in asked
    assert "self.env['ai.execution.engine']._choose(" in decision
    assert 'decision_min_confidence' in decision
    assert 'choice in choices' in decision
    assert 'self.set_experts(' in asked
    assert 'sudo' not in asked + decision


def test_a_sentence_switches_off_a_chip_without_naming_it():
    asked = _method(_SESSION, '_experts_asked')
    off = _method(_SESSION, '_experts_switched_off')
    assert "held = [e for e in catalog if e['code'] in picked]" in asked
    assert 'self._experts_switched_off(text, held, agent_code)' in asked
    assert "'removed': [e['label'] for e in removed]" in asked
    assert off.count('self._expert_decision(') == 1
    assert 'for e in held:' in off
    assert '_EXPERTS_ALL' in off


def test_no_cap_on_how_many_experts_a_sentence_reaches():
    assert '_EXPERTS_ASKED_MAX' not in _SESSION
    local = _method(_REQUEST, '_process').split(
        "if experts_asked and experts_asked['only']:", 1)[1].split('return', 1)[0]
    assert "_('Expert off: %s.')" in local


def test_only_the_expert_is_answered_without_the_model():
    process = _method(_REQUEST, '_process')
    ask = process.index('self.session_id._experts_asked(')
    assert ask < process.index('expert_codes = self.session_id._expert_codes()')
    local = process.split("if experts_asked and experts_asked['only']:", 1)[1]
    local = local.split('return', 1)[0]
    assert "'local_ack': True" in local
    assert "'experts': experts_asked['experts']" in local
    assert process.index("experts_asked['only']") < process.index('engine.run_stream(')
    assert "done_meta = dict(done_meta or {}, experts=experts_asked['experts'])" in process


def test_the_done_event_refreshes_the_chips():
    for st in _STACKS:
        name = 'chatboo_component_v2.js' if st == 'owl1' else 'chatboo_app.js'
        js = _stack(st, 'static', 'src', 'js', name)
        assert 'if (Array.isArray(evt.experts)) {' in js, st


def _stack(st, *parts):
    return (_ROOT / 'stacks' / st / 'pns_ai_chatboo' / Path(*parts)).read_text(encoding='utf-8')


def test_turn_sends_the_session_experts():
    assert 'expert_codes = self.session_id._expert_codes()' in _REQUEST
    assert 'expert_codes=expert_codes,' in _REQUEST


def test_session_keeps_only_experts_the_owner_can_pick():
    body = _SESSION.split('def set_experts', 1)[1].split('\n    def ', 1)[0]
    assert "expert_catalog()" in body
    assert 'if c in known' in body
    assert 'sudo' not in body


def test_a_chip_the_owner_may_no_longer_pick_does_not_reach_the_turn():
    body = _SESSION.split('def _expert_codes', 1)[1].split('\n    def ', 1)[0]
    assert "expert_catalog()" in body
    assert 'if c in known' in body


def test_routes_work_on_own_session_only():
    for st in _STACKS:
        ctl = _stack(st, 'controllers', 'chatboo.py')
        route = ctl.split("'/chatboo/sessions/experts'", 1)[1].split('@http.route', 1)[0]
        assert 'self._own_session(session_id)' in route
        assert 'self._user_may_use_chatboo()' in route
        assert "'experts': session.experts_payload()" in ctl


def test_every_stack_paints_the_chips():
    for st, js, tpl in (
        ('owl1', 'chatboo_component_v2.js', 'chatboo_component_v2.js'),
        ('owl2', 'chatboo_app.js', None),
        ('owl3', 'chatboo_app.js', None),
    ):
        code = _stack(st, 'static', 'src', 'js', js)
        view = code if tpl else _stack(st, 'static', 'src', 'xml', 'chatboo_app.xml')
        assert '/chatboo/experts' in code
        assert '/chatboo/sessions/experts' in code
        assert 'o_chatboo_expert_chip' in view
        assert '_removeExpert(exp.code)' in view
