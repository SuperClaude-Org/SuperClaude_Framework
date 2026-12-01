"""Unit tests for Doctor 2.0 installation diagnostics."""

from __future__ import annotations

import importlib
import importlib.metadata
import importlib.util
import json
import sys
from types import SimpleNamespace
from unittest.mock import MagicMock

from superclaude.cli.diagnostics import installation
from superclaude.cli.diagnostics.models import CheckStatus


class TestPythonVersionCheck:
    def test_supported_python_version(self, monkeypatch):
        monkeypatch.setattr(sys, "version_info", (3, 11, 5, "final", 0))
        res = installation.check_python_version()
        assert res.status == CheckStatus.PASS
        assert "3.11.5" in res.message

    def test_unsupported_python_version(self, monkeypatch):
        monkeypatch.setattr(sys, "version_info", (3, 9, 18, "final", 0))
        res = installation.check_python_version()
        assert res.status == CheckStatus.FAIL
        assert res.passed is False


class TestPackageInstallationCheck:
    def test_editable_installation(self, monkeypatch):
        fake_dist = MagicMock()
        fake_dist.version = "4.3.1"
        fake_dist.read_text.return_value = json.dumps({"dir_info": {"editable": True}})

        monkeypatch.setattr(importlib.metadata, "distribution", lambda name: fake_dist)
        res = installation.check_package_installation()
        assert res.status == CheckStatus.PASS
        assert "editable" in res.message

    def test_standard_installation(self, monkeypatch):
        fake_dist = MagicMock()
        fake_dist.version = "4.3.1"
        fake_dist.read_text.return_value = None

        monkeypatch.setattr(importlib.metadata, "distribution", lambda name: fake_dist)
        res = installation.check_package_installation()
        assert res.status == CheckStatus.PASS
        assert "standard" in res.message

    def test_verified_source_checkout_without_metadata_warns(
        self, tmp_path, monkeypatch
    ):
        repo = tmp_path / "SuperClaude_Framework"
        pkg_dir = repo / "src" / "superclaude"
        pkg_dir.mkdir(parents=True)
        (pkg_dir / "__init__.py").write_text(
            "__version__ = '4.3.1'\n", encoding="utf-8"
        )
        (repo / "pyproject.toml").write_text(
            '[project]\nname = "superclaude"\n', encoding="utf-8"
        )

        fake_pkg = SimpleNamespace(
            __version__="4.3.1", __file__=str(pkg_dir / "__init__.py")
        )
        monkeypatch.setattr(importlib, "import_module", lambda name: fake_pkg)

        def raise_not_found(name):
            raise importlib.metadata.PackageNotFoundError(name)

        monkeypatch.setattr(importlib.metadata, "distribution", raise_not_found)
        res = installation.check_package_installation()
        assert res.status == CheckStatus.WARNING
        assert res.passed is True
        assert "verified source checkout" in res.message.lower()

    def test_unregistered_arbitrary_pythonpath_package_warns_differently(
        self, tmp_path, monkeypatch
    ):
        rogue_dir = tmp_path / "random_pythonpath" / "superclaude"
        rogue_dir.mkdir(parents=True)
        (rogue_dir / "__init__.py").write_text(
            "__version__ = '0.0.0'\n", encoding="utf-8"
        )

        fake_pkg = SimpleNamespace(
            __version__="0.0.0", __file__=str(rogue_dir / "__init__.py")
        )
        monkeypatch.setattr(importlib, "import_module", lambda name: fake_pkg)

        def raise_not_found(name):
            raise importlib.metadata.PackageNotFoundError(name)

        monkeypatch.setattr(importlib.metadata, "distribution", raise_not_found)
        res = installation.check_package_installation()
        assert res.status == CheckStatus.WARNING
        assert "unregistered package" in res.message.lower()
        assert "verified source checkout" not in res.message.lower()

    def test_missing_package_fails(self, monkeypatch):
        def raise_import_error(name):
            raise ImportError("No module named 'superclaude'")

        monkeypatch.setattr(importlib, "import_module", raise_import_error)
        res = installation.check_package_installation()
        assert res.status == CheckStatus.FAIL
        assert res.passed is False

    def test_unexpected_runtime_error_during_import_fails_safely(self, monkeypatch):
        def raise_runtime_error(name):
            raise RuntimeError("broken init")

        monkeypatch.setattr(importlib, "import_module", raise_runtime_error)
        res = installation.check_package_installation()
        assert res.status == CheckStatus.FAIL
        assert res.passed is False
        assert "RuntimeError" in res.details[0]


