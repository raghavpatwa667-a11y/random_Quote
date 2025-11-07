# app.py
import streamlit as st
import random
import urllib.parse
import streamlit.components.v1 as components

st.set_page_config(page_title="Random Quote Generator", layout="centered")
st.title("🎲 Random Quote Generator")
st.caption("50 quotes included — click **New Quote** to get a random one.")

QUOTES = [
    ("Be yourself; everyone else is already taken.", "Oscar Wilde"),
    ("Two things are infinite: the universe and human stupidity; and I'm not sure about the universe.", "Albert Einstein"),
    ("So many books, so little time.", "Frank Zappa"),
    ("A room without books is like a body without a soul.", "Marcus Tullius Cicero"),
    ("You only live once, but if you do it right, once is enough.", "Mae West"),
    ("Be the change that you wish to see in the world.", "Mahatma Gandhi"),
    ("In three words I can sum up everything I've learned about life: it goes on.", "Robert Frost"),
    ("If you tell the truth you don't have to remember anything.", "Mark Twain"),
    ("A friend is someone who knows all about you and still loves you.", "Elbert Hubbard"),
    ("To live is the rarest thing in the world. Most people exist, that is all.", "Oscar Wilde"),
    ("Without music, life would be a mistake.", "Friedrich Nietzsche"),
    ("We accept the love we think we deserve.", "Stephen Chbosky"),
    ("I have not failed. I've just found 10,000 ways that won't work.", "Thomas A. Edison"),
    ("If you want to know what a man's like, take a good look at how he treats his inferiors, not his equals.", "J.K. Rowling"),
    ("The only way to do great work is to love what you do.", "Steve Jobs"),
    ("It is never too late to be what you might have been.", "George Eliot"),
    ("Life is what happens to us while we are making other plans.", "Allen Saunders"),
    ("Do what you can, with what you have, where you are.", "Theodore Roosevelt"),
    ("Success is not final, failure is not fatal: it is the courage to continue that counts.", "Winston Churchill"),
    ("Believe you can and you're halfway there.", "Theodore Roosevelt"),
    ("What we think, we become.", "Buddha"),
    ("Happiness is not something ready made. It comes from your own actions.", "Dalai Lama"),
    ("Dream big and dare to fail.", "Norman Vaughan"),
    ("The best way out is always through.", "Robert Frost"),
    ("Keep your face always toward the sunshine—and shadows will fall behind you.", "Walt Whitman"),
    ("Turn your wounds into wisdom.", "Oprah Winfrey"),
    ("The purpose of our lives is to be happy.", "Dalai Lama"),
    ("Strive not to be a success, but rather to be of value.", "Albert Einstein"),
    ("Everything you can imagine is real.", "Pablo Picasso"),
    ("Do not go where the path may lead, go instead where there is no path and leave a trail.", "Ralph Waldo Emerson"),
    ("You miss 100% of the shots you don't take.", "Wayne Gretzky"),
    ("Whether you think you can or you think you can't, you're right.", "Henry Ford"),
    ("The journey of a thousand miles begins with one step.", "Lao Tzu"),
    ("That which does not kill us makes us stronger.", "Friedrich Nietzsche"),
    ("Life is really simple, but we insist on making it complicated.", "Confucius"),
    ("The only limit to our realization of tomorrow is our doubts of today.", "Franklin D. Roosevelt"),
    ("Act as if what you do makes a difference. It does.", "William James"),
    ("A goal is not always meant to be reached; it often serves simply as something to aim at.", "Bruce Lee"),
    ("The future belongs to those who believe in the beauty of their dreams.", "Eleanor Roosevelt"),
    ("Never let the fear of striking out keep you from playing the game.", "Babe Ruth"),
    ("You can't go back and change the beginning, but you can start where you are and change the ending.", "C.S. Lewis"),
    ("We are what we repeatedly do. Excellence, then, is not an act, but a habit.", "Aristotle"),
    ("No act of kindness, no matter how small, is ever wasted.", "Aesop"),
    ("If you want to lift yourself up, lift up someone else.", "Booker T. Washington"),
    ("Everything has beauty, but not everyone sees it.", "Confucius"),
    ("Challenges are what make life interesting and overcoming them is what makes life meaningful.", "Joshua J. Marine"),
    ("The secret of getting ahead is getting started.", "Mark Twain"),
    ("If opportunity doesn't knock, build a door.", "Milton Berle"),
    ("To be yourself in a world that is constantly trying to make you something else is the greatest accomplishment.", "Ralph Waldo Emerson"),
]

def get_authors(quotes):
    authors = sorted({a for _, a in quotes})
    return ["All"] + authors

def pick_quote(quotes, author_filter="All"):
    if author_filter == "All":
        return random.choice(quotes)
    filtered = [q for q in quotes if q[1] == author_filter]
    return random.choice(filtered) if filtered else ("No quotes found for that author.", "")

# Sidebar controls
st.sidebar.header("Options")
author_choice = st.sidebar.selectbox("Filter by author", get_authors(QUOTES))
allow_long = st.sidebar.checkbox("Allow long quotes", value=True)

# Main interactive area
if "current" not in st.session_state:
    st.session_state.current = pick_quote(QUOTES, author_choice)

if st.button("🎯 New Quote"):
    st.session_state.current = pick_quote(QUOTES, author_choice)

quote_text, quote_author = st.session_state.current

# Optionally truncate very long quotes if user unchecks 'allow_long'
if not allow_long and len(quote_text) > 220:
    quote_text = quote_text[:217].rstrip() + "..."

st.markdown("###")
st.markdown(f"> *{quote_text}*")
if quote_author:
    st.markdown(f"— **{quote_author}**")

# Copy-to-clipboard button using a tiny JS snippet
full_text_for_copy = f'"{quote_text}" — {quote_author}' if quote_author else quote_text
copy_js = f"""
<script>
function copyToClipboard(text) {{
  const el = document.createElement('textarea');
  el.value = text;
  document.body.appendChild(el);
  el.select();
  document.execCommand('copy');
  document.body.removeChild(el);
  alert('Copied to clipboard!');
}}
</script>
<button onclick="copyToClipboard({urllib.parse.quote(full_text_for_copy)})">Copy quote</button>
"""
components.html(copy_js, height=50)

# Tweet link
tweet_url = "https://twitter.com/intent/tweet?text=" + urllib.parse.quote(full_text_for_copy)
st.markdown(f"[Share on Twitter]({tweet_url})")

# Show all quotes (collapsible)
with st.expander("Show all quotes (50)"):
    for q, a in QUOTES:
        st.write(f"• {q} — *{a}*")
