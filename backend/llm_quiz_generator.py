# llm_quiz_generator.py
# Contains a prompt template and a stubbed generator for offline testing.
# When you have Gemini API access, replace the stub with LangChain + langchain-google-genai chain
# using StructuredOutputParser or JsonOutputParser to enforce the schema.

from typing import Dict
import json

PROMPT_TEMPLATE = """You are given the cleaned text of a Wikipedia article and its title.
Create 5-8 multiple choice questions based strictly on the factual content provided.
Each question must include:
- question (string)
- options (array of four distinct answer strings)
- answer (exact text of the correct option)
- difficulty (one of: easy, medium, hard)
- explanation (short, grounded in the article; give section name if possible)

Also return:
- title (string)
- summary (2-3 sentence concise summary grounded in the article)
- key_entities (object with keys: people, organizations, locations; list notable names if present)
- sections (array of section headings)
- related_topics (array of suggested Wikipedia topics for further reading)

Return ONLY valid JSON following this structure (no extra commentary).

Article Title: {title}
Article Text: {article_text}
"""

# Example schema (for reference; use StructuredOutputParser or JsonOutputParser in LangChain)
SCHEMA = {
    "title": "string",
    "summary": "string",
    "key_entities": {"people": [], "organizations": [], "locations": []},
    "sections": [],
    "quiz": [
        {
            "question": "string",
            "options": ["string","string","string","string"],
            "answer": "string",
            "difficulty": "easy",
            "explanation": "string"
        }
    ],
    "related_topics": ["string"]
}

def generate_quiz_from_text(article_text: str, title_hint: str = "") -> Dict:
    # STUB implementation for offline testing.
    # Replace this with LangChain + Gemini initialization when ready.
    summary = (article_text.strip().split("\n")[0][:400] + "...") if article_text else ""
    sample = {
        "title": title_hint or "Article",
        "summary": summary,
        "key_entities": {"people": [], "organizations": [], "locations": []},
        "sections": [],
        "quiz": [
            {
                "question": "Sample: What is the main topic of the article?",
                "options": ["Option A", "Option B", "Option C", "Option D"],
                "answer": "Option A",
                "difficulty": "easy",
                "explanation": "This is a placeholder explanation."
            },
            {
                "question": "Sample: Which of the following is mentioned?",
                "options": ["X", "Y", "Z", "W"],
                "answer": "X",
                "difficulty": "medium",
                "explanation": "This is a placeholder explanation for the sample question."
            }
        ],
        "related_topics": ["Related topic 1", "Related topic 2"]
    }
    return sample
