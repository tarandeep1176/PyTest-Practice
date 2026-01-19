import pytest
@pytest.mark.xfail
def test_firstassert():
    msg = "Hi"
    assert msg == "Hi", "Test failed because string do not match!"

@pytest.mark.smoke
def test_secondassert(setup):
    a = 6
    b = 4
    assert a+2 == 8, "Addition do not match!"

