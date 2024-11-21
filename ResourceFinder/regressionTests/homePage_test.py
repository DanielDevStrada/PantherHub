from ResourceFinder.regressionTests.pages.homePage import HomePage


def test_navigate_to_home(page):
    home_page = HomePage(page)
    home_page.navigate_to_home()
    assert page.url == home_page.url


# example for finding button
# def test_is_home_button_visible(page):
#     home_page = HomePage(page)
#     home_page.navigate_to_home()
#     assert home_page.is_home_button_visible()

# example for testing a search function
# def test_search(page):
#     home_page = HomePage(page)
#     home_page.navigate_to_home()
#     search_text = "test search"
#     home_page.search(search_text)
#     assert page.query_selector(home_page.search_box).value == search_text
