from google import genai
from dotenv import load_dotenv
import os


# loading the environment variable
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# initializing a client
client = genai.Client(api_key=api_key)


# Error Debugger function
def error_debugger(images, solution_type):

    if solution_type == "Hints":
        prompt = """You are an expert programming debugger and teacher.
        DO NOT give the full corrected code
        Only provide guidance and point out mistakes
        Explain what might be wrong and where
        Help the user think and fix it themselves
        Give small suggestions to help the user think"""

        response = client.models.generate_content(
            model = "gemini-3-flash-preview",
            contents = [images, prompt]
        )

    if solution_type == "Full solution code":
        prompt = """You are an expert programming debugger and teacher.
        Fix the code completely
        Provide the corrected version
        Briefly explain what was wrong
        Keep explanation short"""

        response = client.models.generate_content(
            model = "gemini-3-flash-preview",
            contents = [images, prompt]
        )

    return response.text