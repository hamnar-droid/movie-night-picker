# 🎬 Movie Night Picker

A small daily-life Streamlit app that solves "we can't decide what to watch."
Pick your mood and how much time you have — the app filters and randomly
picks a movie for you from a catalog (which you can edit).

## Python concepts covered (all commented in `app.py`)

| Concept | Where it's used |
|---|---|
| Variables | `APP_TITLE`, `MAX_RANDOM_ATTEMPTS`, `mood`, `max_minutes` |
| Dictionaries | `MOOD_TO_GENRES`, `GENRE_ICONS`, `bucket_counts`, `genre_index` |
| Lists | `DEFAULT_CATALOG`, `st.session_state.catalog`, `matches` |
| Tuples | Every movie is `(title, genre, duration_min, rating)`; several functions return tuples |
| if / elif / else | `duration_label`, `rating_label`, validation, match-found checks |
| for loops | `build_genre_index`, `filter_by_mood_and_time`, `catalog_stats`, catalog display |
| while loop | `pick_random_movie` — relaxes the time limit and retries until it finds a match or hits a max-attempts cap |
| Functions | 5 functions, each with a single clear job |

## Files in this folder

- `app.py` — the whole Streamlit app
- `requirements.txt` — the one dependency Streamlit Cloud needs
- `README.md` — this file

---

## 1. Run it locally first (optional but recommended)

```bash
pip install -r requirements.txt
streamlit run app.py
```

Opens at `http://localhost:8501`.

---

## 2. Deploy for free on Streamlit Community Cloud

### Step 1 — Push the code to GitHub
1. Create a free GitHub account if needed: https://github.com/join
2. Create a new **public** repository, e.g. `movie-night-picker`.
3. Upload `app.py`, `requirements.txt`, and `README.md` (drag-and-drop on
   GitHub's website works, or use git):
   ```bash
   git init
   git add app.py requirements.txt README.md
   git commit -m "Initial commit: movie night picker"
   git branch -M main
   git remote add origin https://github.com/<your-username>/movie-night-picker.git
   git push -u origin main
   ```

### Step 2 — Connect Streamlit Community Cloud
1. Go to https://share.streamlit.io/ and sign in with GitHub.
2. Click **"Create app"** → **"Deploy a public app from GitHub"**.
3. Fill in:
   - **Repository:** `<your-username>/movie-night-picker`
   - **Branch:** `main`
   - **Main file path:** `app.py`
4. Click **Deploy**.

### Step 3 — Wait for the build
Takes about 1–3 minutes the first time as it installs Streamlit.

### Step 4 — You're live
You'll get a public link like:
```
https://<your-username>-movie-night-picker.streamlit.app
```

---

## 3. Making changes later

Push a new commit to `main` on GitHub and Streamlit Community Cloud
auto-redeploys within a minute or two — no manual steps needed.

---

## 4. Common issues

| Problem | Fix |
|---|---|
| "ModuleNotFoundError: streamlit" during deploy | Make sure `requirements.txt` sits in the same repo root as `app.py` |
| Blank/white screen | Open "Manage app" logs on Streamlit Cloud to see the actual error |
| Private repo won't deploy | Free tier supports private repos too — just grant Streamlit Cloud GitHub access during OAuth |
| Your new movies disappear on reload | That's expected — they're stored in `st.session_state`, which resets per browser session. Click "Reset catalog to defaults" any time, or extend the app to save to a file/database for persistence |

---

Ideas to extend it: add a "watched" checkbox and hide watched movies, add a
second dictionary for actors, or let users vote and average ratings across
sessions with a small database.
