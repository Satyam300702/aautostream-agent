from agent.intent import detect_intent
from agent.rag import answer_from_knowledge_base
from agent.tools import mock_lead_capture
from agent.graph import state

print("🤖 AutoStream AI Agent is running...\n")

while True:
    user_input = input("User: ")

    intent = detect_intent(user_input)

    # 1️⃣ Greeting
    if intent == "greeting":
        print("Agent: Hi! I can help you with AutoStream pricing and plans.")

    # 2️⃣ Product / Pricing Query (RAG)
    elif intent == "product_query":
        response = answer_from_knowledge_base(user_input)
        print("Agent:", response)

    # 3️⃣ High-Intent Lead
    elif intent == "high_intent":
        print("Agent: Great! I just need a few details to get you started.")

        if not state["name"]:
            state["name"] = input("Agent: May I know your name? ")

        if not state["email"]:
            state["email"] = input("Agent: Your email address? ")

        if not state["platform"]:
            state["platform"] = input(
                "Agent: Which platform do you create content on (YouTube, Instagram, etc.)? "
            )

        # Trigger tool ONLY after all details are collected
        if state["name"] and state["email"] and state["platform"]:
            mock_lead_capture(
                state["name"],
                state["email"],
                state["platform"]
            )
            print("\nAgent: Thanks! Our team will reach out to you soon.")
            break

    else:
        print("Agent: I'm not sure I understood that. Could you rephrase?")
