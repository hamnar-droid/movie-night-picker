"""
Movie Night Picker 🎬
----------------------
A beginner-friendly Streamlit app that solves a real daily problem:
"We can't decide what to watch tonight."

You give it your mood and how much time you have, and it picks a movie
for you from a catalog (which you can also add to).

Python concepts used (all labeled with comments):
  - Variables
  - if / elif / else
  - for loops and while loops
  - functions
  - tuples
  - lists
  - dictionaries
"""

import random
import streamlit as st

# ---------------------------------------------------------------
# 1) VARIABLES
# ---------------------------------------------------------------
APP_TITLE = " Movie Night Picker"
MAX_RANDOM_ATTEMPTS = 25   # safety cap for the while loop below

# ---------------------------------------------------------------
# 2) DICTIONARIES
# ---------------------------------------------------------------

# mood -> list of genres that fit that mood
MOOD_TO_GENRES = {
    "😌 Relaxed": ["Comedy", "Animation", "Romance"],
    "😨 Thrill-seeking": ["Horror", "Thriller", "Action"],
    "🧠 Thoughtful": ["Drama", "Documentary", "Sci-Fi"],
    "🎉 Fun with friends": ["Comedy", "Action", "Animation"],
}

# genre -> emoji, just for nicer display
GENRE_ICONS = {
    "Comedy": "😂",
    "Animation": "🧸",
    "Romance": "💕",
    "Horror": "👻",
    "Thriller": "🔪",
    "Action": "💥",
    "Drama": "🎭",
    "Documentary": "📽️",
    "Sci-Fi": "🚀",
}

# ---------------------------------------------------------------
# 3) DEFAULT CATALOG — a LIST of TUPLES: (title, genre, duration_min, rating)
# ---------------------------------------------------------------
DEFAULT_CATALOG = [
    ("The Grand Laugh", "Comedy", 95, 7.8),
    ("Silent Static", "Horror", 102, 6.9),
    ("Beyond the Stars", "Sci-Fi", 140, 8.4),
    ("City of Rain", "Drama", 118, 8.1),
    ("Toy Kingdom", "Animation", 88, 7.6),
    ("Adrenaline Run", "Action", 125, 7.3),
    ("Two Coffees", "Romance", 100, 7.0),
    ("The Last Interview", "Documentary", 75, 8.0),
    ("Midnight Chase", "Thriller", 110, 7.5),
    ("Quick Laughs", "Comedy", 80, 6.8),
]

# ---------------------------------------------------------------
# 4) FUNCTIONS
# ---------------------------------------------------------------

def duration_label(minutes):
    """
    IF / ELIF / ELSE: classify a movie's length in plain words.
    """
    if minutes <= 90:
        return "Short"
    elif minutes <= 120:
        return "Medium"
    else:
        return "Long"


def rating_label(rating):
    """
    IF / ELIF / ELSE: turn a numeric rating into a quick quality tag.
    """
    if rating >= 8.0:
        return "⭐ Highly rated"
    elif rating >= 7.0:
        return "👍 Good"
    else:
        return "🙂 Decent"


def build_genre_index(catalog):
    """
    FOR LOOP over a list of tuples -> builds a DICTIONARY
    mapping genre -> list of titles in that genre.
    """
    genre_index = {}                       # empty dictionary
    for title, genre, minutes, rating in catalog:   # unpack each TUPLE
        if genre in genre_index:            # IF / ELSE on dict keys
            genre_index[genre].append(title)
        else:
            genre_index[genre] = [title]
    return genre_index


def filter_by_mood_and_time(catalog, mood, max_minutes):
    """
    FOR LOOP + IF conditions: keep only movies matching the mood's genres
    AND that fit within the time the user has.
    Returns a new LIST of TUPLES.
    """
    allowed_genres = MOOD_TO_GENRES.get(mood, [])   # dictionary lookup
    matches = []                                     # empty list
    for movie in catalog:                            # for loop over list of tuples
        title, genre, minutes, rating = movie
        if genre in allowed_genres and minutes <= max_minutes:  # AND condition
            matches.append(movie)
    return matches


def pick_random_movie(catalog, mood, max_minutes):
    """
    WHILE LOOP: keep relaxing the time limit a little if nothing matches,
    up to MAX_RANDOM_ATTEMPTS tries, before giving up.
    Returns a tuple (movie_or_None, attempts_used, final_time_limit)
    """
    attempts = 0
    time_limit = max_minutes

    while attempts < MAX_RANDOM_ATTEMPTS:              # WHILE LOOP
        matches = filter_by_mood_and_time(catalog, mood, time_limit)

        if len(matches) > 0:                            # IF / ELSE
            chosen = random.choice(matches)
            return (chosen, attempts, time_limit)
        else:
            time_limit += 10   # relax the time constraint and try again
            attempts += 1

    return (None, attempts, time_limit)   # gave up after MAX_RANDOM_ATTEMPTS


