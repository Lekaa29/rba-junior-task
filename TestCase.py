from dataclasses import dataclass

@dataclass
class TestCase:
    """Represents a single test case with message and expected response"""
    intent: str
    category: str
    message: str
    expected_substring: str
    description: str = ""