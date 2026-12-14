# AI Lead Assistant for Real Estate Agents

Never lose a property enquiry again.

## The problem
Agents lose leads when enquiries arrive at night or during viewings and nobody replies fast enough.

## What this does
1. Replies to every enquiry in seconds, using only the agent's real listings (it never invents properties or prices)
2. Scores each lead as hot, warm, or cold, with a one-line reason
3. Saves every lead to a spreadsheet
4. Sends the agent an instant alert for hot leads only

## How it works
Customer message -> AI reply -> lead score -> saved -> alert if hot

## Built with
Python, Claude API, ntfy (alerts)

## Run it yourself
1. Install: `pip install -r requirements.txt`
2. Set your keys in the terminal: `ANTHROPIC_API_KEY` and `NTFY_TOPIC`
3. Run: `python app.py`

## Built by
Olaiya Habeeb