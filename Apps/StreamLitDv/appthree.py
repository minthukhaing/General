import sqlite3
import streamlit as st
conn = sqlite3.connect("social.db", check_same_thread=False)
c = conn.cursor()

def init_db():
    c.execute('''CREATE TABLE IF NOT EXISTS posts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        content TEXT
    )''')

    c.execute('''CREATE TABLE IF NOT EXISTS comments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        post_id INTEGER,
        username TEXT,
        comment TEXT
    )''')

    c.execute('''CREATE TABLE IF NOT EXISTS reactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        post_id INTEGER,
        username TEXT,
        reaction TEXT
    )''')

    conn.commit()

init_db()
st.set_page_config(page_title="📘 Social Demo", layout="centered")
st.title("📘 Facebook Style Reaction & Comment System")

# Add Post
st.subheader("➕ Create a Post")
post_content = st.text_area("Write your post here...")
if st.button("Post"):
    c.execute("INSERT INTO posts (content) VALUES (?)", (post_content,))
    conn.commit()
    st.success("✅ Post created.")

# Fetch all posts
c.execute("SELECT * FROM posts ORDER BY id DESC")
all_posts = c.fetchall()

REACTIONS = ["Like", "Love", "Haha", "Sad", "Angry"]

st.subheader("📰 Posts Feed")

for post in all_posts:
    post_id, content = post
    st.markdown(f"**📝 Post #{post_id}:** {content}")

    # Reactions Summary
    c.execute("SELECT reaction, COUNT(*) FROM reactions WHERE post_id=? GROUP BY reaction", (post_id,))
    reaction_summary = c.fetchall()
    reaction_text = " | ".join([f"{r[0]}: {r[1]}" for r in reaction_summary])
    st.caption("📊 " + (reaction_text or "No reactions yet"))

    # React
    with st.form(f"react_form_{post_id}", clear_on_submit=True):
        col1, col2 = st.columns([2, 1])
        with col1:
            username = st.text_input(f"Enter your name to react", key=f"user_{post_id}")
        with col2:
            reaction = st.selectbox("Reaction", REACTIONS, key=f"react_{post_id}")
        if st.form_submit_button("React"):
            c.execute("DELETE FROM reactions WHERE post_id=? AND username=?", (post_id, username))
            c.execute("INSERT INTO reactions (post_id, username, reaction) VALUES (?, ?, ?)", (post_id, username, reaction))
            conn.commit()
            st.success("Reaction submitted!")

    # Comments
    st.markdown("**💬 Comments:**")
    c.execute("SELECT username, comment FROM comments WHERE post_id=?", (post_id,))
    for u, cm in c.fetchall():
        st.markdown(f"- **{u}**: {cm}")

    with st.form(f"comment_form_{post_id}", clear_on_submit=True):
        username = st.text_input("Your name", key=f"c_user_{post_id}")
        comment = st.text_input("Write a comment...", key=f"cmt_{post_id}")
        if st.form_submit_button("Post Comment"):
            c.execute("INSERT INTO comments (post_id, username, comment) VALUES (?, ?, ?)", (post_id, username, comment))
            conn.commit()
            st.success("Comment added.")

    st.markdown("---")
