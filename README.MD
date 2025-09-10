# POKRETANJE

python -m pytest -v test_rest.py 

python -m pytest -v test_selenium.py 
(problem ispisivanja metrika)


## HELPERS

klasa TestData sadrži sve testove po kategoriji i intentu.

TestData ima statičke metode preko kojih sam radio analizu:
    get_all_test_cases() 
    get_test_cases_by_intent(intent: str)
    get_test_cases_by_category(category: str)