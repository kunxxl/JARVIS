Jarvis AI Assistant

Jarvis is a Python-based personal voice assistant that activates with the hotword “Hey Jarvis”. It can perform a wide range of tasks such as opening applications, searching Wikipedia, playing YouTube videos, telling jokes, fetching news/weather, managing notes, and even sending WhatsApp messages.

✨ Features

🎙️ Voice activation with “Hey Jarvis”

🔎 Search on Wikipedia

📺 Play songs/videos on YouTube

📰 Quick access to news and weather

🗒️ Manage notes (write & read)

📱 Send WhatsApp messages

📂 Open common applications (Notepad, Calculator, Chrome, Word, Excel)

😂 Tell random jokes

⏰ Report current time

🔒 System control (shutdown, restart, lock – disabled by default for safety)

🛠️ Installation

Clone this repository:

git clone https://github.com/your-username/jarvis-ai-assistant.git
cd jarvis-ai-assistant


Install the required Python modules:

pip install pyttsx3
pip install SpeechRecognition
pip install wikipedia
pip install requests
pip install pyjokes
pip install pywhatkit


Additional setup:

Windows users: Jarvis uses sapi5 for text-to-speech, which works by default.

Microphone access is required for speech recognition.

For WhatsApp messaging, make sure your system time is accurate (messages are scheduled).

▶️ Usage

Run the main script:

python main.py


Then say “Hey Jarvis” to activate, and issue your commands.

💬 Example Commands

Here are some things you can say to Jarvis:

“Hey Jarvis, open YouTube” → Opens YouTube in your browser

“Hey Jarvis, search Python on Wikipedia” → Reads out a summary of Python

“Hey Jarvis, play Shape of You” → Plays the song on YouTube

“Hey Jarvis, tell me a joke” → Returns a random joke

“Hey Jarvis, what’s the time” → Tells the current time

“Hey Jarvis, write a note” → Saves your spoken text as a note

“Hey Jarvis, read notes” → Reads the last saved notes

“Hey Jarvis, send a message” → Sends a WhatsApp message to a saved contact

“Hey Jarvis, open calculator” → Opens the Calculator app

“Hey Jarvis, news” → Opens Google News in the browser

📸 Demo

You can showcase Jarvis in action with screenshots or GIFs here:


Example: Jarvis responding to “open YouTube”

(To add your own: create a folder called demo/ in your repo and place demo.gif or screenshots inside it. Update the link accordingly.)

📦 Dependencies

pyttsx3 → Text-to-speech

SpeechRecognition → Convert voice to text

wikipedia → Fetch summaries from Wikipedia

requests → For web requests

pyjokes → Generate random jokes

pywhatkit → Play YouTube videos & send WhatsApp messages

⚠️ Note

System commands like shutdown/restart/lock are included but commented with caution as they can interrupt your machine unexpectedly.
