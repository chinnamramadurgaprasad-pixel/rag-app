import streamlit as st
import requests

API = "http://localhost:8000/api/ask/"

st.title("RAG App (Gemini + Cache)")

query = st.text_input("Ask a question")

if st.button("Submit"):
    if not query.strip():
        st.warning("Please enter a question")
    else:
        try:
            with st.spinner("Thinking..."):
                response = requests.post(API, json={"question": query}, timeout=10)

            # Check status
            if response.status_code != 200:
                st.error(f"API Error: {response.status_code}")
            else:
                res = response.json()

                st.write("### Answer")
                st.write(res.get("answer", "No answer returned"))

                # Cache info
                if res.get("cache_used"):
                    st.success(" Cache Hit")
                else:
                    st.warning("No Cache")

                # Show retrieved docs (optional)
                if "documents" in res:
                    with st.expander(" Retrieved Documents"):
                        for doc in res["documents"]:
                            st.write("- ", doc)

        except requests.exceptions.ConnectionError:
            st.error(" Cannot connect to backend. Is Django server running?")
        except requests.exceptions.Timeout:
            st.error("⏱ Request timed out")
        except Exception as e:
            st.error(f"Unexpected error: {e}")