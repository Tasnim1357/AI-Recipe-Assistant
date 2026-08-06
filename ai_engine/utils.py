# import requests
# from decouple import config

# GEMINI_API_KEY = config("GEMINI_API_KEY")
# GEMINI_API_URL = "https://api.generativeai.googleapis.com/v1beta2/models/text-bison-001:generateText"

# def generate_recipe_prompt(ingredients_list):
#     """
#     Creates a prompt for Gemini API based on ingredients.
#     """
#     ingredients_str = ", ".join(ingredients_list)
#     prompt = f"Generate a detailed recipe using the following ingredients: {ingredients_str}. Include title, description, and step-by-step instructions."
#     return prompt

# def call_gemini_api(prompt):
#     """
#     Sends the prompt to Gemini API and returns the response text.
#     """
#     headers = {
#         "Authorization": f"Bearer {GEMINI_API_KEY}",
#         "Content-Type": "application/json"
#     }
    
#     payload = {
#         "prompt": prompt,
#         "temperature": 0.7,
#         "maxOutputTokens": 500
#     }

#     response = requests.post(GEMINI_API_URL, json=payload, headers=headers)
#     response.raise_for_status()
    
#     data = response.json()
    
#     # Depending on Gemini API response structure:
#     return data.get("candidates", [{}])[0].get("content", "")



import requests
from decouple import config

GEMINI_API_KEY = config("GEMINI_API_KEY")
GEMINI_MODEL = config(
    "GEMINI_MODEL",
    default="gemini-3.5-flash",
)

GEMINI_API_URL = (
    "https://generativelanguage.googleapis.com/v1beta/"
    f"models/{GEMINI_MODEL}:generateContent"
)


def generate_recipe_prompt(ingredients_list, recipe_description):
    
    ingredients_text = "\n".join(
        [
            f"- {ingredient['name']} ({ingredient['quantity']})"
            for ingredient in ingredients_list
        ]
    )
    """
    Creates a prompt for Gemini based on the supplied ingredients and recipe description.
    """
    if not ingredients_list:
        raise ValueError("At least one ingredient is required.")

    # ingredients_str = ", ".join(
    #     str(ingredient).strip()
    #     for ingredient in ingredients_list
    #     if str(ingredient).strip()
    # )

    # if not ingredients_str:
    #     raise ValueError("At least one valid ingredient is required.")

    ingredients_str = ingredients_text.strip()
    if not ingredients_str:
        raise ValueError("At least one valid ingredient is required.")

    return f"""
Create one complete and detailed recipe using these ingredients with their quantities only nothing else extra:

{ingredients_text} and the following description: {recipe_description}

Return the complete recipe using this exact structure:

# Recipe Title

## Description
Provide a brief description of the recipe.

## Nutrition Information

Provide estimated nutritional breakdown:

- Total calories:
- Calories per serving:
- Protein:
- Carbohydrates:
- Fat:
- Fiber:


## Health Benefits

Explain:
- Why this recipe is healthy
- Benefits of main ingredients
- Who this recipe is suitable for


## Preparation Information
- Preparation time:
- Cooking time:
- Total time:
- Number of servings:
- Difficulty:

## Ingredients
List every ingredient with an exact quantity and unit.
You may include ordinary pantry ingredients such as salt, pepper, oil,
water, herbs, and spices when necessary.

## Equipment
List the cooking equipment needed.

## Instructions
Provide complete, numbered, step-by-step cooking instructions.
Include preparation, cooking temperatures, approximate cooking times,
and clear signs that show when each stage is complete.

## Serving Suggestions
Explain how to serve the dish.

## Storage
Explain how to store leftovers and how long they can be stored.

Do not stop in the middle of a sentence or instruction.
Finish every section before ending the response.
""".strip()


def extract_text_from_response(data):
    """
    Extracts and joins every text part returned by Gemini.
    """
    candidates = data.get("candidates")

    if not candidates:
        prompt_feedback = data.get("promptFeedback", {})
        raise RuntimeError(
            "Gemini returned no candidates. "
            f"Prompt feedback: {prompt_feedback}. "
            f"Full response: {data}"
        )

    candidate = candidates[0]
    content = candidate.get("content", {})
    parts = content.get("parts", [])

    text_parts = [
        part["text"]
        for part in parts
        if isinstance(part, dict) and part.get("text")
    ]

    generated_text = "".join(text_parts).strip()

    if not generated_text:
        raise RuntimeError(
            "Gemini returned no generated text. "
            f"Finish reason: {candidate.get('finishReason', 'UNKNOWN')}. "
            f"Full response: {data}"
        )

    return generated_text, candidate.get("finishReason", "UNKNOWN")


def call_gemini_api(prompt):
    """
    Sends the prompt to Gemini and returns the complete generated text.
    """
    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": GEMINI_API_KEY,
    }

    payload = {
        "contents": [
            {
                "role": "user",
                "parts": [
                    {
                        "text": prompt,
                    }
                ],
            }
        ],
        "generationConfig": {
            "temperature": 0.7,
            "maxOutputTokens": 4096,
        },
    }

    try:
        response = requests.post(
            GEMINI_API_URL,
            json=payload,
            headers=headers,
            timeout=120,
        )

        response.raise_for_status()

    except requests.Timeout as exc:
        raise RuntimeError(
            "Gemini API request timed out before completing."
        ) from exc

    except requests.RequestException as exc:
        error_body = ""

        if exc.response is not None:
            error_body = exc.response.text

        raise RuntimeError(
            f"Gemini API request failed: {exc}. "
            f"Response body: {error_body}"
        ) from exc

    try:
        data = response.json()
    except ValueError as exc:
        raise RuntimeError(
            f"Gemini returned invalid JSON: {response.text}"
        ) from exc

    generated_text, finish_reason = extract_text_from_response(data)

    if finish_reason == "MAX_TOKENS":
        usage = data.get("usageMetadata", {})

        raise RuntimeError(
            "Gemini stopped because it reached maxOutputTokens. "
            "Increase maxOutputTokens or request a shorter response. "
            f"Token usage: {usage}. "
            f"Partial response: {generated_text}"
        )

    if finish_reason not in ("STOP", "UNKNOWN"):
        raise RuntimeError(
            f"Gemini stopped with finish reason: {finish_reason}. "
            f"Partial response: {generated_text}"
        )

    return generated_text