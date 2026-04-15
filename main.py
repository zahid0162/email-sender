from fastapi import FastAPI
from pydantic import BaseModel
from agent import generate_email
from email_tool import send_email

app = FastAPI()

class EmailRequest(BaseModel):
    sender_email: str
    sender_password: str
    to: str
    purpose: str
    tone: str
    approve: bool = False

@app.post("/generate")
def generate(req: EmailRequest):
    draft = generate_email(req.to, req.purpose, req.tone)
    return {"draft": draft}

@app.post("/send")
def send(req: EmailRequest):

    if not req.approve:
        return {"error": "Email not approved"}

    draft = generate_email(req.to, req.purpose, req.tone)

    subject = draft.split("SUBJECT:")[1].split("BODY:")[0].strip()
    body = draft.split("BODY:")[1].strip()

    result = send_email(
        req.sender_email,
        req.sender_password,
        req.to,
        subject,
        body
    )

    return {"status": result}