import gradio as gr
import os
from datetime import datetime
import time
FOLDER_PATH = "C:\\Users\\user\\Desktop\\Newfolder\\Gradio\\Notes"
os.makedirs(FOLDER_PATH, exist_ok=True)

def chat(message, history):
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
          for i in range(len(message)):    
             time.sleep(2) 
     yield message

def vote(data: gr.LikeData):
    if data.liked:
        print("You upvoted this response: " + data.value["value"])
    else:
        print("You downvoted this response: " + data.value["value"])

with gr.Blocks() as demo:
    gr.Markdown("# ဥပဒေဆိုင်ရာအမေးအဖြေ")
    with gr.Row(equal_height=True):
        # Left Column: File Management
        with gr.Column(scale=1):
             #file functioin များထည့်ရန်ထည့်ရန်
             gr.Markdown("Chat History")
             
        with gr.Column(scale=2):
             chatbot = gr.Chatbot(placeholder="<strong>Your Personal Yes-Man</strong><br>Ask Me Anything")
             chatbot.like(vote, None, None)
             gr.ChatInterface(
                 fn=chat, 
                 type="messages", 
                 chatbot=chatbot,
                 autofocus=True,
                 editable=True
                 )
demo.launch()