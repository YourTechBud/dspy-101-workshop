import os

import dspy
from dotenv import load_dotenv

from modules.intent_classifier import classify_intent

load_dotenv()

# Configure DSPy with your model
lm = dspy.LM(
    "gemini/gemini-2.5-flash-lite",
    api_key=os.getenv("GOOGLE_API_KEY"),
    cache=False,
)
dspy.configure(lm=lm)

# Check if file exists
if os.path.exists("./classify-intent.json"):
    classify_intent.load(path="./classify-intent.json")

# Make a prediction
prediction = classify_intent(query="I have bought my groceries")

dspy.inspect_history()
print(prediction)
