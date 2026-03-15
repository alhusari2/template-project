def test_example():
    """Sample unit test."""
    assert 1 + 1 == 2

def test_response_format():
    """Test that response format is correct."""
    from app.utils.HttpResponseUtils import response_success
    response = response_success({"key": "value"})
    assert response.status_code == 200