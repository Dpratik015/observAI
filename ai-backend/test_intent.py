from services.intent_service import detect_intent

#intent = detect_intent("How many pods are running?")
#intent = detect_intent("Hello")
#intent = detect_intent("Why are my pods restarting?")
#intent = detect_intent("What is CPU usage of my each pod?")
#intent = detect_intent("Why are logs of my payment-service pod?")
intent = detect_intent("Why is payment-service restarting?")
print(intent)