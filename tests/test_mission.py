import pytest

from missionplanner.mission import delta_v


def test_delta_v_nominal():
    assert delta_v(1000.0, 500.0, 300.0) == pytest.approx(2039.2355, rel=1e-4)


def test_delta_v_invalid_mass():
    with pytest.raises(ValueError):
        delta_v(500.0, 500.0, 300.0)


def test_delta_v_non_positive_isp():
    with pytest.raises(ValueError):
        delta_v(1000.0, 500.0, 0.0)