class TestDependenciesCheck:
    def test_missing_dependency_fails(self, monkeypatch):
        orig_find_spec = importlib.util.find_spec

        def fake_find_spec(name):
            if name == "rich":
                return None
            return orig_find_spec(name)

        monkeypatch.setattr(importlib.util, "find_spec", fake_find_spec)
        res = installation.check_dependencies()
        assert res.status == CheckStatus.FAIL
        assert "rich" in res.message


class TestPytestPluginCheck:
    def test_exact_entry_point_passes_without_loading(self, monkeypatch):
        load_mock = MagicMock(
            side_effect=AssertionError("ep.load() must never be called")
        )
        ep = SimpleNamespace(
            name="superclaude",
            value="superclaude.pytest_plugin",
            load=load_mock,
        )
        monkeypatch.setattr(
            importlib.metadata,
            "entry_points",
            lambda group=None: [ep] if group == "pytest11" else [],
        )
        res = installation.check_pytest_plugin()
        assert res.status == CheckStatus.PASS
        assert "registration only" in res.message.lower()
        load_mock.assert_not_called()

    def test_wrong_entry_point_name_not_accepted(self, monkeypatch):
        ep = SimpleNamespace(
            name="other_plugin",
            value="superclaude.pytest_plugin",
            load=MagicMock(side_effect=AssertionError("must not load")),
        )
        monkeypatch.setattr(
            importlib.metadata,
            "entry_points",
            lambda group=None: [ep] if group == "pytest11" else [],
        )
        monkeypatch.setattr(
            importlib.metadata, "distribution", lambda name: MagicMock()
        )
        res = installation.check_pytest_plugin()
        assert res.status == CheckStatus.FAIL

    def test_wrong_module_target_fails(self, monkeypatch):
        ep = SimpleNamespace(
            name="superclaude",
            value="evil.plugin",
            load=MagicMock(side_effect=AssertionError("must not load")),
        )
        monkeypatch.setattr(
            importlib.metadata,
            "entry_points",
            lambda group=None: [ep] if group == "pytest11" else [],
        )
        res = installation.check_pytest_plugin()
        assert res.status == CheckStatus.FAIL
        assert "unexpected target" in res.message.lower()

    def test_malicious_superclaude_prefix_entry_point_ignored(self, monkeypatch):
        ep = SimpleNamespace(
            name="evil",
            value="superclaude.evil_plugin",
            load=MagicMock(side_effect=AssertionError("must not load")),
        )
        monkeypatch.setattr(
            importlib.metadata,
            "entry_points",
            lambda group=None: [ep] if group == "pytest11" else [],
        )
        monkeypatch.setattr(
            importlib.metadata, "distribution", lambda name: MagicMock()
        )
        res = installation.check_pytest_plugin()
        assert res.status == CheckStatus.FAIL
        ep.load.assert_not_called()

    def test_unrelated_distribution_owning_exact_entry_point_fails(self, monkeypatch):
        load_mock = MagicMock(side_effect=AssertionError("must not load"))
        ep = SimpleNamespace(
            name="superclaude",
            value="superclaude.pytest_plugin",
            dist=SimpleNamespace(name="unrelated-pkg"),
            load=load_mock,
        )
        monkeypatch.setattr(
            importlib.metadata,
            "entry_points",
            lambda group=None: [ep] if group == "pytest11" else [],
        )
        res = installation.check_pytest_plugin()
        assert res.status == CheckStatus.FAIL
        assert "unrelated distribution" in res.message.lower()
        load_mock.assert_not_called()

    def test_missing_entry_point_in_source_checkout_warns(self, monkeypatch):
        monkeypatch.setattr(importlib.metadata, "entry_points", lambda group=None: [])

        def raise_not_found(name):
            raise importlib.metadata.PackageNotFoundError(name)

        monkeypatch.setattr(importlib.metadata, "distribution", raise_not_found)
        res = installation.check_pytest_plugin()
        assert res.status == CheckStatus.WARNING
        assert res.passed is True

    def test_broken_metadata_fails(self, monkeypatch):
        def raise_runtime_error(group=None):
            raise RuntimeError("corrupt metadata")

        monkeypatch.setattr(importlib.metadata, "entry_points", raise_runtime_error)
        res = installation.check_pytest_plugin()
        assert res.status == CheckStatus.FAIL
