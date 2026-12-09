# Wine & Dine 🍷

**Problem:** people want to organize a nice dinner but do not know which wine goes with which food.

**Solution:** Wine & Dine has three ways to help:

1. **I know what I'm cooking** – type your meal (the app suggests dishes while you type) and get the
   **3 best real wines** with a match bar from 1 to 100, where they come from, how they taste and
   why they match. You can also check a bottle you already have.
2. **I already have a wine** – type the name, year and producer of your wine, tell us what you
   cannot eat and what you feel like, and get a ranked list of up to 10 dishes. Click a dish to see
   why it matches, the recipe and the grocery list, and save it.
3. **Effortless evening** – answer four questions (occasion, guests, budget, food wishes) and get one
   dish with the best wine, the recipe and the number of bottles. Don't like it? *Generate again.*

Everything you save appears on **My profile**.

Group project for *Fundamentals and Methods of Computer Science*, HSG, autumn 2026.

---

## How to run the app

**On your laptop** (in the VS Code terminal, inside this folder):
1. Install the libraries (only once):
   ```
   pip3 install -r requirements.txt
   ```
2. Start the app:
   ```
   streamlit run streamlit_app.py
   ```
   The app opens in your browser at http://localhost:8501.
   The first start takes a few seconds, because the app builds its database
   (`wine_dine.db`) from the data files in this folder. The dish photos are not part of the database:
   they are loaded live from Unsplash (see *Dish photos* below; without a key the app works
   without our own photos).

**Online** (Streamlit Community Cloud): share.streamlit.io → Create app → choose this GitHub
repository, branch `main`, main file `streamlit_app.py` → Deploy.
For the photos, add the Unsplash key under the app's **Settings → Secrets** (see *Dish photos* below).

---

## Files

| File | What it is |
|------|------------|
| `streamlit_app.py` | The whole web application (Streamlit) – it also builds the database the first time it starts |
| `wine_dine.db` | The SQLite database the app reads from (built automatically, not uploaded to GitHub) |
| `.streamlit/config.toml` | Colours and fonts of the app (the "theme") |
| `config.toml` | A copy of `.streamlit/config.toml`; the app uses the one in `.streamlit` |
| `.streamlit/secrets.toml` | Our Unsplash Access Key – **only on our laptops, never on GitHub** (it is in `.gitignore`) |
| `winemag-data-130k-v2.csv.zip` | Wine reviews (source: Kaggle), zipped so it fits on GitHub |
| `wine_food_pairings.csv` | Wine and food pairing scores (source: Kaggle) |
| `dishes.csv` | Our 60 dishes with allergens, calories, protein, recipe and grocery list (our own table) |
| `pairings.csv` | The 3 best grape varieties per dish with a score (1–100) and why (our own table) |
| `wine_styles.csv` | Colour, body and taste of the 26 grape varieties (our own table) |
| `images/hero.jpg` | The big picture at the top of the home page |
| `ml/` | The machine learning model for the match score: scripts, features, results and charts (see *Machine learning: the match score* below) |
| `AI_USE_LOG.md` | Where and how we used AI |
| `requirements.txt` | Python libraries the app needs |

**Note:** the five data files are in the main folder, next to `streamlit_app.py`. The app also finds
them in a folder `data` (if this folder exists, the app uses it, so all five files must be in it).

---

## How to change the colours and fonts

