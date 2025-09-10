from playwright.sync_api import Page, expect

baseUrl = "https://tomcheitora.org.il/"

class LoginPage:


    def __init__(self, page:Page):
        self._page = page
        self._url = baseUrl
        self._userName = page.locator('[aria-describedby="v-1-messages"]')
        self._password = page.locator('[aria-describedby="v-4-messages"]')
        self._loginButton = page.locator('[type="submit"]')
        self._forgotPassword = page.locator('[class="text-primary ms-2 mb-1"]')
        self._loginPhone = page.locator('[class="v-btn v-btn--block v-theme--light text-primary v-btn--density-default v-btn--size-default v-btn--variant-outline"]')
        self._missingFiledError = page.locator('[class="v-messages__message"]')
        self._errorMessage = page.locator('[class="Vue-Toastification__toast-body"]')
        self._logo = page.locator('[class="app-logo-title"]')



    #methods
    def navigate(self):
        self._page.goto(self._url+"login")

    def type_user_name(self, user_name: str):
        self._userName.press_sequentially(user_name, delay=100)

    def type_password(self, password: str):
        self._password.fill(password)

    def click_login_button(self):
        self._loginButton.click()

    def click_forgot_password(self):
        self._forgotPassword.click()

    def click_login_phone(self):
        self._loginPhone.click()


    #Assertions
    def except_missing_filed_message(self):
        expect(self._missingFiledError).to_have_text("שדה חובה")

    def except_error_message(self, message):
        expect(self._errorMessage).to_have_text(message)

    def except_success_login(self):
        expect(self._logo).to_be_visible()


    #comment