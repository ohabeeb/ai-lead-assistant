import json
import anthropic

client = anthropic.Anthropic()

SCORING_RULES = """You score real estate leads.
Read the customer's message and reply with JSON only, no other text:
{"score": "hot" or "warm" or "cold", "reason": "one short sentence"}

hot  = clear budget AND area or bedrooms AND ready soon (wants a viewing or is ready to pay)
warm = some details, but missing budget or timing
cold = vague, just browsing, or no details
"""

def score_lead(message):
    reply = client.messages.create(
        model = "claude-sonnet-5-5",
        max_tokens=300,
        system=SCORING_RULES,
        messages=[{"role": "user", "content": message}]
    )

    text = ""
    for block in reply.content:
        if block.type == "text":
            text += block.text
    return json.loads(text)

if __name__ == "__main__":
    print(score_lead("How much is a flat?"))