Both are set in `.streamlit/config.toml`:
- **Colours:** `backgroundColor` (the cream background of the pages, `#FBF8F3`), `textColor`, `primaryColor` (gold).
- **Fonts:** `font` is the normal text, `headingFont` the titles. Each one is written as
  `"Name:link to Google Fonts, fallback"`. To use another font, choose it on
  [fonts.google.com](https://fonts.google.com), click *Get font* → *Get embed code*, copy the
  link that starts with `https://fonts.googleapis.com/css2?family=...` and replace the name and
  the link, e.g. `font = "Lato:https://fonts.googleapis.com/css2?family=Lato:wght@300;400;700&display=swap, sans-serif"`.
- **Dark red of the Home page:** `--wine: #2A0810` in the HOME PAGE part of `streamlit_app.py`
  (the "pouring wine" effect while scrolling is explained in the comments there).
- The big title on the Home page and a few labels use the heading font directly in the CSS of
  `streamlit_app.py` (search for `'Bodoni Moda'` and replace it there too).

---

## How the app meets the project requirements

| # | Requirement | How Wine & Dine does it |
|---|-------------|-------------------------|
| 1 | Clear problem | "Which wine goes with my dinner – and which dinner goes with my wine?" |
| 2 | Data from an API / database | **Database:** all data comes from the SQLite database `wine_dine.db` (≈70,000 real wines, 60 dishes, 180 pairings), read with SQL (`SELECT`, `JOIN`, `GROUP BY`, `LIKE`) and written with `INSERT` / `DELETE` (saved pairings). **APIs:** the app asks the **Unsplash API** for a dish photo at the moment the dish is shown, and **TheMealDB API** for dishes that are not in our list |
| 3 | Data visualization | The **taste radar** ("spider web") in every wine card: what the dish needs (dashed gold line) against what the wine has (green area) – body, acidity, tannin, sweetness and bubbles, made with plotly. The closer the shapes, the better the match. Also the **match bars** (1–100, from dark green to orange) and "Where does the best wine come from?" (% of top wines per country) |
| 4 | User interaction | Search bar with suggestions, wine search by name, year and producer, "In the mood for" buttons, pop-up window with recipe, four-question planner with "Generate again", saving and removing pairings, a profile with dietary restrictions (diet, allergies) that filters every page |
| 5 | Machine learning | **Our main ML project: the match score** (folder `ml/`). We trained our own **logistic regression** (scikit-learn) on ≈10,600 Kaggle wine and food pairings. It predicts how likely a wine type goes with a dish; the probability × 100 is the match score. We evaluated it with a **train/test split** (79.1 % accuracy against a baseline of 64.7 %, AUC 0.856) and against our **180 sommelier pairings** as ground truth: the model puts **20.0 %** of the sommelier wines into its top 3 for their dish, **almost twice as often as random guessing (11.5 %)**; it is weakest for desserts (see *Machine learning: the match score*). In the app it runs as a **beta version**: the switch *Beta: machine learning score* in the sidebar (off by default) makes the match scores come from the model, except for desserts, which keep the sommelier table; switched off, the app uses our sommelier table and simple rules. *On the side:* "Your next meal" on My profile suggests dishes and bottles with **TF-IDF** and **cosine similarity** (scikit-learn); this is a similarity search, no model is trained there |
| 6 | Documented code | Every file starts with a docstring, every function (all 119: 95 in `streamlit_app.py` and 24 in the `ml/` scripts) has a docstring with a short description, **Input** and **Output**, and every block has comments |

---

## Database structure

```
dishes (dish_id, dish, course, diet, cooking_time, calories, protein, allergens,
        occasion, wiki_page, ingredients, recipe)
        (older databases still have a column image_url - it is no longer used)
   │ 1
   │ n
pairings (dish_id, wine_type, score, why)
   │ n
   │            (wine_type = variety)
   │ 1          │
wine_styles (wine_type, color, body, taste)
                │ 1
                │ n
wines (title, variety, country, province, winery, points, price, description)

favorites (saved_id, dish_id, wine_type, wine_name, price, score, saved_on)  – filled by the users
profile (profile_id, diet, allergies, avoid, goals)                          – the user's dietary restrictions (avoid and goals are no longer used)
mealdb_dishes (dish_id, ... same columns as dishes ..., source, category,
               area, similar_dish, similar_dish_id, servings)                – TheMealDB dishes the user saved
                                                                             (image_url = their TheMealDB photo)
photo_cache (dish_id, search_text, image_url, photographer, photographer_url,
             photo_url, download_location, saved_on)                         – the Unsplash photo of every dish already shown
kaggle_pairings (wine_type, food_item, ...)                                  – cleaned Kaggle data, for the ML model
```

---

## About the data

- **Wine reviews** – [Kaggle: zynicide/wine-reviews](https://www.kaggle.com/datasets/zynicide/wine-reviews).
  About 130,000 reviews from *Wine Enthusiast* magazine with price (in US dollars, converted to Swiss francs at 1 USD = 0.80 CHF), rating
  (80–100 points), region, producer and a tasting note. We keep only wines with a price and of the
  26 grape varieties that our app recommends (≈70,000 wines).
- **Wine and food pairings** – [Kaggle: wafaaelhusseini/wine-and-food-pairing-dataset](https://www.kaggle.com/datasets/wafaaelhusseini/wine-and-food-pairing-dataset).
  When we analysed this dataset we found that it is **mostly artificial**: many rows are random
  ("Heuristic pairing assessment.") or deliberately wrong examples, and averaged scores are
  almost the same for every wine. That is why we **do not use it for the recommendations**.
  We keep the ≈10,600 rows that give a real reason in the table `kaggle_pairings`; the
  match score model in `ml/` is trained on these rows. The author describes the dataset as
  "synthetic", generated by a "rule-based AI knowledge engine".
- **Dish photos** – from the **[Unsplash API](https://unsplash.com/documentation)**, loaded live
  while the app runs; for TheMealDB dishes the photo of TheMealDB if Unsplash has none. Under every
  photo the app shows its credit ("Photo by … on Unsplash" or "Photo: TheMealDB"), see below.
- **Our own tables** (`dishes.csv`, `pairings.csv`, `wine_styles.csv`) – drafted with AI based on
  common wine pairing rules and checked by our team (see `AI_USE_LOG.md`, entries 4 and 6).
  Calories and protein are rough estimates per portion.
- **Other dishes** – from the free **[TheMealDB API](https://www.themealdb.com/api.php)** (test key "1"),
  only as a fallback, see below.

---

## TheMealDB fallback

On the page **"I know what I'm cooking"** users can type any dish, not only our 60:

1. If the text is one of our dishes (upper/lower case does not matter), everything works as before.
2. Otherwise the app asks TheMealDB (`search_mealdb()`). The first result is turned into a dish with
   the same fields as ours (`mealdb_to_dish()`): photo, ingredients, recipe steps, course and diet
   (from the category, or guessed from the ingredients) and guessed allergens.
3. **The wines are chosen like for our most similar dish** (`find_similar_own_dish()`: same course and
   diet, then the most similar name and ingredients with TF-IDF). The page shows
   "Recipe from TheMealDB · wines chosen like for our …". We do **not** use `kaggle_pairings` for this.
4. If MealDB does not know the dish either, the app shows our closest dish (as before).

A MealDB dish works like our own dishes:

- **Save this pairing:** the dish is first stored in the table `mealdb_dishes` (its own `dish_id` =
  100000 + the MealDB id, so it never clashes with our dishes), then the favorite is saved as usual.
  *My favorites* shows the MealDB dish with its own name, photo, recipe and grocery list. The
  recommendations still only suggest our 60 dishes; a saved MealDB dish counts like its similar own
  dish for the user's taste (`similar_dish_id`).
- **The wines:** for a whole cut of meat (e.g. Beef Wellington) the similar dish is our dish with the same
  meat and a doneness choice (e.g. Grilled steak). `wine_dish()` gives the scoring functions a copy of the
  dish with the id of our similar dish, so `predict_match_score()`, `get_top_wines_for_dish()`, `get_why_text()` and
  `find_bottles()` are unchanged.
- **Doneness of the meat:** `find_doneness_meat()` decides with the same rules as for our own dishes
  (only whole cuts of beef, lamb, veal or duck; no braised meat, pies, stir-fries or breaded meat;
  no chicken or pork; burgers and meatballs always well done). The same buttons and core temperature
  are shown above the recipe steps.
- **Servings:** the recipe shows "(serves N)" if the MealDB instructions say it (e.g. "serves 4"),
  otherwise "(servings not given)".
- **Warnings:** the app warns if the dish does not fit the diet or the allergies of the profile.
  The diet and the allergens are only guessed from the ingredient names.

Successful MealDB answers are cached for 24 hours; failed requests are not cached, and without internet
the app simply works without MealDB.

---

## Dish photos: Unsplash, loaded live

**Why live?** Before, the app asked Wikipedia for all photos once, when it built its database, so
the API was not really used while the app runs. Now the app asks the **Unsplash API** at the moment
a dish is shown (`get_dish_photo()`, used by every page through `show_dish_photo()`):

1. **`photo_cache`** – if this dish already has a photo in the table `photo_cache` (found with the same
   search text), the app uses it: no request. Our dishes use their `dish_id`, TheMealDB dishes their
   100000+ id.
2. **Unsplash** – otherwise `search_unsplash_photo()` searches `GET /search/photos` for
   "<dish name> food" (or a better text from the dictionary `PHOTO_QUERIES`, e.g. "roasted rack of lamb")
   and gets 10 landscape photos in one request. It takes the photo whose description (and tags) contain
   the most important words of the dish name and search text (`choose_best_photo()`; words like "food",
   "with", "and" do not count, "clams" counts like "clam"); if no photo has any of these words, the
   first one. A photo that was found is stored in `photo_cache`, so the dish
   never needs a request again. If a photo looks wrong, change its text in `PHOTO_QUERIES`: because the
   search text is stored too, the app then asks Unsplash again for this dish.
   If no search text finds a good photo, choose one photo yourself in the dictionary `PHOTO_IDS`
   (`{dish name: photo id}`): the app then asks Unsplash live for exactly this photo
   (`GET /photos/<id>`, same rules, the id is stored in `photo_cache` like a search text).
   **How to find the id:** open the photo on unsplash.com; the id is the last part of its address,
   after the last `-` (e.g. `https://unsplash.com/photos/a-plate-of-pasta-AbC123xYz` → `AbC123xYz`).
   **Photos chosen the old way:** the search text is stored with a version in front (`v2:…`). A photo
   stored without it was chosen with the old rule (always the first result). It is still shown, but
   fetched again - only 3 such dishes per session, so the 50 requests per hour are not used up at once.
   If this fails (e.g. rate limit), the old photo stays.
3. **No answer** (no key, rate limit, nothing found, no internet) – TheMealDB dishes show their
   TheMealDB photo ("Photo: TheMealDB"), our own dishes show no photo. Nothing is stored, so the app
   tries again later.

**The Unsplash rules we follow:**
- The photo is shown directly from the address Unsplash gives us (`images.unsplash.com`, "hotlinking").
- Under every photo: "Photo by *photographer* on Unsplash", both linked, with
  `?utm_source=wine_and_dine&utm_medium=referral` on the links.
- When a user saves a pairing, the app tells Unsplash that the photo was used (a request to the photo's
  `download_location`). This runs in the background and never slows down or stops saving.
- **Limit:** with a demo key Unsplash allows **50 requests per hour** (loading the photos themselves does
  not count). Thanks to `photo_cache` every dish needs at most one request; that is also why
  "I already have a wine" shows the best 10 dishes. Until all dishes are in `photo_cache`, some dishes
  may have no photo for a while if the 50 requests of an hour are used up. After such a rate limit
  (403) the app does not ask Unsplash again for 15 minutes in this session and uses the fallback.

**How to get a key:** create a free account at [unsplash.com/developers](https://unsplash.com/developers),
click *New Application*, accept the guidelines and copy the **Access Key** (not the Secret key).

**How to add the key** – the key is secret and our repository is public, so it is **never** written
into `streamlit_app.py` or any other file on GitHub:
- **On your laptop:** create the file `.streamlit/secrets.toml` (next to `config.toml`) with this one line:
  ```toml
  UNSPLASH_ACCESS_KEY = "your-access-key"
  ```
  This file is in `.gitignore`, so git never uploads it.
- **On Streamlit Community Cloud:** open the app → *Settings* → *Secrets*, paste the same line and save.

Without a key the app works as before, only without Unsplash photos.

---

## How the code works (in simple words)

Everything is in **one file, `streamlit_app.py`**. It runs from top to bottom **every time the
user clicks or changes something** (this is how Streamlit works). In order:

1. **Imports and page setup** – like in the week 4 demo.
   **Where are our files?** – `APP_FOLDER` is the folder of `streamlit_app.py`; all other paths
   are built from it, so the app finds its data no matter from where it is started.
   **Building the database (only the first time)** – if `wine_dine.db` does not exist yet,
   `build_database()` reads the five CSV files with `pd.read_csv`, cleans them (drops wines
   without price, keeps only our grape varieties, removes unreliable Kaggle rows) and saves
   each table into `wine_dine.db` with `to_sql` (the dish photos are loaded live, see *Dish photos*). It also creates an empty `favorites` table.
   Then the app connects to the database – like in the week 7 demo.
2. **Data for every page** – the small tables (dishes, pairings, wine styles) are read once.
   Lists and dictionaries hold the options (allergies, budgets, occasions) and famous wine names
   (e.g. `'barolo': 'Nebbiolo'`).
3. **Style** – a few lines of CSS for the golden labels and the match bar
   (colours and fonts are in `.streamlit/config.toml`).
4. **Functions** – each one does one small job:
   - `predict_match_score` – how well a wine fits a dish (1–100): our sommelier table and rules,
     or our ML model when the beta switch is on
   - `get_match_color` / `get_match_label` / `show_match_bar` – the coloured bar
   - `get_top_wines_for_dish` – the score of all 26 wine types, sorted
   - `find_best_bottle` – the best real wine of one type within the budget (SQL);
     sweet wines only for desserts
   - `search_wines` / `find_wine_type_in_text` – recognise the wine the user typed
   - `find_closest_dish` – the dish that fits a free text best (counts matching words)
   - `fits_allergies` / `fits_preferences` / `filter_dishes` – the filters of page 2 and 3
   - `save_favorite` – adds a row to the `favorites` table (`INSERT`) and tells Unsplash that the
     photo was used (`trigger_unsplash_download`)
   - `get_dish_photo` / `show_dish_photo` – the photo of a dish (`photo_cache`, Unsplash or TheMealDB)
     with its credit line
   - `get_wine_taste` / `get_dish_taste_needs` / `show_taste_radar` – the taste radar in the wine cards:
     what the wine has against what the dish needs
   - `show_recipe`, `show_wine_details`, `ask_for_wine`, `open_dish_window` – pieces of the pages
   - `get_top_wines_by_country` – the data for the chart
5. **Navigation and sidebar** – the pages are chosen with the navigation at the top (*Wine & Dine* = back
   to Home, and *My profile*) and with the three cards on the home page. The chosen page is stored in
   `st.session_state['page']`. The sidebar is closed at the start and has more information:
   "About us", "How the match works", "Our data", "Please enjoy responsibly", the beta switch
   (*Beta: machine learning score*) and "Your profile".
6. **Pages** – an `if / elif` block shows the page the user selected.
7. **Close the database.**

**Why `?` in the SQL queries?** Instead of putting user input directly into the SQL text
(like the f-strings in the week 7 demo), we write `?` and pass the values with `params=[...]`.
pandas then inserts them safely. This prevents *SQL injection*, which the week 7 demo mentions
as an important topic.

**Three Streamlit features that go a bit beyond the course** (all explained in the code comments):
- `st.session_state` – a dictionary that Streamlit keeps between two clicks. The *Effortless
  evening* page needs it to remember the planned dinner when the user clicks "Generate again".
- `@st.dialog` – turns a function into a pop-up window (the recipe window on page 2).
- `st.markdown(..., unsafe_allow_html=True)` – lets us write a bit of HTML/CSS for the match bar
  and the photos.

---

## Machine learning: the match score

The match score says how well a wine type goes with a dish (1–100). It is trained in the folder
`ml/`, **not** in the app: the app only reads files from `ml/` and trains nothing. It reads
`ml/ml_scores.csv` for the scores, and `wine_features.csv`, `dish_categories.csv`,
`category_scores.csv` and `feature_weights.csv` for the taste radar, the explanations and the beta charts.
All numbers below come from the scripts and can be reproduced; details, limitations and charts
are in [`ml/RESULTS.md`](ml/RESULTS.md).

- **Training data:** the Kaggle pairing dataset without the artificial rows: 10,603 instances.
  Label: a pairing is *good* if its score is 4 or 5 (35.3 %).
- **Features:** six taste features per wine (body, acidity, tannin, sweetness on a scale of 1–3,
  sparkling, red) from `ml/wine_features.csv`, checked against Wine Folly; the food category of the
  dish (8 categories) from `ml/dish_categories.csv`; and combinations such as *tannin × red meat*,
  because a logistic regression cannot learn such interactions on its own.
- **Model:** scikit-learn `LogisticRegression`; score = probability of a good pairing × 100.
  For a dish with two food categories the score is the average of both.
- **Test set (80/20 split):** 79.1 % accuracy (baseline "always not good": 64.7 %), AUC 0.856.
- **Benchmark:** our sommelier pairings (`pairings.csv`) are the ground truth, not training data.
  20.0 % of the 180 sommelier wines are in the model's top 3 for their dish, almost twice as
  often as random guessing (11.5 %). In 47 % of the dishes at least one sommelier wine is in the
  top 3 (random: 32 %). For desserts there is no hit, because the synthetic data rates Port with
  desserts as bad.

| Script | Step |
|--------|------|
| `ml/01_explore_data.py` | Understand and clean the Kaggle data |
| `ml/train_model.py` | Label, train/test split, three feature sets compared → `ml/pairing_model.joblib` |
| `ml/benchmark.py` | Comparison with the sommelier pairings → `ml/ml_scores.csv` (60 dishes × 26 wines), plus `ml/category_scores.csv` and `ml/feature_weights.csv` for the charts in the app |
| `ml/make_charts.py` | Confusion matrix, benchmark and feature weights → `ml/charts/` |

Run them from the repository folder, e.g. `python3 ml/train_model.py` (`make_charts.py` also needs
`matplotlib`, which the app itself does not need).

**In the app: two versions in one.** Our main version for users keeps the match rules
(our sommelier table plus similar colour and body). The switch **Beta: machine learning score** in
the sidebar (off by default) shows our development version, where every match score comes from
the model. `predict_match_score()` checks the switch, so all pages use the model at once:
- the app only **reads** the scores from `ml/ml_scores.csv`; it does not train the model
- the bar shows the model's real score as a **probability** (e.g. "45 % · Possibly a good match")
  with its own limits: *Very likely* from 70 %, *Likely* 55 %, *Possibly* 40 %, *Unlikely* 25 %,
  *Very unlikely* 10 % (our rules keep "Perfect match" from 90 etc.)
- **desserts** keep the sommelier table, because the training data is wrong for desserts
- wines with exactly the same taste features (e.g. Albariño, Chenin Blanc, Grüner Veltliner,
  Pinot Grigio, Sauvignon Blanc) are the same wine for the model and always get the same score
  (26 wine types, 16 different taste profiles). So the top 3 shows **one wine per taste group**:
  the wine of our sommelier table, otherwise the one with the best average Wine Enthusiast rating
  (not simply the first in the alphabet). This changes only what the app shows; the model and the
  benchmark stay the same
- a wine that only the model picked gets a short explanation from its taste features, and the
  wines that taste the same to the model are named
- a TheMealDB dish uses the scores of our most similar dish (`similar_dish_id`)
- under the three wines, the box **"How our model decides (beta)"** shows three charts (Altair):
  the **S-curve** of the logistic regression with the 26 wines of the dish on it, the **weights**
  of the taste features for the food categories of the dish, and a **heatmap** of what the model
  learned (every wine × every food category). The data comes from `ml/category_scores.csv` and
  `ml/feature_weights.csv`, written by `ml/benchmark.py`

---

## Use of AI

See [`AI_USE_LOG.md`](AI_USE_LOG.md). Every AI-generated part of the code is marked with a
comment that points to the matching entry of the log.
