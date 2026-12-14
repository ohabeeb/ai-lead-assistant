import anthropic
from properties import PROPERTIES

client = anthropic.Anthropic()


def format_properties():
    lines = []
    for p in PROPERTIES:
        if p["status"] == "available":
            lines.append(
                f'{p["id"]}: {p["title"]} in {p["area"]}, '
                f'N{p["price_naira"]:,}, {p["bedrooms"]} bedrooms'
            )
    return "\n".join(lines)

def reply_to_lead(message):
    system = f"""You are a friendly assistant for a real estate agent in Lagos.
                Only offer properties from the list below. Never invent properties or prices.
                If a property is above the customer's budget, say clearly that it is above and by how much.
                If nothing matches, say so, then ask only for details the customer has not given yet.
                Speak directly to the customer: "you" for them and "we" for the agency.
                Keep replies under 80 words.

                Available properties:
                {format_properties()}
                """
    response = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=500,
        system=system,
        messages=[{"role": "user", "content": message}],
    )
    text = ""
    for block in response.content:
        if block.type == "text":
            text += block.text
    return text