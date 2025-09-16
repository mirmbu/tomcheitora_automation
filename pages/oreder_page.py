from playwright.sync_api import Page, expect

baseUrl = "https://tomcheitora.org.il/"

class OrderPage:

    def __init__(self, page: Page):
        self._page = page
        self._url = baseUrl
        self._container = page.locator('[class="v-toolbar__content"]')
        self._sales = page.locator('a[href="/sales"]')
        self._pay = page.locator('a[href="/profile/checkout"]')
        self._orders = page.locator('a[href="/profile/orders"]').first
        self._myAccount = page.locator('a[href="/profile/my-account/account"]')
        self._sales_title = page.locator('[class="page_title"]')
        self._pay_title = page.locator('[class="v-card-text text-center subpage-tittle"]')
        self._order_title = page.locator('[class="v-card-text text-center subpage-tittle"]')
        self._myAccount_title = page.locator('[class="v-card-text text-center subpage-tittle"]')


    #Methods
    def navigate(self):
        self._page.goto(self._url+"profile/orders")

    def click_order_page(self):
        self._orders.click()

    def click_sales_page(self):
        self._sales.click()

    def click_pay_page(self):
        self._pay.click()

    def click_myAccount_page(self):
        self._myAccount.click()


    #Assertions
    def except_order_title(self):
        expect(self._order_title).to_have_text("הזמנות")

    def except_pay_page(self):
        expect(self._pay_title).to_be_visible()

    def except_sales_title(self):
        expect(self._sales_title).to_be_visible()

    def except_myAccount_title(self):
        expect(self._myAccount_title).to_have_text("החשבון שלי")
        expect(self._url).to_have_url("https://tomcheitora.org.il/profile/my-account/account")

