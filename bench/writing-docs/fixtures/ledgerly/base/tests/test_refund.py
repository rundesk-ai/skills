from ledgerly import refund


def test_window_is_ninety_days():
    assert refund.WINDOW_DAYS == 90
