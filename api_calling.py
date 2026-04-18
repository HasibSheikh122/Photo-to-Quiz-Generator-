from google import genai
from dotenv import load_dotenv
from gtts import gTTS
import os, io



# loading thr environment variable
load_dotenv()
my_api_key = os.getenv("GEMINI_API_KEY")

# initializing a client
client = genai.Client(api_key=my_api_key)

# note generator
def note_generator(images):
    prompt = """ছবিটা সংক্ষেপে বাংলায় নোট আকারে লিখো (সর্বোচ্চ ১০০ শব্দ)।
    
    শর্ত:
    - সম্পূর্ণ বাংলা ভাষায় হবে
    - গুরুত্বপূর্ণ পয়েন্টগুলো bullet আকারে দাও
    - markdown ব্যবহার করে section আলাদা করো (যেমন: ## শিরোনাম)
    """

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images, prompt]
    )

    return response.text

def audio_transcription(text):
    speech = gTTS(text, lang='bn', slow=False)
    # speech.save("welcome.mp3")
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer


def quiz_generator(image, difficulty):
    prompt = f"ছবিটা দেখে {difficulty} ডিফিকাল্টির ৫টি প্রশ্ন তৈরি করো। প্রতিটি প্রশ্নের সাথে ৪টি অপশন এবং সঠিক উত্তরও দাও। প্রশ্নগুলো সম্পূর্ণ বাংলায় হবে।"

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[image, prompt]
    )

    return response.text