import pytest

week1 = ["mon","tue","wed"]
week2 = ["fri","sat","sun"]
@pytest.fixture()
def setup01():
    wk1 = week1.copy()
    week1.append("thur")
    print("this is added in week1")
    yield wk1
    wk1.pop()
@pytest.fixture()
def setup02():
    wk2 = week2.copy()
    wk2.insert(0,"thur")
    yield wk2

def test_adding(setup01):
    setup01.extend(week2)
    assert (week1+week2) == ["mon","tue","wed","thur","fri","sat","sun"]


def test_compare(setup01,setup02):
    print(len(week1+setup02))
    print(len(setup01+week2))
    assert len(setup01+week2) == len(week1+setup02)
