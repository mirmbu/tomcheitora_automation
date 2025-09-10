import pytest


data_declined = [
    ('318753787','318753787', "משתמש לא רשום במערכת"),
    ('2072914','ildvora1', "האימייל לא נמצא"),
    ('207291477','318752', "סיסמה שגויה"),
    ('207291477','1234', "סיסמה שגויה")
]

decline_ids = ["decline_not_registered", "decline_email_missing", "decline_wrong_password","decline_wrong_password"]


@pytest.mark.parametrize("username, password, expected_result", data_declined, ids=decline_ids)
@pytest.mark.ui
def test_decline_login_page(login, username: str, password: str, expected_result: str):
    login.type_user_name(username)
    login.type_password(password)
    login.click_login_button()

    login.except_error_message(expected_result)
