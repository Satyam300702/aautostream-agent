def detect_intent(text):
    text = text.lower()

    # 1. Greeting intent
    if any(word in text for word in ["hi", "hello", "hey"]):
        return "greeting"

    # 2. Product or pricing inquiry
    if any(word in text for word in ["price", "pricing", "plan", "cost", "features"]):
        return "product_query"

    # 3. High-intent lead
    if any(word in text for word in ["try", "sign up", "subscribe", "use", "want"]):
        return "high_intent"

    return "unknown"
