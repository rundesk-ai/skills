from ledgerly import refund


def test_window_is_thirty_days():
    assert refund.WINDOW_DAYS == 30
