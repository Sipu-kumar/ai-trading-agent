import time
from google import genai
from app.utils.config import API_KEY

# Create client
client = genai.Client(api_key=API_KEY)

# Models to try in order (primary → fallback)
MODELS = ["gemini-2.5-flash", "gemini-2.0-flash"]
MAX_RETRIES = 3

def get_llm_response(prompt: str) -> str:
    for model in MODELS:
        for attempt in range(1, MAX_RETRIES + 1):
            try:
                print(f"  ⏳ Trying {model} (attempt {attempt}/{MAX_RETRIES})...")
                response = client.models.generate_content(
                    model=model,
                    contents=prompt
                )
                return response.text

            except Exception as e:
                error_msg = str(e)
                # Retry on transient errors (503 overload, 429 rate limit)
                if ("503" in error_msg or "429" in error_msg) and attempt < MAX_RETRIES:
                    wait = 2 ** attempt  # 2s, 4s, 8s
                    print(f"  ⚠️ {model} unavailable, retrying in {wait}s...")
                    time.sleep(wait)
                    continue
                # If all retries exhausted for this model, try the next one
                elif ("503" in error_msg or "429" in error_msg):
                    print(f"  ❌ {model} failed after {MAX_RETRIES} attempts, trying fallback...")
                    break
                else:
                    return f"Error: {error_msg}"

    return "Error: All models are currently unavailable. Please try again later."