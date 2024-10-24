from ResourceFinder.regressionTests.pages.basePage import BasePage


class HomePage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.url = "http://127.0.0.1:8000/"  # Home page URL
        self.home_button = "text=Home"
        self.search_box = "input[name='search']"

    def navigate_to_home(self):
        self.navigate(self.url)

    def is_home_button_visible(self):
        return self.is_element_visible(self.home_button)

    def search(self, text):
        self.fill_input(self.search_box, text)
        self.click(self.search_box)
