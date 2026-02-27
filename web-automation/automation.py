from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

service = ChromeService(ChromeDriverManager().install())
chrome_driver = webdriver.Chrome(service=service)
chrome_driver.maximize_window()
chrome_driver.get('https://automationintesting.com/selenium/testpage/')


class TestPage:
    def __init__(self, driver):
        self.driver = driver

    def fill_name(self):
        first_name = self.driver.find_element(By.ID, 'firstname')
        surname = self.driver.find_element(By.ID, 'surname')
        first_name.send_keys('Jhon')
        surname.send_keys('Doe')

        assert first_name.get_attribute('value') == 'Jhon'
        assert surname.get_attribute('value') == 'Doe'

    def select_gender(self):
        gender = self.driver.find_element(By.ID, 'gender')
        select_gender = Select(gender)
        select_gender.select_by_value('male')

        selected = select_gender.first_selected_option
        assert selected.get_attribute('value') == 'male'

    def favourite_color(self):
        color = self.driver.find_element(By.ID, 'blue')
        color.click()
        assert color.is_selected()

    def tell_more(self):
        textarea = self.driver.find_element(
            By.CSS_SELECTOR, "textarea[placeholder='Tell us some fun stuff!']")
        test_text = "This is my automation text"
        textarea.clear()
        textarea.send_keys(test_text)
        assert textarea.get_attribute("value") == test_text

    def select_continent(self):
        dropdown = self.driver.find_element(By.ID, 'continent')
        select = Select(dropdown)
        select.select_by_visible_text('Asia')
        selected = select.first_selected_option
        assert selected.text == 'Asia'

    def select_contact_method(self):
        email = self.driver.find_element(By.ID, 'checkbox1')
        sms = self.driver.find_element(By.ID, 'checkbox2')
        email.click()
        sms.click()
        assert email.is_selected()
        assert sms.is_selected()

    def submit_form(self):
        self.driver.find_element(By.ID, 'submitbutton').click()

    def quit(self):
        self.driver.quit()


page = TestPage(chrome_driver)
page.fill_name()
page.select_gender()
page.favourite_color()
page.tell_more()
page.select_continent()
page.select_contact_method()
page.submit_form()
page.quit()
