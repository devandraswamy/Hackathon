"""
Output formatting module.
Formats final recommendations and reports.
"""
from typing import Dict, Any, List
import re
from modules.ingestion import DecisionContext


def parse_llm_response(response: str) -> Dict[str, Any]:
    """
    Extract structured sections from LLM response safely.
    
    Args:
        response: Raw LLM response text
    
    Returns:
        Dictionary with extracted sections:
        - high_risks: List of high-priority risks
        - medium_risks: List of medium-priority risks
        - assumptions: List of assumptions made
        - mitigation: List of mitigation strategies
        - risk_score: Numeric risk score (1-10) or None
        - confidence_level: Confidence level (high/medium/low) or None
    """
    if not response or not isinstance(response, str):
        return {
            "high_risks": [],
            "medium_risks": [],
            "assumptions": [],
            "mitigation": [],
            "risk_score": None,
            "confidence_level": None,
            "raw_response": response
        }
    
    result = {
        "high_risks": _extract_section_list(response, ["high risk", "critical risk", "high-priority"]),
        "medium_risks": _extract_section_list(response, ["medium risk", "moderate risk"]),
        "assumptions": _extract_section_list(response, ["assumption", "assumed"]),
        "mitigation": _extract_section_list(response, ["mitigation", "recommendation", "action"]),
        "risk_score": _extract_risk_score(response),
        "confidence_level": _extract_confidence_level(response),
        "raw_response": response
    }
    
    return result


def _extract_section_list(text: str, keywords: List[str]) -> List[str]:
    """
    Extract list items from sections matching keywords.
    
    Args:
        text: Full text to search
        keywords: List of keywords to identify section
    
    Returns:
        List of extracted items
    """
    items = []
    text_lower = text.lower()
    
    # Find section by keywords
    for keyword in keywords:
        # Look for section headers
        patterns = [
            rf"#{1,3}\s*{keyword}[s]?\s*[:\n]",  # Markdown headers
            rf"{keyword}[s]?\s*:",  # Simple colon format
            rf"\*\*{keyword}[s]?\*\*",  # Bold format
        ]
        
        for pattern in patterns:
            matches = re.finditer(pattern, text_lower, re.IGNORECASE)
            for match in matches:
                # Extract content after the header
                start_pos = match.end()
                # Find next section or end of text
                next_section = re.search(r'\n#{1,3}\s|\n\*\*|\n[A-Z][A-Z\s]+:', text[start_pos:])
                end_pos = start_pos + next_section.start() if next_section else len(text)
                
                section_text = text[start_pos:end_pos]
                
                # Extract list items
                # Look for numbered lists (1. 2. etc)
                numbered = re.findall(r'^\s*\d+\.\s*(.+?)(?=\n\s*\d+\.|\n\n|\Z)', section_text, re.MULTILINE | re.DOTALL)
                items.extend([item.strip() for item in numbered if item.strip()])
                
                # Look for bullet points (-, *, •)
                bullets = re.findall(r'^\s*[-*•]\s*(.+?)(?=\n\s*[-*•]|\n\n|\Z)', section_text, re.MULTILINE | re.DOTALL)
                items.extend([item.strip() for item in bullets if item.strip()])
                
                # If no list format, split by newlines
                if not items:
                    lines = [line.strip() for line in section_text.split('\n') if line.strip()]
                    items.extend([line for line in lines if len(line) > 10])  # Filter short lines
    
    # Remove duplicates while preserving order
    seen = set()
    unique_items = []
    for item in items:
        item_clean = item.lower().strip()
        if item_clean not in seen and len(item_clean) > 5:
            seen.add(item_clean)
            unique_items.append(item)
    
    return unique_items[:10]  # Limit to 10 items per section


def _extract_risk_score(text: str) -> int | None:
    """
    Extract numeric risk score from text.
    
    Args:
        text: Text to search
    
    Returns:
        Risk score (1-10) or None if not found
    """
    # Look for patterns like "risk score: 7", "score: 8/10", "risk level: 6"
    patterns = [
        r'risk\s+score[:\s]+(\d+)',
        r'score[:\s]+(\d+)\s*/\s*10',
        r'overall\s+risk[:\s]+(\d+)',
        r'risk\s+level[:\s]+(\d+)',
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text.lower())
        if match:
            score = int(match.group(1))
            # Validate and cap between 1-10
            if 1 <= score <= 10:
                return score
    
    return None


def _extract_confidence_level(text: str) -> str | None:
    """
    Extract confidence level from text.
    
    Args:
        text: Text to search
    
    Returns:
        Confidence level (high/medium/low) or None if not found
    """
    text_lower = text.lower()
    
    # Look for explicit confidence statements
    patterns = [
        r'confidence[:\s]+(high|medium|low)',
        r'confidence\s+level[:\s]+(high|medium|low)',
        r'(high|medium|low)\s+confidence',
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text_lower)
        if match:
            level = match.group(1)
            return level
    
    return None


def format_recommendation(context: DecisionContext) -> str:
    """
    Format final recommendation from context.
    
    Args:
        context: Complete decision context
    
    Returns:
        Formatted recommendation string
    """
    sections = []
    
    # Header
    sections.append("=== AGRICULTURAL RISK ASSESSMENT ===\n")
    
    # Query summary
    sections.append(f"Query: {context.raw_query}\n")
    
    # Entities
    if context.entities:
        sections.append("Extracted Information:")
        for key, value in context.entities.items():
            if value:
                sections.append(f"  - {key.title()}: {value}")
        sections.append("")
    
    # Weather conditions
    if context.weather_data and not context.weather_data.get("error"):
        sections.append("Weather Conditions:")
        sections.append(f"  - Temperature: {context.weather_data.get('temperature')}°C")
        sections.append(f"  - Humidity: {context.weather_data.get('humidity')}%")
        sections.append(f"  - Conditions: {context.weather_data.get('conditions')}")
        sections.append("")
    
    # Market data
    if context.market_data:
        sections.append("Market Information:")
        sections.append(f"  - Demand: {context.market_data.get('demand')}")
        sections.append(f"  - Price Range: {context.market_data.get('price_range')}")
        sections.append("")
    
    # Risk scores
    if context.risk_scores:
        sections.append("Risk Assessment:")
        for category, score in context.risk_scores.items():
            risk_level = _get_risk_level(score)
            sections.append(f"  - {category.replace('_', ' ').title()}: {score:.2f} ({risk_level})")
        sections.append("")
    
    # Final recommendation
    if context.final_recommendation:
        sections.append("Recommendations:")
        sections.append(context.final_recommendation)
    
    return "\n".join(sections)


def _get_risk_level(score: float) -> str:
    """
    Convert numeric score to risk level label.
    
    Args:
        score: Risk score (0.0 to 1.0)
    
    Returns:
        Risk level string
    """
    if score < 0.3:
        return "LOW"
    elif score < 0.6:
        return "MODERATE"
    elif score < 0.8:
        return "HIGH"
    else:
        return "CRITICAL"
