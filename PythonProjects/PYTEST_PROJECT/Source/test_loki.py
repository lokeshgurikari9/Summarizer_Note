'''


import pytest
def testmath():
 with pytest.raises(Exception)as EX:
  #assert (1/0)
  assert (2/2)
  assert (3>3)
 print(EX)
 '''
class Loki():


 def test_type(self):
    assert type(1) == int

def test_Type2():
    assert str.upper("python") == "PYTHON"


def test_Type3():
    assert "lokesh".capitalize() == "Lokesh"

