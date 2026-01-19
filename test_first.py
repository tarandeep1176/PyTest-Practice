import pytest

@pytest.mark.smoke
def test_firstprog():
    print("Hello")

# def test_firstprog():               #1 pass 1 fail because same name of method
#     print("Good morning")                           

# def test_greet():
#     print("Good morning")

@pytest.mark.skip
def test_greet():
    print("Good morning")