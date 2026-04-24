from fake_api.settings import Settings


def test_settings_defaults():
    s = Settings(
        host="127.0.0.1",
        port=9000,
        database_url="sqlite:///:memory:",
        num_clients=2,
        num_employees=5,
        years_of_data=3,
    )
    assert s.host == "127.0.0.1"
    assert s.port == 9000
    assert s.num_clients == 2
    assert s.num_employees == 5
    assert s.years_of_data == 3
