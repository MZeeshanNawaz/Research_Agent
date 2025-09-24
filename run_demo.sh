#!/usr/bin/env bash
set -e
python -m pip install -r requirements.txt
export FLASK_APP=app.api
# start flask in background
nohup flask run --port=5000 > flask.out 2>&1 &
sleep 1
# Call the API to process example.com
curl -s -X POST -H "Content-Type: application/json" -d '{"url":"https://example.com"}' http://127.0.0.1:5000/process
# stop background flask (best effort)
pkill -f "flask run" || true
echo "Demo finished. Inspect research_agent.db for stored rows."
