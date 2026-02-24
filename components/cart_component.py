from components.base_component import BaseComponent
from controls.button_control import ButtonControl


class Cart(BaseComponent):
    '''
         карточка продукта
    '''
    def __init__(self, page):
        super().__init__(page, page.locator(".row"))

    def get_cart(self):
        return ButtonControl(self.page, self.wrapper.locator('.btn.btn-success'))
    
    def click_cart(self, allure=None):
        self.get_cart().click()

    def get_nameproduct(self):
        return ButtonControl(self.page, self.wrapper.locator('.success'))

    def get_prise_total(self):
        return ButtonControl(self.page, self.wrapper.locator('#totalp'))