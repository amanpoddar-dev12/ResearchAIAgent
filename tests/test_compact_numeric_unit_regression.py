from app.synthesizer import _cell_occurs, _metric_matches


def test_cited_compact_unit_is_retained_but_wrong_value_or_unit_is_rejected():
    quote = "In 2024, capacity reached 1.2GW."
    assert _cell_occurs(1.2, quote)
    assert _cell_occurs("GW", quote)
    assert _metric_matches(1.2, "capacity GW", "2024", quote)
    assert not _cell_occurs(1.2, "In 2024, capacity reached 11.2GW.")
    assert not _metric_matches(1.2, "capacity MW", "2024", quote)
