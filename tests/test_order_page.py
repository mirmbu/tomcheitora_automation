import pytest

data = [
    ('207291477','ildvora1!')
]

@pytest.mark.parametrize("username, password", data)
def test_order_page(order, login, username: str, password: str):
    login.type_user_name(username)
    login.type_password(password)
    login.click_login_button()

    login.except_success_login()

    order.click_order_page()
    order.except_order_title()

    order.click_pay_page()
    order.except_pay_page()

    order.click_sales_page()
    order.except_sales_title()

    order.click_myAccount_page()
    order.except_myAccount_title()

