import pytest
import Source.Demo as demo

def test_Add():
    X = demo.Add(4,5)
    assert X == 9
    assert demo.Add(0,0) == 0, "we can add zero + zero=0"


# def test_add(num2=None, num1=None):
#      if num1 or num2 == ["a", "b", "c","d","e","f","g"]:
#       raise TypeError ("Strig and number cannt add")
#      assert demo.Add("a",3) == '''can only concatenate str (not "int") to str'''

def test_Div():
    Y = demo.Div(5,5)
    assert Y == 1


def test_add_string():
    A = demo.Add("ABC lokesh is ","doing first pytest")
    assert A == "ABC lokesh is doing first pytest"


def test_Div_by_zero():
    with pytest.raises(ValueError):
     Z = demo.Div(5, 0)
     assert True


