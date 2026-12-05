

import pytest
from jsonschema import validate


LOGIN_SUCCESS_SCHEMA = {
    "type": "object",
    "required": ["code", "message", "data"],
    "properties": {
        "code": {
            "type": "integer"
        },
        "message": {
            "type": "string"
        },
        "data": {
            "type": "object",
            "required": ["token"],
            "properties": {
                "token": {
                    "type": "string",
                    "minLength": 1
                }
            }
        }
    }
}
@pytest.mark.parametrize(
    "username, password, expected_http,expected_code",
    [

        ("123123", "123123", 200, 0),
        ("123123", "definitely_wrong_password", 200, 1001)
    ],

    ids = [
    "correct_password",
    "wrong_password"
     ]
)
def test_login(api_client,base_url,username, password, expected_http, expected_code):
    response = api_client.post(
        f"{base_url}/api/user/login/signin",

    json={
        "login_type": "password",
        "username": username,
        "password": password,
        "mobile": "",
        "mobile_code": "",
        "verify_token": ""
    },
    timeout=15)

    body=response.json()
    assert response.status_code == expected_http
    assert body["code"] == expected_code,(
        f"用户名={username}，"
        f"预期业务码={expected_code}，"
        f"实际={body.get('code')}，"
        f"message={body.get('message')}"
    )
    if expected_code == 0:
        validate(
            instance=body,
            schema=LOGIN_SUCCESS_SCHEMA
        )

        token = body["data"]["token"]

        assert isinstance(token, str)
        assert token