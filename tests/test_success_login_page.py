import pytest

data_success = [
    ('207291477','ildvora1!')
]


@pytest.mark.parametrize("username, password", data_success)
@pytest.mark.ui
def test_login_page(login, username: str, password: str):
    login.type_user_name(username)
    login.type_password(password)
    login.click_login_button()

    login.except_success_login()

