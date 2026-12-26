import pytest

import analysis

DATA = analysis.load()


def test_one_row_per_country_and_year():
    assert analysis.check(DATA)["duplicates"] == 0


def test_sources_add_up_to_total():
    assert analysis.check(DATA)["largest_gap_twh"] < 0.01


def test_incomplete_year_is_left_out():
    assert analysis.check(DATA)["countries_per_year"][2025] < 19
    assert analysis.regional_mix(DATA).index.max() == 2024


def test_mix_adds_up_to_100():
    assert analysis.regional_mix(DATA).sum(axis=1).tolist() == pytest.approx([100] * 25)
