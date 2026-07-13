#!/usr/bin/env python3
"""
PR Test File - Comprehensive testing for pull requests
This file tests various Python functionality, edge cases, and common patterns
"""

import unittest
import json
import re
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Union
import math
from collections import Counter, defaultdict


class Calculator:
    """A simple calculator class for testing"""
    
    def __init__(self):
        self.history = []
    
    def add(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result
    
    def subtract(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result
    
    def multiply(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        result = a * b
        self.history.append(f"{a} * {b} = {result}")
        return result
    
    def divide(self, a: Union[int, float], b: Union[int, float]) -> float:
        if b == 0:
            raise ValueError("Cannot divide by zero")
        result = a / b
        self.history.append(f"{a} / {b} = {result}")
        return result
    
    def power(self, base: Union[int, float], exponent: Union[int, float]) -> float:
        result = base ** exponent
        self.history.append(f"{base} ^ {exponent} = {result}")
        return result
    
    def get_history(self) -> List[str]:
        return self.history.copy()
    
    def clear_history(self) -> None:
        self.history.clear()


class DataProcessor:
    """Data processing utility with various methods"""
    
    @staticmethod
    def filter_even_numbers(numbers: List[int]) -> List[int]:
        """Return only even numbers from the list"""
        return [n for n in numbers if n % 2 == 0]
    
    @staticmethod
    def remove_duplicates(items: List) -> List:
        """Remove duplicates while preserving order"""
        seen = set()
        return [x for x in items if not (x in seen or seen.add(x))]
    
    @staticmethod
    def find_max_value(data: Dict[str, Union[int, float]]) -> Optional[tuple]:
        """Find the key-value pair with maximum value"""
        if not data:
            return None
        max_key = max(data, key=data.get)
        return (max_key, data[max_key])
    
    @staticmethod
    def calculate_average(numbers: List[Union[int, float]]) -> float:
        """Calculate the average of a list of numbers"""
        if not numbers:
            return 0.0
        return sum(numbers) / len(numbers)
    
    @staticmethod
    def chunk_list(items: List, chunk_size: int) -> List[List]:
        """Split a list into chunks of specified size"""
        if chunk_size <= 0:
            raise ValueError("Chunk size must be positive")
        return [items[i:i + chunk_size] for i in range(0, len(items), chunk_size)]


class StringManipulator:
    """String manipulation utilities"""
    
    @staticmethod
    def is_palindrome(text: str) -> bool:
        """Check if a string is a palindrome"""
        cleaned = re.sub(r'[^a-zA-Z0-9]', '', text).lower()
        return cleaned == cleaned[::-1]
    
    @staticmethod
    def count_vowels(text: str) -> int:
        """Count the number of vowels in a string"""
        vowels = set('aeiouAEIOU')
        return sum(1 for char in text if char in vowels)
    
    @staticmethod
    def reverse_words(text: str) -> str:
        """Reverse the order of words in a sentence"""
        return ' '.join(text.split()[::-1])
    
    @staticmethod
    def extract_emails(text: str) -> List[str]:
        """Extract email addresses from text using regex"""
        pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        return re.findall(pattern, text)


class TestCalculator(unittest.TestCase):
    """Test suite for Calculator class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.calc = Calculator()
    
    def test_add(self):
        self.assertEqual(self.calc.add(2, 3), 5)
        self.assertEqual(self.calc.add(-1, 1), 0)
        self.assertEqual(self.calc.add(0.5, 0.5), 1.0)
    
    def test_subtract(self):
        self.assertEqual(self.calc.subtract(5, 3), 2)
        self.assertEqual(self.calc.subtract(-1, -1), 0)
        self.assertEqual(self.calc.subtract(2.5, 1.5), 1.0)
    
    def test_multiply(self):
        self.assertEqual(self.calc.multiply(4, 5), 20)
        self.assertEqual(self.calc.multiply(-3, 2), -6)
        self.assertEqual(self.calc.multiply(1.5, 2), 3.0)
    
    def test_divide(self):
        self.assertEqual(self.calc.divide(10, 2), 5.0)
        self.assertEqual(self.calc.divide(5, 2), 2.5)
        with self.assertRaises(ValueError):
            self.calc.divide(10, 0)
    
    def test_power(self):
        self.assertEqual(self.calc.power(2, 3), 8)
        self.assertEqual(self.calc.power(3, 2), 9)
        self.assertEqual(self.calc.power(4, 0.5), 2.0)
    
    def test_history(self):
        self.calc.add(1, 2)
        self.calc.multiply(3, 4)
        history = self.calc.get_history()
        self.assertEqual(len(history), 2)
        self.calc.clear_history()
        self.assertEqual(len(self.calc.get_history()), 0)


class TestDataProcessor(unittest.TestCase):
    """Test suite for DataProcessor class"""
    
    def test_filter_even_numbers(self):
        numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        expected = [2, 4, 6, 8, 10]
        self.assertEqual(DataProcessor.filter_even_numbers(numbers), expected)
        self.assertEqual(DataProcessor.filter_even_numbers([]), [])
    
    def test_remove_duplicates(self):
        items = [1, 2, 2, 3, 3, 3, 4, 1]
        expected = [1, 2, 3, 4]
        self.assertEqual(DataProcessor.remove_duplicates(items), expected)
        self.assertEqual(DataProcessor.remove_duplicates([]), [])
    
    def test_find_max_value(self):
        data = {'a': 10, 'b': 20, 'c': 15}
        self.assertEqual(DataProcessor.find_max_value(data), ('b', 20))
        self.assertEqual(DataProcessor.find_max_value({}), None)
    
    def test_calculate_average(self):
        self.assertEqual(DataProcessor.calculate_average([1, 2, 3, 4, 5]), 3.0)
        self.assertEqual(DataProcessor.calculate_average([10]), 10.0)
        self.assertEqual(DataProcessor.calculate_average([]), 0.0)
    
    def test_chunk_list(self):
        items = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        expected = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10]]
        self.assertEqual(DataProcessor.chunk_list(items, 3), expected)
        with self.assertRaises(ValueError):
            DataProcessor.chunk_list(items, 0)


class TestStringManipulator(unittest.TestCase):
    """Test suite for StringManipulator class"""
    
    def test_is_palindrome(self):
        self.assertTrue(StringManipulator.is_palindrome("racecar"))
        self.assertTrue(StringManipulator.is_palindrome("A man a plan a canal Panama"))
        self.assertTrue(StringManipulator.is_palindrome("12321"))
        self.assertFalse(StringManipulator.is_palindrome("hello"))
    
    def test_count_vowels(self):
        self.assertEqual(StringManipulator.count_vowels("hello"), 2)
        self.assertEqual(StringManipulator.count_vowels("AEIOU"), 5)
        self.assertEqual(StringManipulator.count_vowels(""), 0)
        self.assertEqual(StringManipulator.count_vowels("bcdfg"), 0)
    
    def test_reverse_words(self):
        self.assertEqual(
            StringManipulator.reverse_words("Hello World"),
            "World Hello"
        )
        self.assertEqual(
            StringManipulator.reverse_words("Python is awesome"),
            "awesome is Python"
        )
        self.assertEqual(StringManipulator.reverse_words(""), "")
    
    def test_extract_emails(self):
        text = "Contact us at test@example.com or support@company.co.uk"
        expected = ["test@example.com", "support@company.co.uk"]
        self.assertEqual(StringManipulator.extract_emails(text), expected)
        self.assertEqual(StringManipulator.extract_emails("No emails here"), [])


def run_performance_tests():
    """Run performance tests for critical functions"""
    import time
    
    # Test performance of palindrome check
    long_palindrome = "a" * 10000 + "b" + "a" * 10000
    start = time.time()
    StringManipulator.is_palindrome(long_palindrome)
    end = time.time()
    print(f"Palindromic check of length {len(long_palindrome)} took {end - start:.6f} seconds")
    
    # Test performance of data processing
    large_list = list(range(1000000))
    start = time.time()
    even_numbers = DataProcessor.filter_even_numbers(large_list)
    end = time.time()
    print(f"Filtering 1,000,000 numbers took {end - start:.6f} seconds")


def test_edge_cases():
    """Test edge cases and error conditions"""
    calc = Calculator()
    dp = DataProcessor()
    sm = StringManipulator()
    
    # Test calculator edge cases
    assert calc.add(float('inf'), 1) == float('inf')
    assert math.isnan(calc.divide(0, 0))  # Returns NaN
    
    # Test data processor edge cases
    assert dp.remove_duplicates([None, None, 1, 1]) == [None, 1]
    assert dp.calculate_average([1, 2, 3, 4, 5]) == 3.0
    
    # Test string manipulator edge cases
    assert sm.is_palindrome("") is True
    assert sm.count_vowels("") == 0
    assert sm.reverse_words("") == ""
    
    print("All edge cases passed!")


def main():
    """Main function to run all tests"""
    print("=" * 50)
    print("RUNNING PR TESTS")
    print("=" * 50)
    
    # Run unit tests
    print("\nRunning Unit Tests...")
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestCalculator))
    suite.addTests(loader.loadTestsFromTestCase(TestDataProcessor))
    suite.addTests(loader.loadTestsFromTestCase(TestStringManipulator))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Run performance tests
    print("\nRunning Performance Tests...")
    run_performance_tests()
    
    # Run edge cases
    print("\nRunning Edge Cases...")
    test_edge_cases()
    
    # Run additional demonstrations
    print("\n" + "=" * 50)
    print("ADDITIONAL FUNCTIONALITY DEMONSTRATIONS")
    print("=" * 50)
    
    # Demonstrate calculator usage
    calc = Calculator()
    print("\nCalculator Demo:")
    print(f"2 + 3 = {calc.add(2, 3)}")
    print(f"10 - 4 = {calc.subtract(10, 4)}")
    print(f"6 * 7 = {calc.multiply(6, 7)}")
    print(f"15 / 3 = {calc.divide(15, 3)}")
    print(f"2 ^ 10 = {calc.power(2, 10)}")
    print(f"History: {calc.get_history()}")
    
    # Demonstrate data processing
    print("\nData Processing Demo:")
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(f"Original: {numbers}")
    print(f"Even numbers: {DataProcessor.filter_even_numbers(numbers)}")
    print(f"Average: {DataProcessor.calculate_average(numbers)}")
    print(f"Chunked (size 3): {DataProcessor.chunk_list(numbers, 3)}")
    
    # Demonstrate string manipulation
    print("\nString Manipulation Demo:")
    text = "Python programming is fun!"
    print(f"Original: '{text}'")
    print(f"Is palindrome? {StringManipulator.is_palindrome(text)}")
    print(f"Vowel count: {StringManipulator.count_vowels(text)}")
    print(f"Reversed words: '{StringManipulator.reverse_words(text)}'")
    
    # Print summary
    print("\n" + "=" * 50)
    print("TEST SUMMARY")
    print("=" * 50)
    print(f"Tests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print(f"Skipped: {len(result.skipped)}")
    
    if result.wasSuccessful():
        print("✅ All tests passed successfully!")
        return 0
    else:
        print("❌ Some tests failed!")
        return 1


if __name__ == "__main__":
    exit(main())
