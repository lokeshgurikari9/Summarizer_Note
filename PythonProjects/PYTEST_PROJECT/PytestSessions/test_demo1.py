from operator import truediv
import pytest
@pytest.mark.login
def test_m1():
    a = 2
    b= 3
    assert a+1 == b,"this is true statement"
    assert a == b-1 , "this is false statement"
def test_m2():
    assert True

def test_m3():
    name1 ="python is program language"
    assert name1.capitalize() == "Python is program language"

def test_m4():
    assert 100 == 100, "its true statement"

def test_m5():
  name = "lokesh"
  assert name.upper() == "LOKESH"

def test_m6():
  name = "lokesh"
  assert name.upper() == "LOKESH"
  #with pytest.raises(AssertionError):
@pytest.mark.login
def test_login():
    userid= "admin"
    assert  userid == "admin"

