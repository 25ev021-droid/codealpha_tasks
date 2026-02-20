def chatbot():
    while True:
        x=input()
        if x.lower()=="hello":
            print("Hi!")
        elif x.lower()=="how are you":
            print("I'm fine, thanks!")
        elif x.lower()=="bye":
            print("Goodbye!")
        break
        
print("Hii welcome to CHATBOT start your conversation!!")
chatbot()
