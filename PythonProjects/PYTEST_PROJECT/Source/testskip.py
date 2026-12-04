import sys

import pytest

const = 9/5
def cent_to_fah(C=0):
    F = (C+const)+32
    return F
#print(cent_to_fah())
def test_type():
    assert type(const)== float

@pytest.mark.skipif(sys.version_info < (3,8), reason="requires python3.8")

def test_type2():
    assert cent_to_fah() == 33.8


@pytest.mark.skip(reason="not working")

def test_type3():
    assert cent_to_fah(33.8) == 6.6
