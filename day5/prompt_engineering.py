


from dotenv import load_dotenv
from groq import Groq
import os

# Load API key from .env
load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Function to send prompt to Groq
def get_response(prompt):

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content


# 1. Role Prompting
print("\n1. ROLE PROMPTING")
print(get_response("Act as a teacher. Explain AI in 2 lines."))


# 2. Context Prompting
print("\n2. CONTEXT PROMPTING")
print(get_response("I am a beginner. Explain AI in simple words."))


# 3. Output Formatting
print("\n3. OUTPUT FORMATTING")
print(get_response("Explain AI in exactly 3 bullet points."))


# 4. Zero-Shot Prompting
print("\n4. ZERO-SHOT PROMPTING")
print(get_response("Classify this sentence as Positive or Negative: I love Python."))


# 5. Few-Shot Prompting
print("\n5. FEW-SHOT PROMPTING")
print(get_response("""
Good: Positive
Bad: Negative

Classify: I hate coding.
"""))


# 6. Fallback Prompting
print("\n6. FALLBACK PROMPTING")
print(get_response("What is an unknown topic called XYZ123? If unsure, say I don't know."))


# 7. Task-Based Prompting
print("\n7. TASK-BASED PROMPTING")
print(get_response("Summarize AI in 2 short sentences."))
