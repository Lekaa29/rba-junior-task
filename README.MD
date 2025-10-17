# Intent Classification API - Test Suite

## Overview

This repository contains a comprehensive test suite for validating the intent classification API. The tests evaluate model performance across multiple dimensions including accuracy, robustness, and edge case handling.

## Quick Start

### Prerequisites

- Python 3.8+
- pytest
- requests
- selenium (for UI tests)

### Installation

```bash
pip install -r requirements.txt
```

### Running Tests

Execute the REST API integration tests:
```bash
python -m pytest -v test_rest.py
```

Execute the Selenium UI tests:
```bash
python -m pytest -v test_selenium.py
```

### Test Output

The test suite generates detailed performance metrics including:
- Overall accuracy across all test cases
- Per-intent classification accuracy
- Per-category robustness metrics
- Average confidence scores for misclassifications

## Project Structure

### Test Data Architecture

**TestData Class**
A static utility class that provides centralized access to test cases organized by intent and category.

**Available Methods:**
- `get_all_test_cases()` - Retrieves the complete test case dataset
- `get_test_cases_by_intent(intent: str)` - Filters test cases by specific intent type
- `get_test_cases_by_category(category: str)` - Filters test cases by test category

**TestCase Class**
A dataclass representing individual test cases with the following attributes:
- `message`: Input text for classification
- `intent`: Expected intent label
- `category`: Test category for robustness evaluation
- `expected_substring`: Expected response substring for validation

### Test Categories

The test suite evaluates model robustness across eight categories:

| Category | Description |
|----------|-------------|
| `trivial` | Straightforward, unambiguous queries |
| `synonymity_easy` | Common synonyms and simple paraphrasing |
| `synonymity_hard` | Complex synonyms and advanced paraphrasing |
| `case_sensitivity` | Mixed case and capitalization variations |
| `letter_synonymity` | Character-level variations (e.g., diacritics) |
| `excess_info` | Queries with additional irrelevant information |
| `deprived_info` | Incomplete or minimal context queries |
| `implication` | Implicit intent requiring inference |

### Supported Intents

The API classifies queries into the following intent categories:
- `ulaznice` (tickets)
- `radno_vrijeme` (working hours)
- `adresa` (address)
- `danas_izlozbe` (today's exhibitions)
- `kafic` (cafe)
- `toaleti` (restrooms)
- `pristupacnost` (accessibility)
- `parking` (parking)
- `clanstvo` (membership)
- `kontakt` (contact)



