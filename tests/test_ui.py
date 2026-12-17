from pages.text_box_page import TextBoxPage


def test_text_box(browser):
    full_name = "Alexander Lapshin"
    page = TextBoxPage(browser)

    page.open()
    page.fill_full_name(full_name)
    page.submit()

    assert page.get_submitted_name() == f"Name:{full_name}"