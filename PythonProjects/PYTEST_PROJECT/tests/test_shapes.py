import math
import pytest
import Source.shapes as shapes

class testshapes:


 def setup_method(self, method):
    print("f the seting up the pytest {method}")
    self.cricle = shapes.cricle (10)

 def teardowm_method(self,method):
    print("f the teardown pytest {method}")
    del self.cricle

 def test_area(self):
     assert self.cricle.area == math.pi* self.cricle.radius ** 2
 def test_area(self):
        assert True

 def test_one(self):
    assert True
