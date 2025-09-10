# test_chat.py
import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from TestData import TestData  # tvoja statička klasa

BASE_URL = "http://localhost:8000/"




correct_intent = {
        "ulaznice": 0,
        "radno_vrijeme": 0,
        "adresa": 0,
        "danas_izlozbe": 0,
        "kafic": 0,
        "toaleti": 0,
        "pristupacnost": 0,
        "parking": 0,
        "clanstvo": 0,
        "kontakt": 0,
    }

count_intent = {
    "ulaznice": 0,
    "radno_vrijeme": 0,
    "adresa": 0,
    "danas_izlozbe": 0,
    "kafic": 0,
    "toaleti": 0,
    "pristupacnost": 0,
    "parking": 0,
    "clanstvo": 0,
    "kontakt": 0,
}

count_category = {
    "trivial": 0,
    "synonymity_easy": 0,
    "synonymity_hard": 0,
    "case_sensitivity": 0,
    "letter_synonymity": 0,
    "excess_info": 0,
    "deprived_info": 0,
    "implication": 0,
}

correct_category = {
    "trivial": 0,
    "synonymity_easy": 0,
    "synonymity_hard": 0,
    "case_sensitivity": 0,
    "letter_synonymity": 0,
    "excess_info": 0,
    "deprived_info": 0,
    "implication": 0,
}

failure_probs = {
    "ulaznice": 0.0,
    "radno_vrijeme": 0.0,
    "adresa": 0.0,
    "danas_izlozbe": 0.0,
    "kafic": 0.0,
    "toaleti": 0.0,
    "pristupacnost": 0.0,
    "parking": 0.0,
    "clanstvo": 0.0,
    "kontakt": 0.0,
}


@pytest.fixture(scope="module")
def driver():
    options = Options()
    options.add_argument("--headless=new")  # headless
    service = Service()
    driver = webdriver.Chrome(service=service, options=options)
    yield driver
    driver.quit()

def test_chat_responses(driver):
    driver.get(BASE_URL)

    # unesi API ključ
    input_api_key_box = driver.find_element(By.ID, "api-key-input")
    input_api_key_box.clear()
    input_api_key_box.send_keys("TAJNI_KLJUC")
    input_api_key_box.send_keys(Keys.ENTER)

    # dohvat svih test case-ova
    cases = TestData.get_all_test_cases()
    assert cases, "Nema test case-ova u TestData.get_all_test_cases()"

    failures = []
    total = len(cases)

    
    for case in cases:
        input_box = driver.find_element(By.ID, "chat-input")
        input_box.clear()
        input_box.send_keys(case.message)
        input_box.send_keys(Keys.ENTER)

        time.sleep(1)
        
        
        messages = driver.find_elements(By.CLASS_NAME, "bot")

        last_message = messages[-1].text
        metadata = driver.find_elements(By.CLASS_NAME, "meta")[-2].text.split("|")
        probs = float(metadata[1].strip().split(":")[1].strip()) 

        intent = metadata[0].strip().split(":")[1].strip()
        

        if case.expected_substring != last_message:
            failures.append({
                'input': case.message,
                'expected_intent': case.intent,
                'answer': last_message
            })
            failure_probs[case.intent] += probs

        else:
            correct_intent[case.intent] += 1
            correct_category[case.category] += 1
            
    print(failures)

    correct_total = sum(correct_intent.values())
    count_total = sum(count_intent.values())

    stats_intent = "\n".join([f"{intent}: {correct_intent[intent]}/{count_intent[intent]}" for intent in correct_intent if count_intent[intent] > 0])
    print(stats_intent)

    stats_category = "\n".join([f"{category}: {correct_category[category]}/{count_category[category]}" for category in count_category if count_category[category] > 0])
    print(stats_category)
    
    
    stats_prob = "\n".join([f"{intent}: {failure_probs[intent]/count_intent[intent] if count_intent[intent] > 0 else 0:.2f}" for intent in failure_probs if count_intent[intent] > 0])
    print(stats_prob)        
        
    assert not failures, f"Neki testovi nisu prošli: točno: {correct_total}/{count_total}\n "