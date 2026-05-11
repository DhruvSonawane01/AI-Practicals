# Elementary Rule-Based Chatbot 

# Handles common customer queries using keyword matching 

  

import re 

  

responses = { 

    r"hello|hi|hey":          "Hello! How can I assist you today?", 

    r"product|item|buy":      "We offer a wide range of products. Visit our catalog at shop.example.com.", 

    r"price|cost|charge":     "Prices vary by product. Please check our website or ask for a specific item.", 

    r"order|track|status":    "Provide your Order ID and I will check the status for you.", 

    r"return|refund|replace": "Returns are accepted within 30 days. Email support@example.com to begin.", 

    r"hour|open|timing":      "We are open Monday to Saturday, 9 AM to 6 PM.", 

    r"contact|phone|email":   "Reach us at support@example.com or call 1800-123-456.", 

    r"thank|thanks":          "You are welcome! Have a great day!", 

    r"bye|exit|quit":         "Goodbye! Thank you for contacting us.", 

} 

  

def get_response(user_input): 

    user_input = user_input.lower().strip() 

    for pattern, reply in responses.items(): 

        if re.search(pattern, user_input): 

            return reply 

    return "I am sorry, I did not understand that. Could you please rephrase?" 

  

def main(): 

    print("Customer Support Chatbot (type 'bye' to exit)") 

    print("-" * 50) 

    while True: 

        user = input("You: ").strip() 

        if not user: 

            continue 

        reply = get_response(user) 

        print("Bot:", reply) 

        if re.search(r"bye|exit|quit", user.lower()): 

            break 

  

main() 