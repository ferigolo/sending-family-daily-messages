# **📱 WPP Automation \- Daily Family Messenger**

**WPP Automation** is a Python-based robotic assistant that automatically sends personalized, daily WhatsApp messages to your family members. Instead of relying on static templates, this project uses **Google Gemini AI** to generate natural, conversational messages in Portuguese (BR) based on real-world daily context.

## **✨ Features**

* **🧠 AI-Powered Messages:** Uses google-genai (Gemini Flash) to craft short, human-like updates.
* **🌤️ Context-Aware:** Integrates external APIs to enrich messages with:
  * **Weather Data:** Local weather in Florianópolis via HG Brasil.
  * **Holidays:** Upcoming Brazilian holidays via Brasil API.
  * **News:** Random top headline links via GNews API.
  * **Birthdays:** Automatically detects if it's the contact's birthday.
* **🤖 Browser Automation:** Uses selenium to drive WhatsApp Web headlessly (or visibly).
* **💾 Persistent Session:** Saves the Chrome session locally (wpp\_chrome\_profile), so you only need to scan the WhatsApp QR code once\!
* **🖥️ OS Integration:** Includes a bash script (on\_system\_boot.sh) with a GUI prompt (zenity) to run the automation automatically upon system boot (Linux).

## **📋 Prerequisites**

* **Python:** \>= 3.14.0 (as defined in .python-version)
* **Package Manager:** [uv](https://github.com/astral-sh/uv)
* **Browser:** Google Chrome installed on your system.

## **🚀 Installation & Setup**

1. **Clone the repository and enter the directory:**
   cd wpp-automation
2. **Set up the virtual environment and install dependencies using uv:**
   uv sync
3. **Configure Environment Variables:**
   Create a .env file in the root directory and add your API keys:
   GEMINI\_API\_KEY="your\_gemini\_api\_key\_here"
   NEWS\_API\_KEY="your\_gnews\_api\_key\_here"
   WEATHER\_API\_KEY="your\_hgbrasil\_weather\_api\_key\_here"
   GIPHY\_API\_KEY="your\_giphy\_api\_key\_here"

   \# Optional (If using the Google Calendar integration in the future)
   GOOGLE\_CLIENT\_ID="your\_google\_client\_id"
   GOOGLE\_CLIENT\_SECRET\_KEY="your\_google\_client\_secret"
4. **Add Your Contacts:**
   Edit the src/contacts.py file to include the family members you want to message. Ensure the phone numbers include the country code (e.g., \+55...).
   CONTACTS \= \[
   Contact(name="Dad", phone="+5555999999999", birthday=datetime(1957, 7, 16)),
   Contact(name="Mom", phone="+55559888888888", birthday=datetime(1964, 5, 16)),
   \]

## **💻 Usage**

### **First Run (Authentication)**

During the very first execution, Selenium needs to authenticate with WhatsApp Web. You may need to temporarily disable headless mode in src/main.py (remove or comment out \--headless=new) so you can scan the QR Code with your phone.
Run the script:
uv run src/main.py

*Once scanned, the session is saved in wpp\_chrome\_profile/, and subsequent runs will log in automatically.*

### **Automated Daily Run (Linux)**

The project includes on\_system\_boot.sh. This script checks if the automation has already been run today by checking logs.txt. If not, it uses zenity to pop up a confirmation dialog asking if you want to run the WhatsApp automation.
To run it on boot, you can add it to your Ubuntu/Linux Startup Applications or trigger it via a systemd user service.

## **📁 Project Structure**

* src/main.py: The entry point that orchestrates context gathering, message generation, and Selenium automation.
* src/agent.py: Handles interactions with the Gemini AI model, enforcing conversation rules and injecting context.
* src/context.py: Consolidates daily data (weather, holidays).
* src/contacts.py: Dataclasses and lists storing your contact data.
* src/apis/: Contains modules for external API fetching (weather\_api.py, brazil\_api.py, news\_api.py, gif\_api.py).
* src/google\_calendar/: Setup for authenticating and fetching upcoming Google Calendar events.

## **⚠️ Disclaimer**

Automating WhatsApp via Selenium violates WhatsApp's Terms of Service. This script is intended for personal, low-volume use (like messaging your parents daily) with built-in delays to mimic human behavior. Use at your own risk.
