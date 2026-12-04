import pytest
import Source.shapes as shapes
import math

@pytest.fixture()
def my_rect():
 return shapes.Rectangle(10,20)


def test_area(my_rect):
  assert my_rect.area() == 10 * 20


def test_perimeter(my_rect):
   assert my_rect.perimeter() == (10 * 2) + (20 * 2)

def DATA(self):
 assert type(1) == int