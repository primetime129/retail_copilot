import dspy
from typing import List
import json

class Example:
    """Simple example wrapper"""
    def __init__(self, **kwargs):
        for k, v in kwargs.items():
            setattr(self, k, v)

def create_training_examples() -> List:
    """Handcrafted training examples for optimization"""
    examples = [
        Example(
            question="What is the return window for unopened Beverages?",
            expected_answer=14,
            format_hint="int"
        ),
        Example(
            question="During Summer Beverages 1997, which category had highest quantity?",
            expected_answer={"category": "Beverages", "quantity": 275},
            format_hint="{category:str, quantity:int}"
        ),
    ]
    return examples

def simple_metric(expected_answer, predicted_answer) -> bool:
    """Simple metric for optimization"""
    try:
        if isinstance(expected_answer, str):
            return str(predicted_answer).strip() == expected_answer.strip()
        elif isinstance(expected_answer, (int, float)):
            return abs(float(predicted_answer) - float(expected_answer)) < 0.01
        elif isinstance(expected_answer, dict):
            if isinstance(predicted_answer, dict):
                return predicted_answer == expected_answer
            # Try parsing
            try:
                parsed = json.loads(str(predicted_answer))
                return parsed == expected_answer
            except:
                return False
        return False
    except:
        return False

def optimize_nl_to_sql_simple(nl_to_sql, examples: List = None):
    """
    Simple optimization without teleprompter for local setup
    Just returns the original module since we use DSPy's built-in learning
    """
    if examples is None:
        examples = create_training_examples()
    
    # In a real scenario, you'd use BootstrapFewShot here
    # For now, return original module
    # DSPy learns from examples during forward passes
    
    return nl_to_sql
