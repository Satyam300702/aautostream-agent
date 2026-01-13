import json

def load_knowledge_base():
    with open("data/knowledge_base.json", "r") as f:
        return json.load(f)

def answer_from_knowledge_base(user_query):
    kb = load_knowledge_base()
    query = user_query.lower()

    # Pricing related queries
    if "price" in query or "plan" in query:
        return (
            "AutoStream Pricing:\n"
            "🔹 Basic Plan: $29/month – 10 videos/month, 720p\n"
            "🔹 Pro Plan: $79/month – Unlimited videos, 4K resolution, AI captions"
        )

    # Policy related queries
    if "refund" in query or "support" in query:
        return (
            "Policies:\n"
            "• No refunds after 7 days\n"
            "• 24/7 support available only on Pro plan"
        )

    return "I can help you with pricing, plans, or company policies."

