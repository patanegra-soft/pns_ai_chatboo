# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
# Copyright (C) 2026 Patanegra Soft <https://patanegra.com>
"""Chatboo jobs: users read their own, the server creates them (PNS-55)."""
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
_CSV = (_ROOT / 'common' / 'security' / 'ir.model.access.csv').read_text(encoding='utf-8')
_RULES = (_ROOT / 'common' / 'security' / 'security.xml').read_text(encoding='utf-8')
_JOB = (_ROOT / 'common' / 'models' / 'chatboo_async_request.py').read_text(encoding='utf-8')
_SESSION = (_ROOT / 'common' / 'models' / 'chatboo_session.py').read_text(encoding='utf-8')


def test_async_request_acl_is_read_only_for_users():
    line = [l for l in _CSV.splitlines() if 'model_chatboo_async_request' in l][0]
    assert line.rstrip().endswith(',1,0,0,0')


def test_async_request_rule_is_read_only():
    rule = _RULES.split('chatboo_async_request_user_rule', 1)[1].split('</record>', 1)[0]
    assert '<field name="perm_write" eval="False"/>' in rule
    assert '<field name="perm_create" eval="False"/>' in rule


def test_jobs_are_created_by_the_server():
    body = _JOB.split('def _enqueue', 1)[1].split('def _on_crash', 1)[0]
    assert 'self.sudo().create({' in body


def test_the_worker_writes_jobs_as_the_server():
    process = _JOB.split('    def _process(self):', 1)[1].split('\n    def ', 1)[0]
    assert "self.sudo().write({'state': 'running'" in process
    finalize = _JOB.split('    def _finalize(', 1)[1].split('\n    def ', 1)[0]
    assert 'job.sudo().write(vals)' in finalize
    assert 'job.sudo().write(_write)' in finalize
    assert "job.sudo().write({'state': 'error', 'error': error})" in finalize
    assert 'job.write(' not in finalize.replace('job.sudo().write(', '')
    cancel = _JOB.split('    def _cancel_pending(', 1)[1].split('\n    def ', 1)[0]
    reclaim = _JOB.split('    def _reclaim_one(', 1)[1].split('\n    def ', 1)[0]
    assert 'self.sudo().write({' in cancel
    assert 'self.sudo().write({' in reclaim


def test_an_ai_admin_reads_every_chat_row_and_writes_none():
    for model in ('session', 'async_request', 'canvas_job'):
        rule = _RULES.split('id="chatboo_%s_admin_read_rule"' % model, 1)[1].split(
            '</record>', 1)[0]
        assert "[(1, '=', 1)]" in rule
        assert "ref('pns_ai_mcp.group_ai_admin')" in rule
        assert '<field name="perm_read" eval="True"/>' in rule
        for perm in ('write', 'create', 'unlink'):
            assert '<field name="perm_%s" eval="False"/>' % perm in rule


def test_the_chat_lists_only_its_own_rows_whoever_may_read_more():
    """The admin's read rule must not put other people's chats in their sidebar."""
    history = _SESSION.split('    def get_user_sessions(self):', 1)[1].split('\n    def ', 1)[0]
    assert "('user_id', '=', self.env.user.id)" in history
    for stack in ('owl1', 'owl2', 'owl3'):
        ctrl = (_ROOT / 'stacks' / stack / 'pns_ai_chatboo' / 'controllers'
                / 'chatboo.py').read_text(encoding='utf-8')
        for query in ("request.env['chatboo.session'].search([",
                      "request.env['chatboo.canvas.job'].search([",
                      "request.env['chatboo.async.request'].search(["):
            for body in ctrl.split(query)[1:]:
                assert "('user_id', '=', request.env.uid)" in body[:200]
        for name in ('            domain = [', '            run_domain = ['):
            body = ctrl.split(name, 1)[1][:120]
            assert "('user_id', '=', request.env.uid)" in body


def test_recover_chips_checks_the_owner():
    body = _SESSION.split('def recover_orphan_download_chips', 1)[1].split(
        'def append_local_ack', 1)[0]
    assert 'self.user_id.id != self.env.uid' in body
    assert 'return []' in body
