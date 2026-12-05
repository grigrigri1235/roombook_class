import pytest

import api


@pytest.fixture(autouse=True)
def reset_store():
    api.store.waitlists.clear()
    api.store.bookings.clear()


def test_next_in_line_empty():
    assert api.next_in_line("A101") is None


def test_join_waitlist_and_next_in_line():
    api.join_waitlist("alice@example.com", "A101")
    assert api.next_in_line("A101") == "alice@example.com"
    assert api.next_in_line("A101") is None


def test_waitlist_fifo_order():
    api.join_waitlist("alice@example.com", "A101")
    api.join_waitlist("bob@example.com", "A101")
    api.join_waitlist("charlie@example.com", "A101")

    assert api.next_in_line("A101") == "alice@example.com"
    assert api.next_in_line("A101") == "bob@example.com"
    assert api.next_in_line("A101") == "charlie@example.com"
    assert api.next_in_line("A101") is None


def test_waitlist_non_existent_room():
    with pytest.raises(KeyError):
        api.join_waitlist("alice@example.com", "Z999")

    with pytest.raises(KeyError):
        api.next_in_line("Z999")


def test_join_waitlist_duplicate_user():
    api.join_waitlist("alice@example.com", "A101")
    api.join_waitlist("alice@example.com", "A101")

    assert api.next_in_line("A101") == "alice@example.com"
    assert api.next_in_line("A101") is None
