"""
Question generation engine.
Generates clarifying questions based on extracted entities.
"""
import json
from typing import List, Dict, Any
from modules.ingestion import DecisionContext
from modules.llm_service import call_llm
from modules.prompt_builder import build_question_generation_prompt


def identify_missing_fields(context: Dict[str, Any]) -> List[str]:
    """
    Identify missing critical fields from context.
    
    Args:
        context: Dictionary containing extracted entities
    
    Returns:
        List of missing field names
    """
    critical_fields = [
        "crop",
        "month",
        "irrigation_status",
        "market_dependency",
        "financial_dependency",
        "location"
    ]
    
    missing = []
    
    for field in critical_fields:
        value = context.get(field)
        
        # Field is missing if:
        # - Not present in context
        # - Value is None
        # - Value is empty string
        # - Value is "unknown"
        if value is None or value == "" or value == "unknown":
            missing.append(field)
    
    return missing


def generate_adaptive_questions(missing_fields: List[str]) -> List[str]:
    """
    Generate adaptive follow-up questions for missing fields.
    
    Args:
        missing_fields: List of missing field names
    
    Returns:
        List of questions to ask user
    """
    question_map = {
        "crop": "What crop are you planning to cultivate?",
        "month": "In which month do you plan to start cultivation?",
        "irrigation_status": "Do you have access to irrigation facilities (yes/no)?",
        "market_dependency": "How dependent are you on market sales (high/medium/low)?",
        "financial_dependency": "Are you using loans or credit for this cultivation (high/medium/low)?",
        "location": "What is your location (village/district/state)?"
    }
    
    questions = []
    for field in missing_fields:
        if field in question_map:
            questions.append(question_map[field])
    
    return questions


def generate_questions(context: DecisionContext) -> DecisionContext:
    """
    Generate clarifying questions based on entities.
    
    Args:
        context: Decision context with entities
    
    Returns:
        Updated context with questions
    """
    # Use rule-based approach if entities are available
    if context.entities:
        missing = identify_missing_fields(context.entities)
        questions = generate_adaptive_questions(missing)
        context.questions = questions
        return context
    
    # Fallback to LLM-based generation
    prompt = build_question_generation_prompt(context.entities, context.language)
    response = call_llm(prompt, temperature=0.5)
    
    try:
        questions = json.loads(response)
        if isinstance(questions, list):
            context.questions = questions
        else:
            context.questions = []
    except json.JSONDecodeError:
        context.questions = []
    
    return context


def collect_responses(context: DecisionContext, responses: Dict[str, str]) -> DecisionContext:
    """
    Collect and store user responses to questions.
    
    Args:
        context: Decision context
        responses: Dictionary mapping questions to answers
    
    Returns:
        Updated context with responses
    """
    context.user_responses = responses
    return context
