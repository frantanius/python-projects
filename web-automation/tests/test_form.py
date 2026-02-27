from pages.test_page import TestPage


def test_user_can_fill_form(driver):
    page = TestPage(driver)

    page.fill_name("John", "Doe")
    assert page.get_value(page.FIRSTNAME) == "John"
    assert page.get_value(page.SURNAME) == "Doe"

    page.select_gender("male")
    assert page.get_selected_gender() == "male"

    page.select_blue()
    assert page.is_blue_selected()

    page.fill_textarea("Automation is powerful")
    assert page.get_value(page.TEXTAREA) == "Automation is powerful"

    page.select_continent("Asia")
    assert page.get_selected_continent() == "Asia"

    page.select_contact_methods()

    page.submit()
