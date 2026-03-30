import pytest
import test_tasks
from datetime import date, datetime, timedelta

def test_given_crime_data_correctly_finds_open_late_offences():

    cut_off = date(2024, 5, 1)
    test_data = [
        {
            "category": "public-order",
            "date": "2024-05-01",
            "outcome": "Closed",
        },
        {
            "category": "public-order",
            "date": "2024-05-02",
            "outcome": "Under investigation",
        },
    ]

    result = test_tasks.find_open_late_offences(test_data, cutoff_date=cut_off)

    assert len(result) == 1

def test_given_future_cutoff_date_raises_exception():
    dt = date.today()
    td = timedelta(days=4)
    cut_off = dt + td

    test_data = []

    with pytest.raises(ValueError):
        test_tasks.find_open_late_offences(test_data, cutoff_date=cut_off)

def test_given_crime_data_correctly_does_not_raise_closed_offences():

    cut_off = date(2024, 5, 1)
    test_data = [
        {
            "category": "public-order",
            "date": "2024-05-01",
            "outcome": "Closed",
        },
        {
            "category": "public-order",
            "date": "2024-05-02",
            "outcome": "Closed",
        },
    ]

    result = test_tasks.find_open_late_offences(test_data, cutoff_date=cut_off)

    assert len(result) == 0
