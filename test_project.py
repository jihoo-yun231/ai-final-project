import config
import main


def test_maximum_amount_is_kept():
    설정 = config.DOMAINS["배달주문"]
    행들 = [
        {"날짜": "2026-03-22", "음식종류": "피자", "금액": "80000"}
    ]

    남김, 버림 = main.정제(행들, 설정)

    assert 남김 == [("2026-03-22", "피자", 80000)]


def test_duplicate_order_is_kept_once():
    설정 = config.DOMAINS["배달주문"]
    행들 = [
        {"날짜": "2026-03-15", "음식종류": "피자", "금액": "11304"},
        {"날짜": "2026-03-15", "음식종류": "피자", "금액": "11304"},
    ]

    남김, 버림 = main.정제(행들, 설정)

    assert 남김 == [("2026-03-15", "피자", 11304)]