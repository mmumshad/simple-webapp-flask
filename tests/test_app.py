from app import app

def test_home():
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert response.data == b"Welcome!"

def test_how_are_you():
    response = app.test_client().get("/how-are-you")
    assert response.status_code == 200
    assert response.data == b"I am good, how about you?"

def test_health():
    response = app.test_client().get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "healthy"}
