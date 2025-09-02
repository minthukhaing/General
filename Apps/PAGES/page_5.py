import streamlit as st
import pandas as pd
import re
import os
from io import BytesIO

# UI Setup
st.set_page_config(page_title="📱 Contact Manager", layout="centered")
st.markdown("""
    <style>
        html, body, [class*="css"] {
            background-color: #0E1117;
            color: #FAFAFA;
        }
        input, textarea, select {
            background-color: #262730;
            color: white;
        }
        .stButton>button {
            color: white;
            background-color: #4A4A4A;
        }
    </style>
""", unsafe_allow_html=True)
st.title("📱 Contact Manager")

# Constants
CSV_FILE = "contacts.csv"

# Session state initialization
if "contacts" not in st.session_state:
    if os.path.exists(CSV_FILE):
        st.session_state.contacts = pd.read_csv(CSV_FILE).to_dict("records")
    else:
        st.session_state.contacts = []

if "edit_index" not in st.session_state:
    st.session_state.edit_index = None

if "new_name" not in st.session_state:
    st.session_state.new_name = ""

if "new_phone" not in st.session_state:
    st.session_state.new_phone = ""

if "sort_by" not in st.session_state:
    st.session_state.sort_by = "name"

# Helper functions
def validate_phone(phone):
    return re.match(r'^\+?\d{7,15}$', phone)

def reset_form():
    st.session_state.new_name = ""
    st.session_state.new_phone = ""
    st.session_state.edit_index = None

def save_to_csv():
    pd.DataFrame(st.session_state.contacts).to_csv(CSV_FILE, index=False)

def download_excel():
    df = pd.DataFrame(st.session_state.contacts)
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Contacts')
    output.seek(0)
    return output


# --- Contact Form ---
with st.form("contact_form"):
    st.subheader("📝 Add / Edit Contact")
    name = st.text_input("Name", value=st.session_state.new_name)
    phone = st.text_input("Phone (+country code optional)", value=st.session_state.new_phone)

    col1, col2 = st.columns(2)
    submitted = col1.form_submit_button("💾 Save")
    cleared = col2.form_submit_button("🧹 Clear")

    if submitted:
        if not name.strip():
            st.error("Name is required.")
        elif not validate_phone(phone):
            st.error("Invalid phone number.")
        else:
            contact = {"name": name.strip(), "phone": phone.strip()}
            if st.session_state.edit_index is None:
                st.session_state.contacts.append(contact)
                st.success(f"✅ Contact '{name}' added!")
            else:
                st.session_state.contacts[st.session_state.edit_index] = contact
                st.success(f"✏️ Contact '{name}' updated!")
            save_to_csv()
            reset_form()
            st.rerun()

    if cleared:
        reset_form()

# --- Search ---
search_query = st.text_input("🔍 Search contacts")
filtered = [
    c for c in st.session_state.contacts
    # if search_query.lower() in c["name"].lower() or search_query.lower() in c["phone"]
    if search_query.lower() in c["name"].lower() or search_query.lower() in str(c["phone"])

] if search_query else st.session_state.contacts

# --- Sort ---
st.session_state.sort_by = st.selectbox("🔃 Sort by", ["name", "phone"])
filtered = sorted(filtered, key=lambda x: str(x[st.session_state.sort_by]).lower())

# --- Contact List Display ---
st.markdown("### 📇 Contact List")
for i, contact in enumerate(filtered):
    st.write(f"**{contact['name']}** - {contact['phone']}")

# --- Export Buttons ---
st.markdown("### 📤 Export Contacts")
col_csv, col_excel = st.columns(2)
with col_csv:
    if os.path.exists(CSV_FILE):
        with open(CSV_FILE, "rb") as f:
            st.download_button("⬇️ Download CSV", f, file_name="contacts.csv", mime="text/csv")
    else:
        st.info("No contacts to download yet.")
with col_excel:
    excel_data = download_excel()
    st.download_button("⬇️ Download Excel", excel_data, file_name="contacts.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")

# --- Summary ---
st.write(f"📊 Total contacts: {len(st.session_state.contacts)}")
