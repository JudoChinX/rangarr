"""Tests specific to the LidarrClient implementation."""

from unittest.mock import MagicMock

from tests.builders import ClientBuilder


def test_lidarr_fetch_quality_profile_cutoffs_returns_empty() -> None:
    """Test LidarrClient._fetch_quality_profile_cutoffs always returns {} without HTTP calls."""
    client = ClientBuilder().lidarr().build()
    client.session.get = MagicMock()
    result = client._fetch_quality_profile_cutoffs()
    assert result == {}
    client.session.get.assert_not_called()


def test_lidarr_get_record_tags() -> None:
    """Test LidarrClient._get_record_tags reads tags from the nested artist, not the album."""
    client = ClientBuilder().lidarr().build()
    assert client._get_record_tags({'artist': {'tags': [1, 2]}}) == [1, 2]
    assert client._get_record_tags({'tags': [9], 'artist': {'artistName': 'Test Artist'}}) == []
    assert client._get_record_tags({'artist': None}) == []
    assert client._get_record_tags({}) == []


def test_lidarr_tag_filtering_uses_artist_tags() -> None:
    """Test LidarrClient include and exclude filters match against the artist's tags."""
    client = ClientBuilder().lidarr().build()
    record = {'id': 1, 'title': 'Test Album', 'artist': {'artistName': 'Test Artist', 'tags': [4]}}

    client._exclude_tag_ids = {4}
    assert client._is_tag_filtered_out(record) is True

    client._exclude_tag_ids = set()
    client._include_tag_ids = {4}
    assert client._is_tag_filtered_out(record) is False

    client._include_tag_ids = {7}
    assert client._is_tag_filtered_out(record) is True
