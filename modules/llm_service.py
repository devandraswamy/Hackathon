"""
LLM service abstraction layer.
Handles all interactions with language models.
"""
from typing import Optional
import requests
import json
from config import Config


def call_llm(prompt: str) -> str:
    """
    Call LLM via Ollama endpoint.
    
    Args:
        prompt: Input prompt for the LLM
    
    Returns:
        LLM response text
    
    Raises:
        ValueError: If prompt is empty
        RuntimeError: If LLM request fails
    """
    if not prompt or not prompt.strip():
        raise ValueError("Prompt cannot be empty")
    
    try:
        # Prepare request payload
        payload = {
            "model": Config.OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": Config.LLM_TEMPERATURE,
                "num_predict": Config.LLM_MAX_TOKENS
            }
        }
        
        # Make POST request to Ollama
        response = requests.post(
            Config.OLLAMA_ENDPOINT,
            json=payload,
            timeout=Config.LLM_TIMEOUT
        )
        
        response.raise_for_status()
        
        # Parse response
        result = response.json()
        
        if "response" in result:
            return result["response"].strip()
        else:
            raise RuntimeError(f"Unexpected response format: {result}")
            
    except requests.exceptions.Timeout:
        raise RuntimeError(
            f"LLM request timeout after {Config.LLM_TIMEOUT} seconds. "
            "Check if Ollama is running and responsive."
        )
    except requests.exceptions.ConnectionError:
        raise RuntimeError(
            f"Cannot connect to Ollama at {Config.OLLAMA_ENDPOINT}. "
            "Ensure Ollama is running (try: ollama serve)"
        )
    except requests.exceptions.HTTPError as e:
        status_code = e.response.status_code
        try:
            error_detail = e.response.json()
        except:
            error_detail = e.response.text
        
        raise RuntimeError(
            f"LLM request failed with HTTP {status_code}: {error_detail}"
        )
    except json.JSONDecodeError as e:
        raise RuntimeError(f"Failed to parse LLM response: {str(e)}")
    except Exception as e:
        raise RuntimeError(f"Unexpected error calling LLM: {str(e)}")


def call_llm_openai(
    prompt: str,
    model: str = Config.LLM_MODEL,
    temperature: float = Config.LLM_TEMPERATURE,
    max_tokens: int = Config.LLM_MAX_TOKENS
) -> str:
    """
    Call LLM with OpenAI API (legacy function).
    
    Args:
        prompt: Input prompt for the LLM
        model: Model identifier
        temperature: Sampling temperature
        max_tokens: Maximum tokens in response
    
    Returns:
        LLM response text
    """
    if not Config.OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY not configured")
    
    import openai
    
    client = openai.OpenAI(api_key=Config.OPENAI_API_KEY)
    
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature,
        max_tokens=max_tokens
    )
    
    return response.choices[0].message.content.strip()
