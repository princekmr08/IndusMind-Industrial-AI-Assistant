import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Industrial AI Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Industrial AI Assistant");

if "session_id" not in st.session_state:
    st.session_state.session_id = None

# ==========================
# Sidebar
# ==========================

st.sidebar.header("Chat Session")

title = st.sidebar.text_input(
    "Session Title",
    "Industrial Chat"
)

if st.sidebar.button("Create Session"):

    res = requests.post(
        f"{BASE_URL}/chat/session",
        json={
            "title": title
        }
    )

    if res.status_code == 200:

        st.session_state.session_id = res.json()["session_id"]

        st.sidebar.success("Session Created")

        st.sidebar.code(st.session_state.session_id)

    else:

        st.sidebar.error(res.text)

st.sidebar.divider()

uploaded_file = st.sidebar.file_uploader(
    "Upload Document",
    type=["pdf", "docx", "xlsx", "xls", "png", "jpg", "jpeg"]
)

if st.sidebar.button("Upload"):

    if uploaded_file is not None:

        files = {

            "file": (
                uploaded_file.name,
                uploaded_file,
                uploaded_file.type
            )

        }

        response = requests.post(

            f"{BASE_URL}/documents/upload",

            files=files

        )

        if response.status_code == 200:

            st.sidebar.success("Uploaded Successfully")

        else:

            st.sidebar.error(response.text)

st.sidebar.divider()

if st.sidebar.button("Refresh Documents"):

    response = requests.get(
        f"{BASE_URL}/documents"
    )

    if response.status_code == 200:

        st.session_state.documents = response.json()

documents = st.session_state.get("documents", [])

if documents:

    st.sidebar.subheader("Documents")

    for doc in documents:

        c1, c2 = st.sidebar.columns([3,1])

        c1.write(doc["filename"])

        if c2.button(
            "❌",
            key=doc["_id"]
        ):

            requests.delete(

                f"{BASE_URL}/documents/{doc['_id']}"

            )

            st.rerun()

# ==========================
# Chat
# ==========================

st.subheader("Ask Questions")

question = st.text_input(
    "Question"
)

if st.button("Ask"):

    if st.session_state.session_id is None:

        st.error("Create a session first.")

    elif question == "":

        st.warning("Enter a question.")

    else:

        response = requests.post(

            f"{BASE_URL}/chat/ask",

            json={

                "session_id": st.session_state.session_id,

                "question": question

            }

        )

        if response.status_code == 200:

            data = response.json()

            st.success("Answer")

            st.write(data["answer"])

            st.metric(
                "Confidence",
                f"{data['confidence']}%"
            )

            st.subheader("Sources")

            for s in data["sources"]:

                st.write("•", s)

        else:

            st.error(response.text)

# ==========================
# Semantic Search
# ==========================

st.divider()

st.subheader("Semantic Search")

query = st.text_input(
    "Search Query"
)

top_k = st.slider(
    "Top K",
    1,
    10,
    5
)

if st.button("Search"):

    response = requests.post(

        f"{BASE_URL}/search",

        json={

            "query": query,

            "top_k": top_k

        }

    )

    if response.status_code == 200:

        results = response.json()

        for i, item in enumerate(results, 1):

            with st.expander(f"Result {i}"):

                st.write("### Content")

                st.write(item["content"])

                st.write("### Metadata")

                st.json(item["metadata"])

                st.write("Distance:", item["distance"])

    else:

        st.error(response.text)