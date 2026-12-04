import pytest

@pytest.mark.sanity
def test_start():
    N = 9/2
    s1 = "i like "  + "moives"
    assert str(N) == "4.5"
    assert s1 == "i like moives"
    assert  s1+str(N) == "i like moives4.5"
def test_length():
    letters = "abcdefghijklmnopqrstuvwxyz"
    assert len(letters) == 26

@pytest.mark.sanity
@pytest.mark.str
def test_slice():
    letters = "abcdefghijklmnopqrstuvwxyz"
    assert letters[0]== "a"
    assert letters[-1]== "z"
    assert letters[-3]== "x"
    assert letters[5] == "f"
def test_index():
    letters = "abcdefghijklmnopqrstuvwxyz"
    assert letters[:] == 'abcdefghijklmnopqrstuvwxyz'
    assert letters[1:5] == "bcde"
    assert letters[:5] == "abcde"
    assert letters[:25:8] == "aiqy"
    assert letters[22:] == "wxyz"
    assert letters[10:17] == "klmnopq"
    assert letters[:9] == "abcdefghi"
def test_strsplit():
    s1 = ["python, pytest and automation"]
    with pytest.raises(Exception):
     assert s1.split() == ["python", "pytest", "automation"]
     assert s1.split(",") == ["python", "pytest", "automation"]
def tets_strjion():
    pass
s1 = "python,pytest and automation"
l1 = ["python,pytest","and", "automation"]
l2 = ["python ", "pytest and automation"]

