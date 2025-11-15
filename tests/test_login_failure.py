import pytest
from Pages.login_page import LoginPage

@pytest.mark.negative
def test_locked_out_user(driver):
    login = LoginPage(driver)
    login.open_login_page()
    login.login("locked_out_user", "secret_sauce")

    msg = login.get_error_message()
    assert "Sorry, this user has been locked out" in msg

