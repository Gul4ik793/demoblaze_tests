from components.base_component import BaseComponent
from controls.button_control import ButtonControl


class Confirm(BaseComponent):
    def __init__(self, page):
        super().__init__(page, page.locator(".sweet-alert.showSweetAlert.visible"))

    def get_ok_button(self):
        return  ButtonControl(self.page, self.wrapper.locator('.confirm.btn.btn-lg.btn-primary'))

    def click_ok(self, allure=None):
        self.get_ok_button().click()