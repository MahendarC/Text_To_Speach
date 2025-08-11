from gtts import gTTS
import os

# Text and language
text = ("Hello Mahendar, this is a test of Indian English text to speech." 
    "We are currently testing the voice output system to ensure clarity, "
    "pronunciation, and fluency. "
    "This message is being generated automatically for demonstration purposes. "
    "Please confirm if the audio is clear and understandable. "
    "Thank you for your attention.")
language = "en"
tld = "co.in"  # Use .co.in for Indian accent

# Generate speech
speech = gTTS(text=text, lang=language, tld=tld, slow=False)
speech.save("hello_indian.mp3")

# Play the MP3 (Windows only)
os.system("start hello_indian.mp3")


