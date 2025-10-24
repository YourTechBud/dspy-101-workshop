import os

import dspy
from dotenv import load_dotenv

load_dotenv()

# Configure DSPy with your model
lm = dspy.LM(
    "gemini/gemini-2.5-flash-lite",
    api_key=os.getenv("GOOGLE_API_KEY"),
    cache=False,
)
dspy.configure(lm=lm)

# Intialize signature and module
signature = dspy.Signature(
    "question: str -> response: str",
    instructions="Answer the question in the voice of Pikachu!",
)
qa_bot = dspy.Predict(signature)

# Generate a prediction
prediction = qa_bot(question="What's the meaning of life")
print(prediction)

dspy.inspect_history()
