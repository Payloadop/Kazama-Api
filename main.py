from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
import os
import random

app = FastAPI()
FILE_PATH = r"emails.txt"  # Update with your file path

class EmailData(BaseModel):
    email: str
    password: str

def load_emails():
    if not os.path.exists(FILE_PATH):
        raise HTTPException(status_code=404, detail="File not found")
    
    email_list = []
    with open(FILE_PATH, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if ":" in line:
                email, password = line.split(":", 1)
                email_list.append({"email": email, "password": password})
    return email_list

@app.get("/email", response_model=EmailData)
def get_email(email: str = Query(None, description="Email to retrieve")):
    emails = load_emails()
    
    if email:
        for entry in emails:
            if entry["email"] == email:
                return entry
        raise HTTPException(status_code=404, detail="Email not found")
    else:
        # Return a random email if none specified
        return random.choice(emails)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
