import pytest

@pytest.fixture
def test_setup_list():
    print("this the calling the fixture")
    Ls =["city", "tirupati", "Bangalore", "hyb", "abc"]
    return Ls

def tets_line(setup_list):
    print(setup_list[1:3])
    assert setup_list[0] == "city"
    assert setup_list[::2] == ["city","Bangalore","abc"]
