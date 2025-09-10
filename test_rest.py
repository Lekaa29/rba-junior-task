import os
import requests
import pytest
from TestData import TestData  # tvoja statička klasa
from TestCase import TestCase  # tvoja dataclass

BASE_URL = "http://127.0.0.1:8000"
API_KEY = os.getenv("API_KEY_VALUE", "TAJNI_KLJUC")  # koristi tvoj ključ

HEADERS = {
    "Content-Type": "application/json",
    "X-API-KEY": API_KEY,
}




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


def test_chat_responses():
    
    # dohvat svih test case-ova
    cases = TestData.get_test_cases_by_intent("ulaznice")
    assert cases, "Nema test case-ova u TestData.get_all_test_cases()"

    #cases = [case for case in cases if case.category == "excess_info"]

    failures = []
    total = len(cases)
    
    

    
    for case in cases:
        response = requests.post(
            f"{BASE_URL}/prompt",
            headers=HEADERS,
            json={"message": case.message},
            timeout=5,
        )
        
        data = response.json()

       
        last_message = data["reply"]
        
        count_intent[case.intent] += 1
        count_category[case.category] += 1
        
        if case.expected_substring != last_message:
            failures.append({
                'input': case.message,
                'expected_intent': case.intent,
                'answer': last_message
            })

            failure_probs[case.intent] += data["probs"][case.intent]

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