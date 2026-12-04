import pytest

def test_m4():
    assert 100 == 100, "its true statement"

def test_m5():
  name = "lokesh"
  assert name.upper() == "LOKESH"

def test_login():
    userid = "admin"
    assert userid == "admin"

def test_m6():
  name = "LOKESH"
  assert name.lower() == "lokesh"
  #with pytest.raises(AssertionError):

