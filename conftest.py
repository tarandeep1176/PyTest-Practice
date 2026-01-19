import pytest

@pytest.fixture(scope="class")
def setup():
    print("I will be executing first!")

    yield
    print("Execute last")
    
@pytest.fixture()
def loadData():
    print("User profile data is being created...")
    return ["Tarandeep","Kaur",20]


@pytest.fixture(params=["chrome","Firefox","IE"])
def crossBrowser(request):
    return request.param

@pytest.fixture(params=[("admin","admin123","success"),("wrong","wrong","failure")])
def login(request):
    return request.param