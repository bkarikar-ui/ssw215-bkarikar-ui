from unittest.mock import MagicMock, patch

from github_service import fetch_readme


def test_fetch_readme_returns_at_most_4000_characters():
    fake_readme = "x" * 5000
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.text = fake_readme

    with patch("github_service.requests.get", return_value=mock_response):
        result = fetch_readme("owner", "repo")

    assert len(result) == 4000