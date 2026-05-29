# --- CodeAlpha Internship: Task 4 (Basic Chatbot) ---
# Muzamil Hussain - Student ID: CA/DF1/65534

def my_chatbot():
    # Shuruat ka welcome message
    print("Chatbot: Assalam-o-Alaikum! Main aapka chota sa assistant hoon. (Type 'bye' to exit)")
    
    while True:
        # User se input lena aur usay small letters mein badalna
        user_input = input("You: ").lower().strip()
        
        # 1. Khairiyat poochne par jawab
        if "hello" in user_input or "hi" in user_input:
            print("Chatbot: Hello! Kaise hain aap? Main aapki kya madad kar sakta hoon?")
            
        elif "how are you" in user_input or "kaise ho" in user_input:
            print("Chatbot: Alhamdullilah, main bilkul theek hoon! Aap batayein?")
            
        # 2. Internship ya CodeAlpha ke baare mein poochne par jawab
        elif "codealpha" in user_input or "internship" in user_input:
            print("Chatbot: Wah! CodeAlpha ki Python internship to kamaal ki hai. Aapka kaun sa task chal raha hai?")
            
        # 3. Time ya name poochne par jawab
        elif "your name" in user_input or "naam kya hai" in user_input:
            print("Chatbot: Mera koi khaas naam nahi hai, main bas ek simple Python chatbot hoon!")
            
        # 4. Game ya coding ke baare mein baat
        elif "python" in user_input or "coding" in user_input:
            print("Chatbot: Python seekhna boht mazaydar hai! Mujhe bhi coding pasand hai.")
            
        # 5. Chat khatam karne ke liye
        elif "bye" in user_input or "goodbye" in user_input or "allah hafiz" in user_input:
            print("Chatbot: Allah Hafiz! Apna khayal rakhiega aur achi coding kariyega!")
            break  # Loop ko rokne ke liye
            
        # 6. Agar kuch samajh na aaye (Default Reply)
        else:
            print("Chatbot: Hmmm, mujhe is baat ka sahi se pata nahi chala. Kuch aur poochein?")

# Program ko chalane ke liye function ko call karna
my_chatbot()