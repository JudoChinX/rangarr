"""Tests for the minimum run interval enforced by config_parser.py."""

import re

import pytest

from rangarr.config_parser import parse_config

_BASE_INSTANCE = {
    'type': 'radarr',
    'host': 'http://test',
    'api_key': 'testkey',
    'enabled': True,
}

_interval_rejects_too_small_values_cases = {
    'interval_sub_60': {
        'global_settings': {'interval': 59},
        'expected_error': "'global.interval' must be at least 60 seconds.",
    },
    'interval_zero': {
        'global_settings': {'interval': 0},
        'expected_error': "'global.interval' must be at least 60 seconds.",
    },
    'run_interval_minutes_zero': {
        'global_settings': {'run_interval_minutes': 0},
        'expected_error': "'global.run_interval_minutes' must be at least 1.",
    },
    'run_interval_minutes_missing_zero': {
        'global_settings': {'run_interval_minutes_missing': 0},
        'expected_error': "'global.run_interval_minutes_missing' must be at least 1.",
    },
    'run_interval_minutes_upgrade_zero': {
        'global_settings': {'run_interval_minutes_upgrade': 0},
        'expected_error': "'global.run_interval_minutes_upgrade' must be at least 1.",
    },
}


@pytest.mark.parametrize(
    'global_settings, expected_error',
    [(case['global_settings'], case['expected_error']) for case in _interval_rejects_too_small_values_cases.values()],
    ids=list(_interval_rejects_too_small_values_cases.keys()),
)
def test_interval_rejects_too_small_values(global_settings: dict[str, int], expected_error: str) -> None:
    """Test that intervals short enough to run cycles back-to-back are rejected."""
    config = {'instances': {'test-instance': dict(_BASE_INSTANCE)}, 'global': dict(global_settings)}
    with pytest.raises(ValueError, match=re.escape(expected_error)):
        parse_config(config)


def test_interval_accepts_minimum() -> None:
    """Test that the 60-second minimum is accepted and converts to one minute."""
    config = {'instances': {'test-instance': dict(_BASE_INSTANCE)}, 'global': {'interval': 60}}
    result = parse_config(config)
    assert result['global_settings']['run_interval_minutes'] == 1
