import pytest

def test_m1():
    a = 2
    b= 3
    assert a+1 == b,"this is true statement"
    assert a == b-1 , "this is false statement"
def test_m2():
    assert 1

def test_login():
    userid= "admin"
    assert  userid == "admin"

def test_m3():
    assert False

@pytest.mark.login
def test_login():
    assert 10/2 == 5