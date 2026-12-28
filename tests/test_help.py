import sys
from unittest.mock import patch

import pytest


@pytest.mark.parametrize("flag", ["-h", "--help"])
def test_help_without_github(flag, monkeypatch, tmp_path, capsys):
    monkeypatch.delenv("GITHUB_TOKEN", raising=False)
    monkeypatch.setattr(sys, "argv", ["oss-stats", flag])
    with (
        patch("platformdirs.user_config_dir", return_value=str(tmp_path)),
        patch("github.Github.get_organization") as lookup,
    ):
        from oss_stats.cli import cli

        with pytest.raises(SystemExit) as result:
            cli()

    assert result.value.code == 0
    assert "--resources" in capsys.readouterr().out
    assert not (tmp_path / "config.toml").exists()
    lookup.assert_not_called()
