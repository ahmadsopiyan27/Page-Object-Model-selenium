import pytest
from pages.login_page import LoginPage

@pytest.mark.negative
@pytest.mark.parametrize("username, password", [
    ("invalid_user", "secret_sauce"),
    ("standard_user", "wrong_pass"),
    ("wrong_user", "wrong_pass"),
])
def test_invalid_credentials_are_rejected(driver, username, password):
    login = LoginPage(driver)
    login.input_username(username)
    login.input_password(password)
    login.click_login_button()

    assert login.is_error_displayed()
    assert "Username and password do not match" in login.get_error_text()
