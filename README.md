# JARVIS Backend (starter)

This starter backend matches JARVIS V3.0's expected API:
- POST /api/chat with JSON: {"message":"Hello","history":[]}
- Response JSON: {"reply":"..."}

## Deploy on Render
1. Upload this folder to a GitHub repository.
2. In Render, choose New -> Blueprint (or Web Service) and connect the repository.
3. Render reads `render.yaml` and deploys the service.
4. Your real service address will look like `https://jarvis-api.onrender.com`.
5. In JARVIS V3.0 settings, enter the real service address plus `/api/chat`.

Important:
- The URL above is an example, not a live service.
- This starter only confirms connectivity; it is not an AI model yet.
- Later, add your AI provider key as a Render environment variable. Never put API keys in the HTML/browser.
