import pytest

from library_system.service import Library


def test_borrowing_one_copy_reduces_inventory_by_one():
    library = Library()
    library.add_book("B101", "Clean Code", copies=3)

    library.borrow_book("B101")

    assert library.books["B101"]["available_copies"] == 2


def test_cannot_borrow_when_no_copies_are_available():
    library = Library()
    library.add_book("B102", "Operating Systems", copies=0)

    with pytest.raises(ValueError, match="No copies available"):
        library.borrow_book("B102")


def test_duplicate_member_id_is_rejected():
    library = Library()
    library.register_member("M101", "Asha")

    with pytest.raises(ValueError, match="already exists"):
        library.register_member("M101", "Riya")


def test_fine_is_daily_rate_times_all_late_days():
    assert Library.calculate_fine(days_late=3, daily_rate=5) == 15


def test_no_fine_when_returned_on_time():
    assert Library.calculate_fine(days_late=0, daily_rate=5) == 0
