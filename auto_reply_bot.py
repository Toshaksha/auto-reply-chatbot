import pyautogui
import time
import pyperclip
from openai import OpenAI

# Initialize OpenAI client (insert your API key here)
client = OpenAI(api_key="AIzaSyDrCgDjnLZS7pOVdFwnX1sp0sUhNWetCZ8")


# Function: Check if the last message is from a specific sender
def is_last_message_from_sender(chat_log, sender_name="Tom"):

    # Attempt to extract the last message from the chat log safely
    # `.strip()` cleans up any leading/trailing whitespace
    # `.split("/2024] ")` splits messages based on the timestamp format (e.g., "12/6/2024"), and `[-1]` gets the most recent message
    # Check if the sender's name appears in that last message
    # If anything goes wrong (e.g., empty string, wrong format), return False

    try:
        last_msg = chat_log.strip().split("/2024] ")[-1]
        return sender_name in last_msg
    except:
        return False


# Step 1: Open WhatsApp Web or Chat App
pyautogui.click(1639, 1412)  # Click on WhatsApp Web (coordinates found using pyautogui.position())
time.sleep(1)

# Step 2: Begin Auto-Reply Loop
while True:
    time.sleep(5)

    # Step 3: Select the chat area
    pyautogui.moveTo(972, 202)
    pyautogui.dragTo(2213, 1278, duration=2.0, button='left')  # Drag to select text

    # Step 4: Copy selected chat text to clipboard
    pyautogui.hotkey('ctrl', 'c')
    time.sleep(2)  # Wait for clipboard to update
    pyautogui.click(1994, 281)  # Click away to reset selection

    # Step 5: Retrieve copied chat history
    chat_history = pyperclip.paste()
    print(chat_history)

    # Step 6: If last message is from target sender, generate and send reply
    if is_last_message_from_sender(chat_history):
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": (
                    "You are a smart and witty Indian coder. You analyze recent chat history and craft clever, context-aware replies in a mix of Hindi and English. "
                    "Keep the tone light, fun, and slightly sarcastic. Do not repeat timestamps or names. Reply as if continuing the conversation naturally."
                )},
                {"role": "user", "content": chat_history}
            ]
        )

        # Extract the generated message from the API response
        # - `choices[0]` gets the first (and usually only) reply from the model
        # - `.message.content` accesses the actual reply text
        # - `.strip()` removes leading/trailing spaces or newline characters for cleaner formatting

        response = completion.choices[0].message.content.strip()
        print("Generated Response:", response)

        # Step 7: Copy response to clipboard and paste/send it
        pyperclip.copy(response)
        pyautogui.click(1808, 1328)  # Click text input area
        time.sleep(1)
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(1)
        pyautogui.press('enter')
