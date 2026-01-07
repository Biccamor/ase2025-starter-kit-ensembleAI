import requests
import os

submission_path = "predictions/python-practice-random.jsonl"

url = "http://localhost:8000/evaluate"
stage = "practice"


files = {"submission_file": open(submission_path, "rb")}
data = {"stage": stage, 'language': 'python'}

response = requests.post(url, files=files, data=data)
print(response.json())