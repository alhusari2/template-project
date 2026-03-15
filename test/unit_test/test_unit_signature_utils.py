import os
import base64
os.environ.setdefault("APP_ENV", "test")
os.environ.setdefault("APP_NAME", "test-app")
os.environ.setdefault("APP_VERSION", "1.0.0")
os.environ.setdefault("SIGNATURE_SECRET", base64.b64encode(b"test-secret-key-123").decode())
os.environ.setdefault("SIGNATURE_TIMEOUT", "300")

from app.utils.SignatureUtils import create_signature, verify_signature

def test_create_signature_with_data():
    data = {"key": "value"}
    signature, timestamp = create_signature(data)
    assert isinstance(signature, str)
    assert isinstance(timestamp, str)

def test_verify_signature_valid():
    data = {"key": "value"}
    signature, timestamp = create_signature(data)
    import json
    body = json.dumps(data).encode('utf-8')
    assert verify_signature(body, timestamp, signature) == True

def test_verify_signature_invalid():
    assert verify_signature(b'{"key":"value"}', "123456", "invalid_sig") == False