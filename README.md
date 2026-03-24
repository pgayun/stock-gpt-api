# Stock GPT Bundle

## Files
- main.py: FastAPI server example
- openapi.yaml: schema for GPT Action
- instructions.txt: GPT instructions
- requirements.txt: Python dependencies

## Local run
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

## Deploy on Render
- Build Command: `pip install -r requirements.txt`
- Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

## After deploy
1. Open `openapi.yaml`
2. Replace `https://YOUR-DOMAIN.com` with your deployed Render URL
3. Paste the whole schema into GPT > Configure > Actions > Create new action
4. Paste `instructions.txt` into GPT Instructions
