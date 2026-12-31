"""Tests for settings placed under an instance."""

import pytest

from rangarr.config_parser import parse_config


@pytest.mark.parametrize(
    'overrides',
    [
        {'missing_batch_size': 5},
        {'active_hours': '01:00-02:00'},
        {'interval': 600},
        {'upgrade_batch_size': 0, 'stagger_interval_seconds': 120, 'interleave_types': False},
    ],
)
def test_parse_config_rejects_global_only_instance_settings(overrides: dict) -> None:
    """Test a setting that only works under global is rejected on an instance, by name."""
    instance = {'type': 'radarr', 'url': 'http://radarr', 'api_key': 'YOUR_API_KEY', 'enabled': True, **overrides}
    with pytest.raises(ValueError) as error:
        parse_config({'instances': {'radarr-main': instance}})
    assert "Instance 'radarr-main' sets global-only settings" in str(error.value)
    for setting in overrides:
        assert setting in str(error.value)
