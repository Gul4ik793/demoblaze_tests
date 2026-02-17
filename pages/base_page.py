from playwright.sync_api import Page


class BasePage:
    '''
            Базовая страница
    '''
    def __init__(self, page: Page, url: str):
        self.page: Page = page
        self.url: str = url

    def open(self):
        '''
        Открыть url
        '''
        self.page.goto(self.url)

    # def get_current_url(self):
    #     '''
    #     получить текущий url
    #      '''
    #     return self.page.url

