from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class TestPage(BasePage):
    FIRSTNAME = (By.ID, "firstname")
    SURNAME = (By.ID, "surname")
    GENDER = (By.ID, "gender")
    BLUE = (By.ID, "blue")
    TEXTAREA = (By.CSS_SELECTOR,
                "textarea[placeholder='Tell us some fun stuff!']")
    CONTINENT = (By.ID, "continent")
    CHECKBOX1 = (By.ID, "checkbox1")
    CHECKBOX2 = (By.ID, "checkbox2")
    SUBMIT = (By.ID, "submitbutton")

    def fill_name(self, first, last):
        self.type(self.FIRSTNAME, first)
        self.type(self.SURNAME, last)

    def select_gender(self, value):
        select = Select(self.find(self.GENDER))
        select.select_by_value(value)

    def get_selected_gender(self):
        select = Select(self.find(self.GENDER))
        return select.first_selected_option.get_attribute("value")

    def select_blue(self):
        self.click(self.BLUE)

    def is_blue_selected(self):
        return self.find(self.BLUE).is_selected()

    def fill_textarea(self, text):
        self.type(self.TEXTAREA, text)

    def select_continent(self, text):
        select = Select(self.find(self.CONTINENT))
        select.select_by_visible_text(text)

    def get_selected_continent(self):
        select = Select(self.find(self.CONTINENT))
        return select.first_selected_option.text

    def select_contact_methods(self):
        self.click(self.CHECKBOX1)
        self.click(self.CHECKBOX2)

    def submit(self):
        self.click(self.SUBMIT)
