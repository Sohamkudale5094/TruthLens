from fastapi import FastAPI
from src.routers import user,document_upload,chat

app=FastAPI()

app.include_router(user.router)
app.include_router(document_upload.router)
app.include_router(chat.router)