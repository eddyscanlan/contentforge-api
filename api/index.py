"""
ContentForge API - Vercel Serverless Function
Entry point for Vercel Python runtime.
"""
from api import app  # Import the FastAPI app from api.py

# Vercel Python runtime expects a callable named 'app'
handler = app