def catalog_stats(catalog):
    """
    FOR LOOP building simple stats: total movies, average rating,
    and count per duration bucket (short/medium/long) using a dictionary.
    """
    total = len(catalog)
    if total == 0:
        return (0, 0.0, {})

    rating_sum = 0
    bucket_counts = {"Short": 0, "Medium": 0, "Long": 0}   # dictionary

    for title, genre, minutes, rating in catalog:   # for loop
        rating_sum += rating
        bucket = duration_label(minutes)
        bucket_counts[bucket] += 1

    average_rating = rating_sum / total
    return (total, average_rating, bucket_counts)   # returning a TUPLE


# ---------------------------------------------------------------
# 5) STREAMLIT APP
# ---------------------------------------------------------------

st.set_page_config(page_title="Movie Night Picker", page_icon="🎬")
st.title(APP_TITLE)
st.caption("Can't decide what to watch? Set your mood and time — let the app choose.")

# Catalog lives in session_state so added movies persist during the session
if "catalog" not in st.session_state:
    st.session_state.catalog = list(DEFAULT_CATALOG)   # copy of the list

# ---- Sidebar: add a movie to the catalog ----
st.sidebar.header("➕ Add a movie")
new_title = st.sidebar.text_input("Title")
new_genre = st.sidebar.selectbox("Genre", list(GENRE_ICONS.keys()))
new_minutes = st.sidebar.number_input("Duration (minutes)", min_value=1, value=100, step=5)
new_rating = st.sidebar.slider("Your rating", 0.0, 10.0, 7.5, 0.1)

if st.sidebar.button("Add to catalog"):
    if new_title.strip() == "":                 # IF / ELSE validation
        st.sidebar.warning("Please enter a title.")
    else:
        st.session_state.catalog.append((new_title.strip(), new_genre, int(new_minutes), float(new_rating)))
        st.sidebar.success(f"Added '{new_title}' to the catalog.")

st.sidebar.divider()
if st.sidebar.button("🔄 Reset catalog to defaults"):
    st.session_state.catalog = list(DEFAULT_CATALOG)
    st.sidebar.info("Catalog reset.")

catalog = st.session_state.catalog

# ---- Main: mood + time inputs ----
st.subheader("What's the vibe tonight?")
col1, col2 = st.columns(2)

with col1:
    mood = st.radio("Pick a mood", list(MOOD_TO_GENRES.keys()))
with col2:
    max_minutes = st.slider("Max time you have (minutes)", 60, 180, 120, 5)

if st.button("🎲 Pick a movie for me"):
    chosen, attempts, final_limit = pick_random_movie(catalog, mood, max_minutes)

    if chosen is None:                            # IF / ELSE
        st.error("Couldn't find a match even after relaxing the time limit. Try adding more movies!")
    else:
        title, genre, minutes, rating = chosen
        icon = GENRE_ICONS.get(genre, "🎬")

        st.success(f"Tonight's pick: **{icon} {title}**")
        st.write(f"**Genre:** {genre} &nbsp;|&nbsp; **Duration:** {minutes} min ({duration_label(minutes)}) &nbsp;|&nbsp; **Rating:** {rating} ({rating_label(rating)})")

        if attempts > 0:                          # IF / ELSE feedback on the while loop
            st.info(f"Had to relax your time limit to {final_limit} min after {attempts} attempt(s) to find a match.")
        else:
            st.caption("Found a perfect match on the first try!")

st.divider()

# ---- Browse full catalog grouped by genre ----
st.subheader("📚 Full Catalog by Genre")
genre_index = build_genre_index(catalog)

for genre, titles in genre_index.items():       # for loop over dictionary
    icon = GENRE_ICONS.get(genre, "🎬")
    with st.expander(f"{icon} {genre} ({len(titles)})"):
        for t in titles:                         # nested for loop over list
            st.write(f"- {t}")

st.divider()

# ---- Stats ----
st.subheader("📊 Catalog Stats")
total, avg_rating, bucket_counts = catalog_stats(catalog)   # unpack tuple
c1, c2, c3 = st.columns(3)
c1.metric("Total movies", total)
c2.metric("Average rating", f"{avg_rating:.2f}")
c3.metric("Genres", len(genre_index))

st.bar_chart(bucket_counts)   # Short / Medium / Long counts from the dictionary

st.caption("Built with Python + Streamlit • variables, if/else, for & while loops, functions, tuples, lists, dictionaries")
