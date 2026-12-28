import pyttsx4
import speech_recognition as sr
import webbrowser
from datetime import datetime
import pywhatkit
from config import contacts
from dotenv import load_dotenv
from google import genai


load_dotenv()

client = genai.Client()

engine = pyttsx4.init()

recognizer = sr.Recognizer()

voice = engine.getProperty('voice')
engine.setProperty('rate',170)

def ico_mic():
    with sr.Microphone() as source:
        print("\n Jarvis is callibrating now ...[Please Wait]")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        recognizer.energy_threshold=300
        recognizer.pause_threshold=0.8

def listen():
        with sr.Microphone() as source:
             print("\n Jarvis : Listening...")

             try:
                  audio = recognizer.listen(source, timeout=8, phrase_time_limit=8)
             except sr.WaitTimeoutError:
                  return None

             try:
                  print("\n Jarvis: Recognizing...")
                  query = recognizer.recognize_google(audio, language='en-IN')
                  print(f"\n You said : {query}")
                  return query.lower().strip()

             except Exception:
                  return None

def ask_gemini(question):
     prompt = (
          "You are Jarvis,a voice assistant AI. Call the user Boss like Tony Stark does in Iron Man. "
          "Answer in at most 2 short sentences, plain text only, no sysmbols or markdown.\n\n"
          f"User: {question}\n"
     )             
     try :
          response = client.models.generate_content(
               model="gemini-3.5-flash",
               contents=prompt
          )
          return response.text.strip() or "sorry Boss, I didn't get that. Can you please repeat?"
     except Exception as e:
          print(e)
          return "sorry Boss, I am having trouble connecting to Gemini right now. Please try again later."    

def speak(text):
     print(f"\n Jarvis : {text}")
     engine.say(text)
     engine.runAndWait()

brain = {
    "hello jarvis": "Hi Boss, how can I help you today?",
    "good morning": "Good morning Boss!",
    "what are you doing jarvis" : "Nothing Boss !!",
    "good afternoon": "Good afternoon Boss!",
    "what is your name": "My name is Jarvis, Boss",
    "offline": "Okay sir, shutting down Jarvis systems. See you soon!",
    "who made you": "I am made by Sarthak.. "
    
}


if __name__ == "__main__":
     ico_mic()
     speak("Jarvis system is online boss ...")

is_sleeping = False     

while True:
     user_input = listen()

     if not user_input:
          continue

     # Sleep command check
     elif "go to sleep jarvis" in user_input or "stop listening jarvis" in user_input or "mute jarvis" in user_input:
          is_sleeping = True
          speak("Going to sleep, Boss.")
          continue
                      
     # Wake up command check
     elif "wake up" in user_input or "jarvis wake up" in user_input or "wake up Jarvis" in user_input:
          is_sleeping = False
          speak("Online and ready, Boss.")
          continue
                      
     # Agar Jarvis so raha hai toh baaki baatein ignore karega
     elif is_sleeping:
          print("(JARVIS is sleeping... ignoring conversation)")
          continue  

     if user_input == "offline":
          speak(brain["offline"])
          break

     elif 'what time is it jarvis' in user_input or 'tell me the time jarvis' in user_input:
          now = datetime.now().strftime("%I:%M %p")
          speak(f"It's {now}, Boss")

     elif user_input in brain:
          speak(brain[user_input])

     elif 'open youtube jarvis' in user_input:
          speak("opening youtube Boss")
          webbrowser.open("https://www.youtube.com")

     elif 'open google jarvis' in user_input:
          speak("opening Google Boss")
          webbrowser.open("https://www.google.com") 

     elif 'search on youtube' in user_input:
             search_term = user_input.replace('search on youtube', '').strip()
             speak(f"Searching {search_term} on Youtube Boss...")
             webbrowser.open(f"https://www.youtube.com/results?search_query={search_term}")
     
     elif 'search on google' in user_input:
             search_term = user_input.replace('search on google', '').strip()
             speak(f"Searching {search_term} on Google Boss...")
             webbrowser.open(f"https://www.google.com/search?q={search_term}")  

     elif 'open instagram jarvis' in user_input:
          speak("Opening instagram Boss")
          webbrowser.open("https://www.instagram.com")         
              

     elif 'send a message' in user_input:
          speak("Who should i send the message, Boss")
          name = listen()

          message = None

          if name in contacts:
               speak(f"What message should i send to {name}, Boss")
               message = listen()     

          if message: 
               speak("Sending your message Boss")
               pywhatkit.sendwhatmsg_instantly(contacts[name], message, wait_time=5)
          else: 
               speak("I didn't catch the message, Boss")   

     else:
          matched = False

          for phrase in brain:
               if phrase in user_input:
                    matched = True 
                    speak(brain[phrase])
                    break

          if not matched:
            speak(ask_gemini(user_input))
            continue  
