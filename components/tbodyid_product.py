from components.base_component import BaseComponent
from controls.button_control import ButtonControl


class TbodyidProduct(BaseComponent):
    '''
    Класс Компонентов Header на сайте. Это верхнее меню, логотип, строка поиска, меню с категориями
    '''
    def __init__(self, page):
        super().__init__(page, page.locator("#tbodyid"))

    def get_add_to_cart(self):
        return ButtonControl(self.page, self.wrapper.locator('.btn.btn-success.btn-lg'))

    def get_product_name(self, text: str):
        return self.wrapper.get_by_text(text)

    def click_by_text(self, text):
        self.wrapper.get_by_text(text).click()


