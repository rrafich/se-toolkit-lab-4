"""AI-generated unit tests for interaction filtering (curated)."""

from app.models.interaction import InteractionLog
from app.routers.interactions import filter_by_max_item_id


def _make_log(id: int, learner_id: int, item_id: int) -> InteractionLog:
    return InteractionLog(id=id, learner_id=learner_id, item_id=item_id, kind="attempt")


# KEPT: boundary at zero (item_id=0, max_item_id=0) not covered elsewhere
def test_filter_includes_item_at_zero_boundary() -> None:
    interactions = [_make_log(1, 1, 0)]
    result = filter_by_max_item_id(interactions=interactions, max_item_id=0)
    assert len(result) == 1
    assert result[0].item_id == 0


# KEPT: all items above max returns empty list
def test_filter_returns_empty_when_all_items_above_max() -> None:
    interactions = [_make_log(1, 1, 5), _make_log(2, 2, 6)]
    result = filter_by_max_item_id(interactions=interactions, max_item_id=2)
    assert len(result) == 0


# KEPT: multiple items at same boundary value
def test_filter_includes_all_items_at_boundary() -> None:
    interactions = [_make_log(1, 1, 2), _make_log(2, 2, 2), _make_log(3, 3, 2)]
    result = filter_by_max_item_id(interactions=interactions, max_item_id=2)
    assert len(result) == 3
    assert [r.id for r in result] == [1, 2, 3]


# KEPT: order preservation
def test_filter_preserves_order() -> None:
    interactions = [_make_log(1, 1, 1), _make_log(2, 2, 3), _make_log(3, 3, 2)]
    result = filter_by_max_item_id(interactions=interactions, max_item_id=2)
    assert [r.id for r in result] == [1, 3]


# FIXED: assertion used 'is' instead of == for int comparison
def test_filter_max_item_id_one_includes_zero_and_one() -> None:
    interactions = [_make_log(1, 1, 0), _make_log(2, 2, 1)]
    result = filter_by_max_item_id(interactions=interactions, max_item_id=1)
    assert len(result) == 2
    assert result[0].id == 1 and result[1].id == 2


# KEPT: empty input with None returns empty (explicit edge case)
def test_filter_empty_list_with_none_returns_empty() -> None:
    result = filter_by_max_item_id(interactions=[], max_item_id=None)
    assert result == []


# DISCARDED: duplicates test_filter_includes_interaction_at_boundary (same boundary idea)
# def test_filter_single_item_at_boundary() -> None:
#     interactions = [_make_log(1, 1, 2)]
#     result = filter_by_max_item_id(interactions=interactions, max_item_id=2)
#     assert len(result) == 1


# KEPT: single item below boundary, one above
def test_filter_mixed_below_and_above_max() -> None:
    interactions = [_make_log(1, 1, 1), _make_log(2, 2, 10)]
    result = filter_by_max_item_id(interactions=interactions, max_item_id=5)
    assert len(result) == 1
    assert result[0].id == 1


# DISCARDED: negative max_item_id is not validated by filter; testing it tests implementation quirk not spec
# def test_filter_negative_max_item_id_excludes_positive_items() -> None:
#     interactions = [_make_log(1, 1, 1)]
#     result = filter_by_max_item_id(interactions=interactions, max_item_id=-1)
#     assert len(result) == 0


# KEPT: large max_item_id with mixed list
def test_filter_large_max_item_id_includes_all() -> None:
    interactions = [_make_log(1, 1, 1), _make_log(2, 2, 100), _make_log(3, 3, 50)]
    result = filter_by_max_item_id(interactions=interactions, max_item_id=1000)
    assert len(result) == 3


# DISCARDED: redundant with test_filter_returns_all_when_max_item_id_is_none (same behaviour)
# def test_filter_none_with_single_item() -> None:
#     interactions = [_make_log(1, 1, 1)]
#     result = filter_by_max_item_id(interactions=interactions, max_item_id=None)
#     assert len(result) == 1
