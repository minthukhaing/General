import gradio as gr
import os
from datetime import datetime

# Folder setup
FOLDER_PATH = "C:\\Users\\user\\Desktop\\Newfolder\\Gradio\\Notes"
os.makedirs(FOLDER_PATH, exist_ok=True)

# Utility Functions
def get_file_path(selected_file):
    """Helper to construct file path and validate selection"""
    if not selected_file or selected_file in ["No files found.", "Permission denied accessing folder."]:
        return None
    return os.path.join(FOLDER_PATH, selected_file)

def update_file_list():
    """Update the list of .txt files in the folder"""
    try:
        files = [f for f in os.listdir(FOLDER_PATH) if f.endswith(".txt")]
        return files if files else ["No files found."]
    except PermissionError:
        return ["Permission denied accessing folder."]
    except Exception as e:
        return [f"Error: {str(e)}"]

# Core Functions
def new_chat():
    """Clear chatbot and auto-create a new file"""
    new_file_name = f"chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    file_path = os.path.join(FOLDER_PATH, new_file_name)
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("")
        updated_files = update_file_list()
        return [], gr.Dropdown(choices=updated_files, value=new_file_name)
    except Exception as e:
        return [], gr.Dropdown(choices=update_file_list(), label=f"Error creating file: {str(e)}")

def save_message(selected_file, message):
    """Save message to the selected file"""
    if not message:
        return "မက်ဆေ့ချ် မရိုက်ထည့်ရသေးပါ။"
    file_path = get_file_path(selected_file)
    if not file_path:
        return "ဖိုင်အမည် မရွေးထားပါ။"
    
    try:
        with open(file_path, "a", encoding="utf-8") as f:
            f.write(f"Question: {message}\nAnswer: {message}\n")
        return f"'{selected_file}' ဖိုင်ထဲသို့ အောင်မြင်စွာ သိမ်းပြီးပါပြီ။"
    except Exception as e:
        return f"အမှား: {str(e)}"

def read_file_contents(selected_file, for_chatbot=False):
    """Read file contents for preview or chatbot"""
    file_path = get_file_path(selected_file)
    if not file_path:
        return "", []
    
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        
        if not for_chatbot:
            return content
        
        # Parse for chatbot
        lines = content.strip().split("\n")
        chat_history = []
        for i in range(0, len(lines), 2):
            if i + 1 < len(lines):
                question = lines[i].replace("Question:", "").strip()
                answer = lines[i + 1].replace("Answer:", "").strip()
                chat_history.append((question, answer))
        return content, chat_history
    except Exception as e:
        return f"ဖိုင်ဖတ်ရှုရန် မလုပ်နိုင်ပါ: {str(e)}", []

def chat_response(message, history, selected_file):
    """Handle chat response with auto-save"""
    if not message:
        return "မက်ဆေ့ချ် မရိုက်ထည့်ရသေးပါ။"
    
    if selected_file and selected_file not in ["No files found.", "Permission denied accessing folder."]:
        save_result = save_message(selected_file, message)
        if "အောင်မြင်စွာ သိမ်းပြီး" not in save_result:
            return f"Save မလုပ်နိုင်ခဲ့ပါ: {save_result}"
    
    return message  # Placeholder response

def vote(data: gr.LikeData):
    """Handle upvote/downvote feedback"""
    action = "upvoted" if data.liked else "downvoted"
    print(f"You {action} this response: {data.value['value']}")

# Gradio Interface
with gr.Blocks(title="Dual Chat Interface") as demo:
    gr.Markdown("# ဥပဒေဆိုင်ရာအမေးအဖြေ")
    with gr.Row(equal_height=True):
        # Left Column: File Management
        with gr.Column():
            file_dropdown = gr.Dropdown(choices=update_file_list(), label="History Name")
            with gr.Row():
                clear_button = gr.Button("Clean", size="sm")
                new_chat_button = gr.Button("New Chat", size="sm")
                delete_button = gr.Button("Delete", size="sm")  # New Delete Button
            file_preview = gr.Textbox(label="History", interactive=False, lines=5)
        
        # Right Column: Chat Interface
        with gr.Column(scale=8):
            chatbot = gr.Chatbot(
                placeholder="<strong><br>Ask Me Anything About Law</strong>",
                min_width=250,
                height=500,
            )
            chatbot.like(vote)
            chat_input = gr.Textbox(label="Enter your message here", placeholder="Type your question...")
    
    # Event Handlers
    file_dropdown.change(fn=read_file_contents, inputs=[file_dropdown], outputs=[file_preview, chatbot])
    new_chat_button.click(fn=new_chat, inputs=[], outputs=[chatbot, file_dropdown])
    chat_input.submit(fn=chat_response, inputs=[chat_input, chatbot, file_dropdown], outputs=chatbot)

demo.launch()