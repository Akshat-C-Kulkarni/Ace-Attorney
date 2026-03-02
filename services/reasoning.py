import os
import json
import re
import google.generativeai as genai

def generate_analysis(case_text: str, what_if: str) -> dict:
    """
    Generate legal analysis based on a case text and a changed fact.
    Returns a dictionary with specific keys outlining the legal reasoning.
    """
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable is not set")
        
    genai.configure(api_key=api_key)
    
    # Initialize the specific model
    model = genai.GenerativeModel("gemini-1.5-flash")
    
    # Prompt forcing strict JSON return
    prompt = f"""
You are an expert legal reasoning AI.
Analyze the following case facts and how a "what if" changed fact would alter the legal outcome.

Case Text:
{case_text}

What If Changed Fact:
{what_if}

Based on this, you must output your reasoning as a STRICT JSON object only. Do not include markdown blocks like ```json ... ```, just the raw JSON.
Your JSON must match this exact structure with string values:
{{
  "original_outcome": "describe the likely legal outcome of the original case text",
  "changed_fact": "restate the theoretical changed fact",
  "legal_principle": "explain the applicable legal principle",
  "revised_outcome": "describe the new legal outcome based on the changed fact",
  "reasoning": "explain the legal reasoning connecting the changed fact, legal principle, and revised outcome"
}}
"""
    
    try:
        response = model.generate_content(prompt)
        content = response.text.strip()
        
        # Safely extract JSON in case Gemini outputs markdown formatting
        if content.startswith("```json"):
            content = content[len("```json"):].strip()
        if content.startswith("```"):
            content = content[len("```"):].strip()
        if content.endswith("```"):
            content = content[:-len("```")].strip()
            
        # Regex to find the first JSON-like block if there is extra conversational text
        json_match = re.search(r'\{.*\}', content, re.DOTALL)
        if json_match:
            content = json_match.group(0)
            
        parsed_data = json.loads(content)
        
        # Ensure that all required keys are present
        required_keys = ["original_outcome", "changed_fact", "legal_principle", "revised_outcome", "reasoning"]
        result = {}
        for key in required_keys:
            result[key] = parsed_data.get(key, "")
            
        return result
        
    except json.JSONDecodeError as jde:
        raise ValueError(f"Failed to parse JSON from AI response: {str(jde)}")
    except Exception as e:
        raise RuntimeError(f"Failed to generate analysis: {str(e)}")
