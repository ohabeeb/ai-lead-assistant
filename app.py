from scorer import score_lead
from leads import save_lead
from replier import reply_to_lead
from alert import send_alert


message = "I have want a 2-bedroom in Ajah, I'll like to talk to you now about this next month"
result = score_lead(message)
reply = reply_to_lead(message)
save_lead(message, result)
if result["score"] == "hot":
    send_alert(f"HOT LEAD: {message}\nWhy: {result['reason']}\nWe replied: {reply}")
print(result["score"])
print(reply)