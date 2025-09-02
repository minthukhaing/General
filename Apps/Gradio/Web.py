import gradio as gr

# Main categories and their static subcategories
subcategories = {
    "Health": ["Q&A", "Chatbot"],
    "Education": ["Tutor", "Study Plan"],
    "Technology": ["AI Help", "Debug Code"],
    "Travel": ["Plan Trip", "Guide Chat"],
    "Lifestyle": ["Fitness Coach", "Meal Planner"]
}

# Dummy chatbot functions for each subcategory
def qna_chat(message, chat_history):
    response = (f"Question: {message}\nAnswer: {message}\n")
   ## chat_history.append((message, response))
    return response

def chatbot_chat(message, chat_history):
    response = f"General Chatbot: {message}"
    chat_history.append((message, response))
    return response

def tutor_chat(message, chat_history):
    response = f"Tutor: {message}"
    chat_history.append((message, response))
    return response

def study_plan_chat(message, chat_history):
    response = f"Study Plan Helper: {message}"
    chat_history.append((message, response))
    return response

def ai_help_chat(message, chat_history):
    response = f"AI Assistant: {message}"
    chat_history.append((message, response))
    return response

def debug_code_chat(message, chat_history):
    response = f"Debugger: {message}"
    chat_history.append((message, response))
    return response

def plan_trip_chat(message, chat_history):
    response = f"Trip Planner: {message}"
    chat_history.append((message, response))
    return response

def guide_chat(message, chat_history):
    response = f"Travel Guide: {message}"
    chat_history.append((message, response))
    return response

def fitness_coach_chat(message, chat_history):
    response = f"Coach: {message}"
    chat_history.append((message, response))
    return response

def meal_planner_chat(message, chat_history):
    response = f"Meal Planner: {message}"
    chat_history.append((message, response))
    return response

# Map subcategory name to its respective function
chat_functions = {
    "Q&A": qna_chat,
    "Chatbot": chatbot_chat,
    "Tutor": tutor_chat,
    "Study Plan": study_plan_chat,
    "AI Help": ai_help_chat,
    "Debug Code": debug_code_chat,
    "Plan Trip": plan_trip_chat,
    "Guide Chat": guide_chat,
    "Fitness Coach": fitness_coach_chat,
    "Meal Planner": meal_planner_chat,
}

# Toggle visibility of subcategory blocks based on main category
def toggle_subs(category):
    return [gr.update(visible=(cat == category)) for cat in subcategories]

# Hide all subcategory blocks
def hide_all_subs():
    return [gr.update(visible=False)] * len(subcategories)

with gr.Blocks() as demo:
    gr.HTML("<div style='text-align:center; padding:30px;'><h1>Welcome to My Page</h1><h2>မေးလိုရာကိုမေးနိုင်ပါသည်</h2></div>")
    gr.Markdown("# Main Categories")

    # Main Category Buttons
    with gr.Row():
        main_buttons = [gr.Button(cat) for cat in subcategories]
    
    # Subcategory Columns (initially hidden)
    sub_cols = []
    with gr.Row():
        for main_cat, subs in subcategories.items():
            with gr.Column(visible=False) as col:
                with gr.Tabs():
                    for sub in subs:
                        with gr.TabItem(sub):
                            gr.ChatInterface(fn=chat_functions[sub])
                sub_cols.append(col)

    # Back Button at the bottom (small size + secondary variant)
    with gr.Row():
        gr.Column()
        back_btn = gr.Button("Back", variant="secondary", scale=0, min_width=50)
        gr.Column()

    # Event Handlers
    for btn, cat in zip(main_buttons, subcategories):
        btn.click(fn=toggle_subs, inputs=[gr.Textbox(value=cat, visible=False)], outputs=sub_cols)

    back_btn.click(fn=hide_all_subs, outputs=sub_cols)

demo.launch()