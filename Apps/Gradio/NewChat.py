import gradio as gr
import os
from datetime import datetime
import time

# Folder setup
FOLDER_PATH = "C:\\Users\\user\\Desktop\\Newfolder\\Gradio\\Notes"
os.makedirs(FOLDER_PATH, exist_ok=True)

# Global variable to store the current chat file path
current_file_path = None

def slow_echo(message, history):
    global current_file_path  # Use global to persist the file path across function calls

    # Detect new chat event
    if not history:  # If history is empty, it's a new chat
        print("🌟 New Chat Started! 🌟")
        new_file_name = f"chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        current_file_path = os.path.join(FOLDER_PATH, new_file_name)

    # Ensure current_file_path is valid before proceeding
    if not current_file_path:
        raise ValueError("No valid file path found. Please start a new chat.")
    
    # Write to the file only if current_file_path is valid
    with open(current_file_path, "a", encoding="utf-8") as f:
        f.write(f"Question: {message}\nAnswer: {message}\n")

    # Process the message character by character
    for i in range(len(message)):
        time.sleep(0.05)       
        yield "You typed: " + message[: i + 1]

def parse_chat_history(file_name):
    file_path = os.path.join(FOLDER_PATH, file_name)
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return []
    
    # Read the file and parse the chat history
    chat_history = []
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
        user_message = None
        bot_message = None
        for line in lines:
            line = line.strip()
            if line.startswith("Question:"):
                user_message = line.replace("Question:", "").strip()
            elif line.startswith("Answer:"):
                bot_message = line.replace("Answer:", "").strip()
                if user_message and bot_message:
                    chat_history.append((user_message, bot_message))
                    user_message = None
                    bot_message = None
    print(f"Parsed chat history: {chat_history}")  # Debugging: Print parsed history
    return chat_history

def list_files_as_clickable_list():
    if not os.path.exists(FOLDER_PATH):
        return "<p>No folder found. Please ensure the folder exists.</p>"
    
    # Get all .txt files in the folder
    txt_files = [f for f in os.listdir(FOLDER_PATH) if f.endswith(".txt")]
    
    if not txt_files:
        return "<p>No `.txt` files found in the folder.</p>"
    
    # Format the files as a clickable list
    clickable_list_html = "<div style='max-width: 400px;'>\n"
    for file in txt_files:
        clickable_list_html += f"<p><a href='#' onclick=\"loadFile('{file}')\">{file}</a></p>\n"
    clickable_list_html += "</div>"
    return clickable_list_html

# JavaScript to handle file selection
js_code = """
function loadFile(fileName) {
    console.log(`File selected: ${fileName}`);  // Debugging: Log selected file
    const selectedFileInput = document.querySelector('input[type="text"][name="selected_file"]');
    if (selectedFileInput) {
        selectedFileInput.value = fileName;
        selectedFileInput.dispatchEvent(new Event('input', { bubbles: true }));
    }
}
"""

# Create Gradio interface
with gr.Blocks() as demo:
    # Title and description
    gr.Markdown(" # ဥပဒေဆိုင်ရာအမေးအဖြေ ")
    
    # Layout: Two columns (Left: File List, Right: Chat Interface)
    with gr.Row():
        # Left Column: File List (Clickable List)
        with gr.Column(scale=1):
            gr.Markdown("### Saved Chat Histories")
            file_list_output = gr.HTML(list_files_as_clickable_list())  # Initial file list
            
            # Hidden input to capture selected file name
            selected_file = gr.Textbox(visible=False)
            
            # Periodically update the file list
            def auto_update_file_list():
                while True:
                    time.sleep(2)  # Update every 2 seconds
                    yield list_files_as_clickable_list()
            
            demo.load(auto_update_file_list, inputs=None, outputs=file_list_output)

        # Right Column: Chat Interface
        with gr.Column(scale=2):
            chat_interface = gr.ChatInterface(
                slow_echo,
                type="messages",
                flagging_mode="manual",
                flagging_options=["Like", "Spam", "Inappropriate", "Other"],
                save_history=True,
            )

    # Bind file selection to load chat history
    def load_chat_history(file_name):
        print(f"Loading chat history for file: {file_name}")  # Debugging: Log file name
        if not file_name:
            return []
        chat_history = parse_chat_history(file_name)
        # Ensure the chat history matches the expected format
        formatted_history = [(user, bot) for user, bot in chat_history]
        print(f"Formatted chat history: {formatted_history}")  # Debugging: Log formatted history
        return formatted_history

    # JavaScript to trigger file selection
    demo.load(None, None, None, js=js_code)
    selected_file.change(load_chat_history, inputs=selected_file, outputs=chat_interface.chatbot)

# Launch the Gradio app
if __name__ == "__main__":
    demo.launch()