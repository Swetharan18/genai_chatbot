from flask import Flask
import pandas as pd 
import google.generativeai as genai
from dotenv import load_dotenv
import os 

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model=genai.GenerativeModel("gemini-2.5-flash")

df=pd.read_csv("qa_data (1).csv")

context_text=""
for _,row in df.iterrows():
    context_text +=f"Q: {row['question']}\nA:{row['answer']}\n\n"

def ask_gemini(query):
    prompt =f"""
You are a Q&A assistant.

Answer ONLY using the context below.
If the answer is not present, say: No relevant Q&A found.

Context:
{context_text}

Question: {query}
"""
    response=model.generate_content(prompt)
    return response.text.strip()

print("RAG Custome Q&A ChatBot")
print("Enter exit come outside or terminate")

while True:
    user_input=input("You :")
    if user_input.lower()=="exit":
        print("GOODBYE")
        break
    answer=ask_gemini(user_input)
    print(f"{answer}\n")  