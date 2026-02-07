import google.generativeai as genai

class NLPModel:
    def get_model(self):
        GOOGLE_API_KEY="AIzaSyD-q1nppqvGKhNQAhs8B4JxQ0zDDw_y03s"
        try:
            genai.configure(api_key=GOOGLE_API_KEY)
            model = genai.GenerativeModel("gemini-2.5-flash")
            return model
        except Exception as e:
            print(e)
    

class NLPApp(NLPModel):
    def __init__(self):
        self.__database={}
        self.first_menu()

    def first_menu(self):
        first_input=input("""
        Hi How would you like to process?
            1. Not a member? Register
            2. Already a member? Login
            3. Exit1
                        """)
        if first_input=="1":
            # Register
            self.__register()
        elif first_input=="2":
            # login
            self.__login()
        else:
            exit() 
    def second_menu(self):
        second_input=input("""
        Choose an option:
            1. Sentiment Analysis
            2. Language Translation
            3. Language Detection
            4. Exit               
                        """)  
        if second_input=="1":
            # Sentiment Analysis
            self.__sentiment_analysis()
        elif second_input=="2":
            # Language Translation
            self.__language_translation()
        elif second_input=="3":
            # Language Detection
            self.__language_detection()
        else:
            exit()      
    def __register(self):
        name=input("Enter your name: ")
        email=input("Enter your email: ")
        password=input("Enter your password: ")
        if email in self.__database:
            print("User already exists! Please login.")
            self.first_menu()
        else:    
            self.__database[email]=[name,password]
            print("Registration Successful!")
            print(self.__database)
        self.first_menu()    

    def __login(self):
        email=input("Enter your email: ")
        password=input("Enter your password: ")
        if email in self.__database: 
            if self.__database[email][1]==password:
                print("Login Successful!")
                self.second_menu()
            else:
                print("Invalid credentials! Please try again.")
                self.__login()
        else:
            print("User does not exist! Please register.")
            self.first_menu()  

    def __sentiment_analysis(self):
        input_text=input("Enter the text for sentiment analysis: ")   
        model=super().get_model()
        prompt="sentiment review: '"+input_text+"'" 
        response = model.generate_content(prompt)
        result=response.text
        print("Sentiment Analysis Result: ",result)
        self.second_menu()   

    def __language_translation(self):
        input_text=input("Enter the text for language translation: ")   
        model=super().get_model()        
        prompt="Translate the following text to Hindi: '"+input_text+"'" 
        response = model.generate_content(prompt)       
        result=response.text
        print("Language Translation Result: ",result)
        self.second_menu()

    def __language_detection(self):
        input_text=input("Enter the text for language detection: ")   
        model=super().get_model()        
        prompt="Detect the language of the following text: '"+input_text+"'" 
        response = model.generate_content(prompt)       
        result=response.text
        print("Language Detection Result: ",result)
        self.second_menu()                     

if __name__=="__main__":
    NLP=NLPApp()            