"""M5 Task 2 — parse_tags helper.

Converts a free-text comma-separated string into a clean list of tags:
trim whitespace, drop empties, lowercase, dedupe (first-seen order).
"""
from app import parse_tags


def test_none_returns_empty_list():
    assert parse_tags(None) == []


def test_empty_string_returns_empty_list():
    assert parse_tags("") == []


def test_whitespace_only_returns_empty_list():
    assert parse_tags("   ,  , ") == []


def test_simple_csv():
    assert parse_tags("a,b,c") == ["a", "b", "c"]


def test_trims_surrounding_whitespace():
    assert parse_tags("  hello , world  ") == ["hello", "world"]


def test_lowercases_tags():
    assert parse_tags("Work, PERSONAL, Urgent") == ["work", "personal", "urgent"]


def test_dedupes_preserving_first_seen_order():
    assert parse_tags("a, b, a, c, B") == ["a", "b", "c"]


def test_messy_fixture_from_design_question():
    assert parse_tags("  Personal, work,  PERSONAL, , urgent ") == [
        "personal",
        "work",
        "urgent",
    ]
