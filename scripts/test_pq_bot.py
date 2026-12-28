#!/usr/bin/env python3
"""Unit tests for the pq-doctor bot."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "pq-bot"))

import pq_bot  # noqa: E402


def make_index() -> dict:
    return {
        "schema": "postquantumindex.verdicts",
        "schema_version": "1.0",
        "generated_at": "2026-12-28T00:01:01Z",
        "products": [
            {
                "id": "nginx",
                "name": "nginx",
                "url": "https://postquantumindex.org/nginx/",
                "versions": [
                    {
                        "version": "1.31",
                        "state": "ready",
                        "headline": "PQ ready by default",
                        "key_exchange": "X25519MLKEM768",
                        "url": "https://postquantumindex.org/nginx/1.31/",
                        "variants": [
                            {"variant": "debian", "state": "ready", "case_key": "nginx/1.31/server/default/debian", "evidence_url": "https://postquantumindex.org/nginx/1.31/#case-nginx-1.31-server-default-debian"}
                        ],
                    },
                    {
                        "version": "1.27",
                        "state": "not_ready",
                        "headline": "Not PQ ready",
                        "key_exchange": "X25519",
                        "url": "https://postquantumindex.org/nginx/1.27/",
                        "variants": [
                            {"variant": "debian", "state": "not_ready", "case_key": "nginx/1.27/server/default/debian", "evidence_url": "https://postquantumindex.org/nginx/1.27/#case-nginx-1.27-server-default-debian"}
                        ],
                    },
                ],
                "cases": [
                    {"key": "nginx/1.31/server/default/debian", "receipt_url": "https://postquantumindex.org/data/signed/results/nginx-1.31-server-default-debian.json"}
                ],
            },
            {
                "id": "postgresql",
                "name": "PostgreSQL",
                "url": "https://postquantumindex.org/postgresql/",
                "versions": [
                    {"version": "18", "state": "after_config", "headline": "PQ ready after configuration", "key_exchange": "X25519MLKEM768", "url": "https://postquantumindex.org/postgresql/18/", "variants": []},
                    {"version": "17", "state": "not_ready", "headline": "Not PQ ready", "key_exchange": "secp256r1", "url": "https://postquantumindex.org/postgresql/17/", "variants": []},
                ],
                "cases": [],
            },
            {
                "id": "node",
                "name": "Node.js",
                "url": "https://postquantumindex.org/node/",
                "versions": [
                    {"version": "24", "state": "ready", "headline": "PQ ready by default", "key_exchange": "X25519MLKEM768", "url": "https://postquantumindex.org/node/24/", "variants": []},
                    {"version": "23", "state": "not_ready", "headline": "Not PQ ready", "key_exchange": "X25519", "url": "https://postquantumindex.org/node/23/", "variants": []},
                ],
                "cases": [],
            },
            {
                "id": "rust",
                "name": "rustls",
                "url": "https://postquantumindex.org/rust/",
                "versions": [
                    {"version": "0.23", "state": "ready", "headline": "PQ ready by default", "key_exchange": "X25519MLKEM768", "url": "https://postquantumindex.org/rust/0.23/", "variants": []},
                    {"version": "0.22", "state": "not_ready", "headline": "Not PQ ready", "key_exchange": "X25519", "url": "https://postquantumindex.org/rust/0.22/", "variants": []},
                ],
                "cases": [],
            },
            {
                "id": "python",
                "name": "Python",
                "url": "https://postquantumindex.org/python/",
                "versions": [
                    {"version": "3.12", "state": "ready", "headline": "PQ ready by default", "key_exchange": "X25519MLKEM768", "url": "https://postquantumindex.org/python/3.12/", "variants": []},
                ],
                "cases": [],
            },
            {
                "id": "go",
                "name": "Go",
                "url": "https://postquantumindex.org/go/",
                "versions": [
                    {"version": "1.24", "state": "ready", "headline": "PQ ready by default", "key_exchange": "X25519MLKEM768", "url": "https://postquantumindex.org/go/1.24/", "variants": []},
                ],
                "cases": [],
            },
            {
                "id": "php",
                "name": "PHP",
                "url": "https://postquantumindex.org/php/",
                "versions": [
                    {"version": "8.4", "state": "ready", "headline": "PQ ready by default", "key_exchange": "X25519MLKEM768", "url": "https://postquantumindex.org/php/8.4/", "variants": []},
                ],
                "cases": [],
            },
            {
                "id": "ruby",
                "name": "Ruby",
                "url": "https://postquantumindex.org/ruby/",
                "versions": [
                    {"version": "3.4", "state": "ready", "headline": "PQ ready by default", "key_exchange": "X25519MLKEM768", "url": "https://postquantumindex.org/ruby/3.4/", "variants": []},
                ],
                "cases": [],
            },
        ],
    }


def git(repo: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True)


def make_repo(files: dict[str, str]) -> tuple[tempfile.TemporaryDirectory, Path]:
    tmp = tempfile.TemporaryDirectory()
    repo = Path(tmp.name)
    git(repo, "init", "-q", "-b", "main")
    git(repo, "config", "user.name", "test")
    git(repo, "config", "user.email", "test@example.invalid")
    for name, text in files.items():
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "base")
    return tmp, repo


class PqBotTests(unittest.TestCase):
    def setUp(self):
        self.tmp_index = tempfile.TemporaryDirectory()
        self.index_path = Path(self.tmp_index.name) / "index.json"
        self.index_path.write_text(json.dumps(make_index()), encoding="utf-8")
        self.index = pq_bot.load_index(str(self.index_path))

    def tearDown(self):
        self.tmp_index.cleanup()

    def test_config_parser_and_example(self):
        cfg = pq_bot.parse_simple_yaml((ROOT / "examples" / "pq-bot.yml").read_text())
        self.assertEqual(cfg["version"], 1)
        self.assertTrue(cfg["comment"]["enabled"])
        self.assertEqual(cfg["comment"]["fail-on"], "never")
        self.assertTrue(cfg["upgrade"]["enabled"])
        self.assertEqual(cfg["upgrade"]["labels"], ["pq-upgrade"])
        self.assertIn("Dockerfile", cfg["upgrade"]["paths"])

    def test_parses_dockerfile_and_lockfiles(self):
        artifacts = pq_bot.parse_file(
            self.index,
            "Dockerfile",
            "FROM nginx:1.27\nFROM postgres:17\n",
        )
        self.assertEqual([a.ref for a in artifacts], ["nginx:1.27", "postgres:17"])
        self.assertEqual(artifacts[0].state, "not_ready")
        self.assertEqual(artifacts[1].state, "not_ready")
        self.assertEqual(pq_bot.parse_file(self.index, "package.json", '{"engines":{"node":">=24.1"}}')[0].product_id, "node")
        self.assertEqual(pq_bot.parse_file(self.index, "package-lock.json", '{"packages":{"":{"engines":{"node":"23.1.0"}}}}')[0].state, "not_ready")
        self.assertEqual(pq_bot.parse_file(self.index, "pyproject.toml", 'requires-python = ">=3.12"\n')[0].product_id, "python")
        self.assertEqual(pq_bot.parse_file(self.index, "go.mod", "module x\n\ngo 1.24\n")[0].product_id, "go")
        self.assertEqual(pq_bot.parse_file(self.index, "Cargo.lock", '[[package]]\nname = "rustls"\nversion = "0.22.1"\n')[0].product_id, "rust")
        self.assertEqual(pq_bot.parse_file(self.index, "composer.json", '{"require":{"php":"^8.4"}}')[0].product_id, "php")
        self.assertEqual(pq_bot.parse_file(self.index, "Gemfile", 'ruby "3.4.1"\n')[0].product_id, "ruby")
        self.assertEqual(pq_bot.parse_file(self.index, "requirements.txt", "python==3.12\n")[0].product_id, "python")

    def test_comment_rows_detect_improvement_and_evidence(self):
        tmp, repo = make_repo({"Dockerfile": "FROM nginx:1.27\n"})
        try:
            base = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()
            (repo / "Dockerfile").write_text("FROM nginx:1.31\n", encoding="utf-8")
            git(repo, "add", "Dockerfile")
            git(repo, "commit", "-q", "-m", "bump")
            head = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()
            rows = pq_bot.build_comment_rows(self.index, repo, base, head, ["Dockerfile"])
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["before_state"], "not_ready")
            self.assertEqual(rows[0]["after_state"], "ready")
            self.assertEqual(rows[0]["change"], "improved")
            self.assertIn("nginx/1.31", rows[0]["evidence_url"])
            self.assertIn("signed/results/nginx-1.31", rows[0]["receipt_url"])
            body = pq_bot.render_comment(self.index, rows, False, "never")
            self.assertIn(pq_bot.COMMENT_MARKER, body)
            self.assertIn("improved", body)
            self.assertIn("X25519MLKEM768", body)
            self.assertFalse(pq_bot.gate_failed(rows, "not-ready"))
        finally:
            tmp.cleanup()

    def test_gate_and_regression(self):
        rows = [{"before_state": "ready", "after_state": "not_ready", "change": "regressed", "after_state": "not_ready"}]
        self.assertTrue(pq_bot.gate_failed(rows, "regression"))
        self.assertTrue(pq_bot.gate_failed(rows, "not-ready"))
        self.assertFalse(pq_bot.gate_failed(rows, "never"))

    def test_upgrade_planner_and_apply(self):
        tmp, repo = make_repo(
            {
                "Dockerfile": "FROM nginx:1.27-alpine\nFROM postgres:17\nFROM bitnami/nginx:1.27\nFROM nginx:1.27@sha256:abc\n",
            }
        )
        try:
            config = {
                "upgrade": {
                    "enabled": True,
                    "labels": ["pq-upgrade"],
                    "ignore": [],
                    "paths": ["Dockerfile"],
                    "max-prs": 5,
                }
            }
            proposals = pq_bot.plan_upgrades(self.index, repo, config)
            self.assertEqual(len(proposals), 1)
            proposal = proposals[0]
            self.assertEqual(proposal.product_id, "nginx")
            self.assertEqual(proposal.old_version, "1.27")
            self.assertEqual(proposal.new_version, "1.31")
            self.assertEqual(proposal.new_tag, "1.31-alpine")
            self.assertEqual(len(proposal.files), 1)
            self.assertEqual(proposal.files[0].line_no, 1)
            self.assertTrue(pq_bot.apply_upgrade(repo, proposal))
            self.assertIn("FROM nginx:1.31-alpine", (repo / "Dockerfile").read_text())
            self.assertIn("FROM postgres:17", (repo / "Dockerfile").read_text())
            body = pq_bot.render_pr_body(proposal, self.index)
            self.assertIn("1.31-alpine", body)
            self.assertIn("Not PQ ready", body)
            self.assertIn("X25519MLKEM768", body)
        finally:
            tmp.cleanup()

    def test_upgrade_manifest_and_cargo_lock_skip(self):
        tmp, repo = make_repo(
            {
                "package.json": '{\n  "engines": {\n    "node": ">=23.1.0"\n  }\n}\n',
                "Cargo.lock": '[[package]]\nname = "rustls"\nversion = "0.22.1"\n',
            }
        )
        try:
            config = {
                "upgrade": {
                    "enabled": True,
                    "labels": [],
                    "ignore": [],
                    "paths": ["package.json", "Cargo.lock"],
                    "max-prs": 5,
                }
            }
            proposals = pq_bot.plan_upgrades(self.index, repo, config)
            self.assertEqual([p.product_id for p in proposals], ["node"])
            proposal = proposals[0]
            self.assertEqual(proposal.old_version, "23")
            self.assertEqual(proposal.new_version, "24")
            self.assertTrue(pq_bot.apply_upgrade(repo, proposal))
            self.assertIn('"node": ">=24"', (repo / "package.json").read_text())
            self.assertIn("node", pq_bot.render_pr_body(proposal, self.index))
        finally:
            tmp.cleanup()

    def test_dry_run_comment_cli(self):
        tmp, repo = make_repo({"Dockerfile": "FROM nginx:1.27\n"})
        try:
            base = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()
            (repo / "Dockerfile").write_text("FROM nginx:1.31\n", encoding="utf-8")
            git(repo, "add", "Dockerfile")
            git(repo, "commit", "-q", "-m", "bump")
            head = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()
            import io
            from contextlib import redirect_stdout

            out = io.StringIO()
            with redirect_stdout(out):
                code = pq_bot.main([
                    "--mode", "comment",
                    "--repo-dir", str(repo),
                    "--config", ".github/pq.yml",
                    "--index-source", str(self.index_path),
                    "--base-ref", base,
                    "--head-ref", head,
                    "--changed-files", "Dockerfile",
                    "--dry-run",
                ])
            self.assertEqual(code, 0)
            self.assertIn("PQ Doctor Bot", out.getvalue())
            self.assertIn("nginx/1.31", out.getvalue())
        finally:
            tmp.cleanup()


if __name__ == "__main__":
    unittest.main()
