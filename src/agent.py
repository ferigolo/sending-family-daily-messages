import os
from time import sleep
from dotenv import load_dotenv
from google import genai

from selenium.webdriver import Keys
from selenium.webdriver.remote.webelement import WebElement
from string import Template

from contacts import Contact

# Initialize the client using your environment variable
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
assert api_key
client = genai.Client(api_key=api_key)

base_rules = [
    "Keep it under 4 sentences",
    "Sound like a real human (me), not a bot. Do not introduce yourself as an AI",
    "Make it in Portuguese Br",
    "Do not show much enthusiasm",
    "Future wheather information may be included only if there's something worth pointing out",
    "Do NOT assume the contact lives in the same city/location as me",
    "Do not say goodbye",
]

prompt_header = Template(
    'You are my personal assistant managing my WhatsApp communications. Draft a single, short, and natural-sounding daily update message for "${contact_name}".'
)


def get_formatted_context(context: dict):
    return "\n".join(
        (
            f"- {key}: {", ".join(value) if isinstance(value, (list, tuple)) else value }"
            for key, value in context.items()
        )
    )


def generate_message(
    contact: Contact,
    context: dict | None,
    prompt: str | None = None,
):
    print(f"Thinking of a message for {contact.name}...")

    # The System Prompt defines the agent's persona and rules
    if not context:
        return "Bom dia, tudo bem?"

    prompt = prompt or f"""
{prompt_header.substitute(contact_name=contact.name)}. {f"Today is its birthday ({contact.birthday.date().isoformat()}). Enforce it." if contact.is_its_birthday else ""}

Here is the context for today:
{get_formatted_context(context)}

Rules:
{"\n".join(f"- {rule}" for rule in base_rules + ["Try to add the contact name in the message", "If there's a holiday today and the contact may be related to it, say something nice about it"])}
    """
    
    # Call the model (Flash is perfect for fast, text-based tasks)
    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=prompt,
    )
    return response.text.strip()


def send_generated_message(message: str, input_box: WebElement):
    for c in message:
        input_box.send_keys(c)
    input_box.send_keys(Keys.ENTER)
    sleep(2)


def generate_second_message_prompt(
    prev_msg: str,
    contact: Contact,
    context: dict,
):
    return f"""
{prompt_header.substitute(contact_name=contact.name)}. {f"Today is its birthday ({contact.birthday.date().isoformat()}). Enforce it." if contact.is_its_birthday else ""}
This is the second message sent. The previous one were:

'{prev_msg}'

Generate a second message continuing the first one. This is the context use:
{get_formatted_context(context)}

Rules:
{"\n".join(f"- {rule}" for rule in base_rules + ["Do not repeat the same information from the first message, but feel free to expand on it.", "If the first message is already complete, you can use this second message to add a closing or ask a question related to the context."])}
    """
