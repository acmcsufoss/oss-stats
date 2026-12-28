from unittest.mock import Mock, patch

import pytest


@pytest.mark.parametrize(
    "answers",
    [
        [None],
        [["Quit"]],
        [["refetch"], None],
        [["refetch"], ["commits", "Quit"]],
    ],
)
def test_quit_stops_before_fetch(monkeypatch, answers):
    monkeypatch.setenv("GITHUB_TOKEN", "test-token")
    with patch("github.Github.get_organization"):
        from oss_stats import cli

    monkeypatch.setattr("sys.argv", ["oss-stats"])
    fetch = Mock()
    with (
        patch.object(cli.questionary, "checkbox") as checkbox,
        patch.dict(cli.STAT_HANDLERS["commits"], fetch=fetch),
    ):
        checkbox.return_value.ask.side_effect = answers
        cli.cli()
        assert checkbox.call_count == len(answers)
        fetch.assert_not_called()
