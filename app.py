
import streamlit as st
import json
from collections import Counter
from scraper import scrape_quotes

st.set_page_config(
    page_title="Web Scraper Demo",
    page_icon="🔎",
    layout="wide"
)

st.title("🔎 Web Scraper for Quotes")
st.write("Collect quotes, authors, and tags from Quotes to Scrape.")

st.info("Click the button below to start scraping the practice website.")

if st.button("🚀 Start Scraping"):

    with st.spinner("Scraping quotes... Please wait."):
        quotes = scrape_quotes()

    st.session_state["quotes"] = quotes

if "quotes" in st.session_state:

    quotes = st.session_state["quotes"]

    if quotes:
        authors = Counter(q["author"] for q in quotes)
        tags = Counter(
            tag for q in quotes for tag in q["tags"]
        )

        st.success("Scraping completed successfully!")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Quotes", len(quotes))
        col2.metric(
            "Most Quoted Author",
            authors.most_common(1)[0][0]
        )
        col3.metric(
            "Most Common Tag",
            tags.most_common(1)[0][0] if tags else "N/A"
        )

        st.subheader("Collected Quotes")

        display_data = [
            {
                "Quote": q["text"],
                "Author": q["author"],
                "Tags": ", ".join(q["tags"])
            }
            for q in quotes
        ]

        st.dataframe(display_data, use_container_width=True)

        json_data = json.dumps(
            quotes, indent=4, ensure_ascii=False
        )

        txt_data = ""

        for q in quotes:
            txt_data += "Quote: " + q["text"] + "\n"
            txt_data += "Author: " + q["author"] + "\n"
            txt_data += "Tags: " + ", ".join(q["tags"]) + "\n"
            txt_data += "-" * 50 + "\n"

        col4, col5 = st.columns(2)

        with col4:
            st.download_button(
                "Download JSON",
                data=json_data,
                file_name="quotes.json",
                mime="application/json"
            )

        with col5:
            st.download_button(
                "Download TXT",
                data=txt_data,
                file_name="quotes.txt",
                mime="text/plain"
            )

    else:
        st.warning("No quotes were collected. Please try again.")
