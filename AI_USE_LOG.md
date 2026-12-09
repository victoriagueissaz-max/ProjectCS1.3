# AI use log – Wine & Dine

This log documents **where and how generative AI was used** in our project,
as required by the HSG rules on AI use and the group project requirements.
The source code also points to these entries with comments like
`# AI-generated (Claude) - see AI_USE_LOG.md entry 7`.

**AI tool used:** Claude (Anthropic), model "Claude Opus 5.5"

We also used Claude (claude.ai chat) to plan changes, check the results and write the prompts for Claude Code.

For the 'What we checked / changed' texts, an AI helped us turn our notes into sentences. Each of us checked and corrected the texts of our own entries.

**Team:** Victoria Gueissaz (web application: features, app structure, testing), Nabureh Christina Solongo Daramy (machine learning and data), Julia Imhof (design and app structure / user interface), Michelle Fivaz (documentation and video), Alvaro José Arana Reinales (documentation and video).

---

## Overview

| # | Date | What | Files | Type of use |
|---|------|------|-------|-------------|
| 1 | 16.11.2026 | Understanding the requirements and planning the app | – | AI as an aid (no code) |
| 2 | 16.11.2026 | Script that builds the database | `create_database.py` | AI-generated code |
| 3 | 16.11.2026 | The Streamlit web app | `app.py` | AI-generated code |
| 4 | 16.11.2026 | Dish list and food–wine pairing table | `data/dishes.csv`, `data/pairings.csv` | AI-generated data content |
| 5 | 16.11.2026 | Checking the quality of the Kaggle pairing dataset | – (result described in README) | AI as an aid (data analysis) |
| 6 | 17.11.2026 | More dishes, scores, wine styles, dish photos (Wikipedia API), design theme | `data/dishes.csv`, `data/pairings.csv`, `data/wine_styles.csv`, `create_database.py`, `.streamlit/config.toml` | AI-generated data content and code |
| 7 | 17.11.2026 | Redesign of the web app after our own design brief | `app.py` | AI-generated code |
| 8 | 17.11.2026 | Preparing the app to run online (Streamlit Community Cloud) | `app.py`, `create_database.py` | AI-generated code |
| 9 | 17.11.2026 | Bug fix: app and database script merged into one file | `streamlit_app.py` (replaces `app.py` and `create_database.py`) | AI-generated code |
| 10 | 20.11.2026 | Home page, navigation at the top and closed sidebar | `streamlit_app.py` | AI-generated code |
| 11 | 20.11.2026 | Small fixes: dish photo and wine caption | `streamlit_app.py` | AI-generated code |
| 12 | 20.11.2026 | "My nutrition requirements" in the profile | `streamlit_app.py` | AI-generated code |
| 13 | 20.11.2026 | Profile in three boxes, recommendations with machine learning, fewer texts | `streamlit_app.py`, `requirements.txt` | AI-generated code |
| 14 | 20.11.2026 | Profile boxes next to each other, opened with a click | `streamlit_app.py` | AI-generated code |
| 15 | 20.11.2026 | Bordeaux background, cards on the home page | `.streamlit/config.toml`, `streamlit_app.py` | AI-generated code |
| 16 | 20.11.2026 | Cream pages again, dark red home page with a "pouring wine" effect | `.streamlit/config.toml`, `streamlit_app.py` | AI-generated code |
| 17 | 20.11.2026 | A more realistic "pouring wine" effect | `streamlit_app.py` | AI-generated code |
| 18 | 20.11.2026 | Back to the simple pouring, with realistic sloshing | `streamlit_app.py` | AI-generated code |
| 19 | 20.11.2026 | Irregular waves | `streamlit_app.py` | AI-generated code |
| 20 | 20.11.2026 | Waves in one colour and stronger | `streamlit_app.py` | AI-generated code |
| 21 | 20.11.2026 | The wine only rises, more extreme waves | `streamlit_app.py` | AI-generated code |
| 22 | 20.11.2026 | Slower pouring, waves in sync, text colour follows the wine | `streamlit_app.py` | AI-generated code |
| 23 | 20.11.2026 | "Your next meal": five dishes, each with its three best wines | `streamlit_app.py` | AI-generated code |
| 24 | 20.11.2026 | "My dietary restrictions" and "In the mood for" | `streamlit_app.py` | AI-generated code |
| 25 | 20.11.2026 | More detailed recipes and the doneness of meat | `dishes.csv`, `streamlit_app.py` | AI-generated content and code |
| 26 | 20.11.2026 | "Your next meal": wine bottles, stable recommendations, "Generate again" | `streamlit_app.py` | AI-generated code |
| 27 | 20.11.2026 | Bug fix: "Generate again" did not change the dishes | `streamlit_app.py` | AI-generated code |
| 28 | 20.11.2026 | "Our classics" on "I know what I'm cooking" | `streamlit_app.py` | AI-generated code |
| 29 | 20.11.2026 | "Our classics" as scrollable lists | `streamlit_app.py` | AI-generated code |
| 30 | 20.11.2026 | My favorites: wine and match score only in the details | `streamlit_app.py` | AI-generated code |
| 31 | 20.11.2026 | Chart "Is a more expensive wine really better?" removed | `streamlit_app.py`, `README.md` | AI-generated code |
| 32 | 21.11.2026 | Sidebar sections as drop-downs | `streamlit_app.py` | AI-generated code |
| 33 | 29.11.2026 | TheMealDB as a fallback on "I know what I'm cooking" | `streamlit_app.py` | AI-generated code |
| 34 | 29.11.2026 | MealDB dishes as favorites, doneness of the meat and servings | `streamlit_app.py` | AI-generated code |
| 35 | 29.11.2026 | Dish photos from Unsplash, loaded live | `streamlit_app.py`, `.gitignore`, `README.md` | AI-generated code |
| 36 | 29.11.2026 | Better choice of the Unsplash photos | `streamlit_app.py`, `README.md` | AI-generated code |
| 37 | 27.11.2026 | ML step 1: exploring the Kaggle pairing dataset | `ml/01_explore_data.py` | AI-generated code |
| 38 | 04.12.2026 | ML step 2a: taste features per wine type | `ml/wine_features.csv` | AI-generated data, checked by us |
| 39 | 04.12.2026 | ML steps 2b to 8: dish categories, training, benchmark, charts | `ml/dish_categories.csv`, `ml/train_model.py`, `ml/benchmark.py`, `ml/make_charts.py`, `ml/RESULTS.md`, `ml/wine_features.csv` | AI-generated code and data |
| 40 | 04.12.2026 | Beta switch: the match score from our ML model in the app | `streamlit_app.py` | AI-generated code |
| 41 | 06.12.2026 | Beta charts: how our model decides | `ml/benchmark.py`, `streamlit_app.py` | AI-generated code |
| 42 | 06.12.2026 | Docstrings with input and output in the ML part | `ml/01_explore_data.py`, `ml/train_model.py`, `ml/benchmark.py`, `ml/make_charts.py`, `streamlit_app.py` | AI-generated documentation |
| 43 | 07.12.2026 | Docstrings with input and output in the whole app | `streamlit_app.py`, `ml/01_explore_data.py`, `ml/train_model.py`, `ml/benchmark.py`, `ml/make_charts.py` | AI-generated documentation |
| 44 | 09.12.2026 | Taste radar ("spider web") in the wine cards | `streamlit_app.py`, `requirements.txt` | AI-generated code |

---

## Entry 1 – Understanding the requirements and planning (AI as an aid)

- **What we gave the AI:** the project requirements (FCS-BWL-GroupProject.pdf), the grading
  sheet, our website proposal, the lecture slides (weeks 2–5 and 7) and the course notebooks.
- **What we asked:** what our website needs in order to meet all requirements, and to keep the
  code at the level of our course, so that we can understand and explain every part of it.
- **What the AI did:** it summarised the requirements, explained that the app has to be built
  in Python with Streamlit, and proposed a structure for the project: a database, a Streamlit
  app and a placeholder for the machine learning part.
- **Our decisions:** we chose the data sources ourselves and decided that Nabureh Christina
  Solongo Daramy is responsible for the machine learning part.

## Entry 2 – `create_database.py` (AI-generated code)

- **Prompt (summary):** "Build the website for our Wine & Dine idea with simple code that fits our
  course (slides and notebooks provided). Use our data sources (wine reviews from Kaggle, wine and
  food pairing dataset from Kaggle) and put them into a database."
- **What the AI generated:** the complete script. It reads the CSV files with pandas, removes
  wines without a price and unused grape varieties, removes the unreliable rows of the Kaggle
  pairing data, and writes everything into the SQLite database `wine_dine.db`
  (in the style of the week 7 demo `streamlit_db_demo.py`).
- **What we checked / changed:** On 9.12. we read the code ourselves and checked that it removes
  wines without a price and unused grape varieties, removes the artificial Kaggle rows and writes
  all tables into wine_dine.db. In the app, real wines with prices in CHF are shown.

## Entry 3 – `app.py` (AI-generated code)

- **Prompt (summary):** same as entry 2, plus: "use a placeholder for the machine learning part,
  because a teammate is responsible for it."
- **What the AI generated:** the complete Streamlit app with four pages
  (I know what I am cooking / I already have a wine / Plan my entire dinner / My favorites),
  the sidebar filters (budget, diet, cooking time), the "Surprise me" button,
  two charts, the shopping list, and the function `predict_match_score`
  as a placeholder for our ML model.
- **Corrections the AI made while testing (16.11.2026):**
  - Bug fix: dish numbers from pandas (`numpy.int64`) were not understood by SQLite,
    so no wines were found. Fixed with `int(dish_id)` in `get_pairings_for_dish`.
  - The first charts (price vs. rating as dots, average rating per country) were hard to read,
    because all ratings are between 80 and 100. Replaced by "% of wines rated 90+ points"
    per price range and per country.
- **What we checked / changed:** We asked to change all prices from US dollars to Swiss francs (1
  USD = 0.80 CHF), also in the budget filter (commit "change to chf", 17.11.). On 20.11. we checked
  in the app whether the prices really were in CHF, and on 9.12. we checked again that all prices
  and budget options are shown in CHF.

## Entry 4 – `data/dishes.csv` and `data/pairings.csv` (AI-generated content)

- **Why:** none of our datasets says which wine goes with which dish in a reliable way
  (see entry 5). We decided together with the AI to create our own small pairing table.
- **What the AI generated:** 32 dishes (course, diet, cooking time, ingredients, short recipe idea)
  and 64 pairings (two grape varieties per dish with a short explanation).
  The pairings follow common wine pairing rules (e.g. tannic red with red meat,
  acidic white with seafood, sweet wine with dessert).
- **What we checked / changed:** We asked the AI if the pairings are only an AI estimate and why the
  Kaggle pairings are not used (25.11.). On 9.12. we compared some pairings with wine guides
  (Laithwaites, Zachys and Robb Report): Grilled steak with Cabernet Sauvignon and Malbec, Oysters
  with Champagne and Chardonnay, Pizza Margherita with Sangiovese and Barbera. All matched the usual
  recommendations.

## Entry 5 – Quality check of the Kaggle pairing dataset (AI as an aid)

- **What the AI did:** analysed `wine_food_pairings.csv` and found that most rows are random or
  artificial ("Heuristic pairing assessment.", "Deliberately bad pairing example for contrast."),
  and that averaged scores are almost the same (≈3/5) for every wine – for example, Cabernet
  Sauvignon and sweet Ice Wine got the same score with steak.
- **Our decision:** use our own pairing table for the recommendations, and keep the cleaned
  Kaggle data in the database (table `kaggle_pairings`) for the machine learning part.

## Entry 6 – More data, dish photos and design theme (AI-generated content and code)

- **Prompt (summary):** our own design brief for the three pages (see entry 7). To build it, the
  app needed more information per dish (allergens, calories, protein, photo, full recipe and
  grocery list) and a match score from 1 to 100.
- **What the AI generated:**
  - `data/dishes.csv` extended from 32 to **60 dishes**, with allergens (gluten, lactose, eggs,
    nuts, fish, shellfish, soy), estimated calories and protein per portion, "everyday" or
    "festive", a recipe in 4 steps and a grocery list for 4 people. Some dishes were renamed or
    replaced so that Wikipedia has a matching photo (e.g. "Fish tacos" → "Fish and chips").
  - `data/pairings.csv` extended to **3 wines per dish (180 rows)** with a **score from 1 to 100**
    instead of "Perfect match" / "Good match".
  - `data/wine_styles.csv` (new): colour, body and taste of the 26 grape varieties.
  - `create_database.py`: new functions `get_image_urls` and `add_dish_images` that ask the
    **Wikipedia API** for one photo per dish. First version: one request per dish – this was too
    slow (6 minutes) and Wikipedia blocked some requests ("429 too many requests"), so it was
    changed to 30 dishes per request (now a few seconds).
  - `.streamlit/config.toml` (new): colours and fonts inspired by the website of the Antinori
    wine estate (our design reference).
- **What we checked / changed:** We looked at the dish photos and saw that Rack of lamb showed raw
  meat, so we asked for a photo of cooked lamb (entries 11 and 29). Our professor said the Wikipedia
  photos were not used live, so we later replaced them with the Unsplash API (entry 35).

## Entry 7 – Redesign of `app.py` (AI-generated code)

- **Prompt (summary):** our design brief:
  1. *I know what I'm cooking:* a search bar that suggests dishes while typing, photo and name of the
     dish on the left, the 3 best wines on the right with a bar from 1 to 100 (dark green = best
     match), region, year, producer, taste and why it matches; below: "Do you already have a
     wine in mind?" with name or photo and its own bar.
  2. *I already have a wine:* name, year and producer of the wine; allergies and
     preferences; a ranked, scrollable list of up to 50 dishes; clicking a dish opens a pop-up with
     why it matches, recipe, grocery list and a save button at the top right.
  3. *Plan my entire dinner* (renamed "Effortless evening"): occasion, guests, budget and food
     preferences, each with an option to write your own answer; then one proposal (dish + wine)
     with fold-out recipe and wine notes, a save button and "Generate again".
  4. Style: sleek, elegant, luxurious, romantic, not crowded (reference: antinori.it).
- **What the AI generated:** the new `app.py` with four pages (including "My profile" for the saved
  pairings) and new functions for the match bar, wine search, dish search, allergy and preference
  filters, the pop-up window and the evening planner. The ML placeholder `predict_match_score`
  now returns a score from 1 to 100 based on simple rules.
- **Our decision about photos of the wine:** our first brief also asked for a photo upload of the
  bottle. The AI tested a free text-recognition API (OCR.space) on real label photos: it read the
  grape and year well, but could not reliably find the exact bottle. We decided not to use label
  recognition and removed the photo upload - the user types the name, year and producer instead.
- **Corrections the AI made while testing (17.11.2026):**
  - The best-rated bottle was sometimes a sweet dessert wine (e.g. an *Eiswein* with salmon).
    Fixed: sweet wines (Eiswein, Late Harvest, Auslese, ...) are only chosen for desserts.
  - The save button in the pop-up window crashed, because Streamlit runs the pop-up separately
    from the page and the page's database connection cannot be used there. Fixed: `save_favorite`
    opens its own short connection.
  - Option buttons were cut off at the right edge – fixed with `wrap=True`.
- **What we checked / changed:** The AI tested reading wine labels from photos. We decided not to
  use it and asked the AI to remove the photo upload completely, so the user only types the name,
  year and producer. Later we also removed the line "We read this as ..." (entry 11).

## Entry 8 – Running the app online (AI-generated code)

- **Prompt (summary):** "We uploaded the code to GitHub through the website. How do we put the website online?"
- **What the AI generated / changed:**
  - The wine reviews file (50 MB) was zipped to 17 MB, because the GitHub website accepts only
    files up to 25 MB. `create_database.py` now reads the zip file directly with `pd.read_csv`.
  - At the start of `app.py`: if the database file does not exist (which is the case online,
    because the database is not uploaded to GitHub), the app runs `create_database.py` once
    (`import create_database`) before it connects to the database.
- **What we checked / changed:** We uploaded the code to GitHub ourselves and started the app on
  Streamlit Cloud. The app stopped with an error at line 49 (import create_database), also in VS
  Code. We reported this to the AI (entry 9).

## Entry 9 – Bug fix: one file `streamlit_app.py` (AI-generated code)

- **Problem we reported:** the app stopped with an error at line 49 (`import create_database`),
  both in VS Code and online on Streamlit.
- **What the AI found:** two weaknesses in its own code from entry 8:
  1. The file names (`'wine_dine.db'`, `'data/...'`) were relative to the folder the app was
     *started from*. Started from another folder (e.g. the outer project folder in VS Code), the
     app could not find the data files.
  2. The app needed a second file (`create_database.py`) next to it. On GitHub this file was
     missing, so Python could not import it (`ModuleNotFoundError`).
- **What the AI changed:** everything is now in one file, `streamlit_app.py` (the standard name
  Streamlit Cloud looks for). The functions of `create_database.py` were moved into it
  (`build_database()`), all paths are built from the folder of the file itself (`__file__`),
  the database is first written under a temporary name and only renamed when it is complete,
  and the app shows a clear message if a data file is missing. `app.py` and
  `create_database.py` were deleted.
- **How it was tested:** started without a database from a different folder, started a second
  time, started with a missing data file, and clicked through all four pages.
- **What we checked / changed:** We uploaded the new file to GitHub and sent a screenshot of our
  files. The data files were next to streamlit_app.py and not in a "data" folder, so the AI changed
  the app to accept both. Then we started the app on Streamlit Cloud again and checked that it
  works.

## Entry 10 – Home page, navigation at the top and closed sidebar (AI-generated code)

- **What we asked:** first a home page with a big picture, our logo and brand name, a short
  description and the three options as cards. We did not like the first version, so we asked
  for an elegant style like the website of a famous wine estate, and that the sidebar only opens
  when you click on it and shows other information.
- **What the AI changed in `streamlit_app.py`:**
  - a new **Home** page: a picture over the whole width with "Wine & Dine" on it, a short
    introduction, the three options (I, II, III) with a button each, and a dark band with our
    numbers (70,000 wines, 60 dishes, 26 grape varieties)
  - the pictures are read from the folder `images` (`images/hero.jpg` and `images/logo.png`) by
    the new function `get_own_image()`. As long as they are missing, a dark background is shown.
  - a **navigation bar at the top** of every page instead of the radio buttons in the sidebar.
    The page is stored in `st.session_state['page']`, and the buttons change it with
    `go_to_page()`.
  - the **sidebar is closed** at the start (`initial_sidebar_state='collapsed'`) and now shows
    information about the project, the match score and our data
  - CSS rules for the navigation, the picture and the home page (in the STYLE block)
- **How it was tested:** started the app without and with a test picture, took screenshots on a
  laptop and a phone size, opened the sidebar and clicked the buttons (they open the right page).
- **What we checked / changed:** We added our own picture for the home page (`images/hero.jpg`).
  We did not have a logo yet, so only the brand name "Wine & Dine" is shown on the picture.
  We looked at the new home page in the browser, opened the sidebar and clicked the three
  buttons to check that they open the right page.

## Entry 11 – Small fixes: dish photo and wine caption (AI-generated code)

- **Prompt (summary):** "Remove the line 'We read this as a ...'" and "For the rack of lamb a raw
  image is used - find another image of lamb rack in the Wikipedia API."
- **What the AI changed:** removed the caption in `ask_for_wine()`. For the photo: the main image of
  the Wikipedia article "Rack of lamb" shows raw meat, so the AI added the dictionary
  `CHOSEN_PHOTOS` and the function `get_file_url()`, which asks the Wikipedia API for another photo
  of the same article (a cooked rack of lamb) and uses it instead.
- **What we checked / changed:** We checked the app and the line "We read this as ..." was still
  there. The reason was that we were running an older copy of the app, so the AI made the change in
  the correct file. Later the online app still showed the raw lamb, so we compared four photos and
  chose another one (entry 29).

## Entry 12 – "My nutrition requirements" in the profile (AI-generated code)

- **Prompt (summary):** "In the profile section add a 'my nutrition requirements' section where the
  user can say if they are allergic to something or vegan etc., and the whole website filters for
  this profile: some fields are always preselected, and for a vegetarian the meat buttons are not shown."
- **What the AI generated / changed:**
  - A new table `profile` in the database (one row: diet, allergies, avoided foods, goals),
    created with `CREATE TABLE IF NOT EXISTS`, and the functions `load_profile()`, `save_profile()`,
    `fits_diet()`, `get_profile_dishes()`, `get_visible_options()` and `describe_profile()`.
  - A form on the "My profile" page (diet, allergies, other foods, goals) and a short summary of the
    profile in the sidebar.
  - **The diet is always applied:** dishes that do not fit it are never shown, and buttons that make
    no sense are hidden (e.g. "Meat dish" and the fish allergy for a vegetarian).
  - **Allergies, avoided foods and goals** are preselected on the pages that ask for them ("I already
    have a wine", "Effortless evening") and can be switched off for one search. On the pages that do
    not ask for them ("I know what I'm cooking" and the dish of "Effortless evening") they are always
    applied.
- **How it was tested:** with Streamlit's test tool (`AppTest`): all four pages without a profile,
  then with a vegetarian / nut allergy / no mushrooms / low calorie profile (27 of 60 dishes left,
  no meat or fish buttons, values preselected), saving the form, and planning an evening with a
  vegan profile.
- **What we checked / changed:** We checked the online app, but nothing had changed, because the
  changes were not on GitHub yet. We pushed them with GitHub Desktop and checked again: the changes
  worked. Later we removed the explanation texts (entry 13) and "My goals" (entry 24) from this
  section.

## Entry 13 – Profile in three boxes, recommendations with machine learning, fewer texts (AI-generated code)

- **Prompt (summary):** "For the profile I want 3 boxes: my dietary preferences, my recommendations
  (machine learning, based on the wines and recipes the user saves) and my favorites. Remove
  unnecessary comments, the 'e.g. ...' in the typing boxes and 'Press Enter to submit form' - in
  general on the whole website."
- **What the AI generated / changed:**
  - "My profile" now has three boxes: *My dietary preferences* (the form from entry 12),
    *My recommendations* and *My favorites* (the saved pairings).
  - **Machine learning (content-based recommendation, scikit-learn):** `build_wine_taste_model()`
    turns the tasting notes of all wines into numbers with TF-IDF (cached, it runs once);
    `recommend_wines()` and `recommend_dishes()` take the average of what the user saved as their
    "taste" and use cosine similarity to find the most similar wines and dishes that the user has
    not saved yet. Dishes must fit the dietary preferences; wines stay within 1.5 times the most
    expensive saved bottle. `choose_wine_for_dish()` pairs a recommended dish with the user's
    favourite grape if it matches well (score 75 or more).
  - `scikit-learn` was added to `requirements.txt`.
  - Removed the explanatory captions, all "e.g. ..." placeholders and (with CSS) the
    "Press Enter to apply / submit form" hint below the text fields.
- **How it was tested:** with Streamlit's test tool (`AppTest`): all five pages; the profile page
  without favorites and with two saved pairings (mushroom risotto + Pinot Noir, cream of mushroom
  soup + Chardonnay -> recommended: French onion soup, Zürcher Geschnetzeltes, Ossobuco and three
  similar Pinot Noirs); the "Open" button of a recommended dish.
- **What we checked / changed:** We checked the profile page and saw the three boxes. We asked to
  put them next to each other and to open them only with a click (entry 14). We also found that the
  match line under "My recommendations" did not make sense, so we asked for "Your next meal" (entry
  23).

## Entry 14 – Profile boxes next to each other, opened with a click (AI-generated code)

- **Prompt (summary):** "The three boxes should be next to one another, not below one another. On
  the box you only see the title; only when you click on it do the options appear."
- **What the AI changed:** the three boxes are now three buttons in a row (styled as cards with CSS).
  A click opens the content of the box in full width below the row, a second click closes it.
  The open box is remembered in `st.session_state['profile_box']` and gets a golden frame.
- **How it was tested:** with `AppTest`: at the start only the three titles are shown; every box
  opens its own content; saving the dietary preferences keeps the box open; the "Open" button of a
  recommendation still works; a second click closes the box.
- **What we checked / changed:** On 9.12. we checked that the three profile boxes are next to each
  other and open with a click. When we opened them on 20.11., we found that the match line in "My
  recommendations" did not make sense, so we changed that box (entry 23). Later we renamed the first
  box "My dietary restrictions" (entry 24).

## Entry 15 – Bordeaux background, cards on the home page (AI-generated code)

- **What we asked:** a bordeaux red background for the whole website, how to change the fonts,
  remove the links "Find a wine", "Find a dish" and "Plan an evening" from the top bar, and show
  the three options on the home page as white cards with square corners that lift up a little
  when the mouse is over them.
- **What the AI changed:**
  - `.streamlit/config.toml`: dark theme with a bordeaux background (`#5C1A24`), light text and
    a lighter gold; comments explain where the fonts are set
  - `streamlit_app.py`: the colours in the STYLE block now fit the dark background (light text,
    light match bar text, see-through message boxes); the top bar only has "Wine & Dine" (back to
    Home) and "My profile"; the three options are white cards (CSS `transform: translateY` on
    `:hover` lifts them up)
- **How it was tested:** screenshots of the home page (with the mouse over a card), page 1 with a
  dish and the profile page.
- **What we checked / changed:** We looked at the bordeaux version and found that the colour
  did not look like real red wine, and we did not want the dark background on all pages. So we
  asked for a much darker red, like a good red wine, only on the home page, and cream for the
  other pages again (Entry 16). We chose the fonts ourselves (Jost for the text and Bodoni Moda
  for the titles) and kept the white cards that lift up under the mouse and the shorter top bar.

## Entry 16 – Cream pages again, dark red home page with a "pouring wine" effect (AI-generated code)

- **What we asked:** only the home page should be dark red like a good red wine (very dark), the
  other pages cream again. We also asked if the page could stay cream after the picture and fill
  up with red while scrolling down, as if wine was poured.
- **What the AI changed:**
  - `.streamlit/config.toml` and the STYLE block: back to the cream colours of entry 10
  - `streamlit_app.py`, HOME PAGE: a CSS block with a fixed layer `wine-layer` (colour `#2A0810`)
    whose height grows from 0 to the whole window while the user scrolls (CSS scroll-driven
    animation: `scroll-timeline` and `animation-timeline`), with a moving wave on top. The texts
    change from dark to light at the same time. Browsers without scroll animations show the
    dark red page directly.
- **How it was tested:** screenshots at six scroll positions, a short screen video, and page 1
  (cream) after clicking a card.
- **What we checked / changed:** The idea of the wine being poured while scrolling was our own.
  We scrolled through the home page in the browser and liked that the page fills up with wine,
  and the new dark red finally looked like real red wine. But the pouring still looked too
  simple, so we asked for a more realistic effect with drops or bubbles (Entry 17).

## Entry 17 – A more realistic "pouring wine" effect (AI-generated code)

- **What we asked:** make the pouring more realistic, with bubbles or drops.
- **What the AI changed in `streamlit_app.py` (HOME PAGE):** a thin wine stream that falls from
  the top, trembles and gets shorter while the wine rises (it disappears when the page is full),
  drops falling next to it, rings and small splashes where it hits the wine, two waves moving at
  different speeds, a light line on the surface and bubbles rising in the wine. The bubbles,
  drops and splashes are made in Python with `for` loops from small lists (position, size,
  speed). People who switched off animations on their computer (`prefers-reduced-motion`) get
  the wine without movement.
- **How it was tested:** screenshots at four scroll positions and a short screen video.
- **What we checked / changed:** We looked at the version with the stream, drops, splashes and
  bubbles in the browser. It did not look good or realistic, and it did not fit our vision that
  the page should look like wine being poured into a glass. We liked the first, simple version
  (Entry 16) more, so we asked to go back to it, but with wine that moves like in a glass that
  is being poured (Entry 18).

## Entry 18 – Back to the simple pouring, with realistic sloshing (AI-generated code)

- **What we asked:** we liked the first, simple version (entry 16) more, but the wine should
  move more realistically, like a glass that is being poured.
- **What the AI changed in `streamlit_app.py` (HOME PAGE):** the stream, drops, splashes and
  bubbles of entry 17 were removed. The wine now sloshes: while scrolling, the surface tilts left
  and right, less and less (keyframes `slosh`, linked to the scrolling), and afterwards it sways a
  little all the time (`sway`), with the wave bobbing up and down. The wine is wider and longer
  than the window, so no corner shows when it tilts.
- **How it was tested:** screenshots at several scroll positions and a short screen video.
- **What we checked / changed:** We scrolled through the home page and liked that the wine now
  moves like in a glass. But the waves looked too symmetric, and the whole surface moved up and
  down in the same way, which did not look natural. So we asked for irregular waves (Entry 19).

## Entry 19 – Irregular waves (AI-generated code)

- **What we asked:** the waves looked too symmetric, and the whole surface moved up and down
  in the same way.
- **What the AI changed in `streamlit_app.py` (HOME PAGE):** the surface is now made of four
  wave layers with irregular shapes (SVG paths) and different lengths. Each layer moves sideways
  at its own speed and direction (`drift` with its own `--drift` distance) and grows and shrinks
  in its own rhythm (`breathe`), so the surface never looks the same. While pouring, a big flat
  wave pushes from side to side (`swell-slosh`) instead of tilting the whole surface; the tilt is
  now much weaker. The title changes colour faster, so it is not grey for long.
- **How it was tested:** a screen video and frames at five moments.
- **What we checked / changed:** We looked at the irregular waves in the browser and liked that
  the surface no longer looked the same all the time. But one wave layer was lighter and
  see-through, so it did not look like one wine, and the waves were too weak. So we asked for all
  wave layers in the same colour and for stronger waves (Entry 20).

## Entry 20 – Waves in one colour and stronger (AI-generated code)

- **What we asked:** all wave layers in the same colour, and stronger waves.
- **What the AI changed in `streamlit_app.py` (HOME PAGE):** the lighter, see-through wave layer
  now has the colour of the wine like the others; all wave layers are about 1.5 times higher and
  they grow and shrink more (`breathe` from 65 % to 135 % instead of 75 % to 120 %).
- **How it was tested:** a screen video and frames at four moments.
- **What we checked / changed:** We scrolled through the home page again and liked the waves in
  one colour. But we noticed that at the start the wine went up, then down and up again, which
  we did not like, and the waves were still not strong enough. So we asked that the wine only
  rises and for more extreme waves (Entry 21).

## Entry 21 – The wine only rises, more extreme waves (AI-generated code)

- **What we asked:** at the start the wine went up, then down and up again, which we did not
  like; and the waves should be more extreme.
- **What the AI changed in `streamlit_app.py` (HOME PAGE):** the sloshing linked to the scrolling
  (`slosh` and `swell-slosh`) was removed, so the wine level only rises. All wave layers are
  higher again (100 to 150px) and grow and shrink more (`breathe` from 50 % to 150 %). At the
  start the wine is pushed below the window, so the high waves do not show before the pouring.
- **How it was tested:** a screen video, frames at five moments and a screenshot on a tall window.
- **What we checked / changed:** We checked that the wine now only rises and liked the stronger
  waves, so we wanted to keep everything. But the wine rose a little too fast, and the waves
  moved too differently from each other, so it did not look natural. So we asked for slower
  pouring and waves that move more in sync (Entry 22).

## Entry 22 – Slower pouring, waves in sync, text colour follows the wine (AI-generated code)

- **What we asked:** keep everything, but the wine should rise a little slower and the waves
  should move more in sync, so it looks natural.
- **What the AI changed in `streamlit_app.py` (HOME PAGE):**
  - the wine now rises over a longer scroll distance (`animation-range: 40vh min(130vh, 100%)`);
    `min(..., 100%)` makes sure that the glass is also full on very tall screens
  - all wave layers move in the same direction at a similar speed and grow and shrink in the
    same 4-second rhythm (a little shifted with negative delays)
  - the texts are light exactly where the wine is: a colour gradient fixed to the window
    (`background-attachment: fixed`) shown only inside the letters (`background-clip: text`),
    split at `--level`, a registered CSS property (`@property`) that moves exactly like the wine
- **How it was tested:** measured on three window heights (800, 900, 1300 px) that the text is
  light on the wine and dark on cream, screenshots while the wine passes the title, a screen video.
- **What we checked / changed:** We were happy with this version, so we kept it as the final
  design of our home page. We committed it to GitHub ("Design Homepage", 20.11.), and Victoria
  merged it with her profile changes the same day. ⟨We scrolled through it again and checked that
  the title changes colour exactly where the wine is.⟩

## Entry 23 – "Your next meal": five dishes, each with its three best wines (AI-generated code)

- **Prompt (summary):** "Under My recommendations the match line does not make sense anymore - what
  is it related to? I want: your next meal, based on your preferences, with 5 options and big greek
  letters, each dish paired directly with the 3 best wines, and the 0-100 match line under each wine."
- **What the AI changed:**
  - The box shows five dishes (α to ε). Each dish has its photo, facts and recipe, and next to it
    its three best grapes (`get_top_wines_for_dish`) with a real bottle, the match bar and a Save button.
  - `recommend_dishes()` now also uses the goals of the profile and puts main courses first. Without
    saved pairings it picks dishes that fit the profile (in an order that stays the same for a day).
  - New: `find_bottles()` (several bottles; `find_best_bottle()` now uses it), `get_my_wine_taste()`
    and `find_bottle_for_my_taste()`: of the 50 best-rated bottles of a grape within the budget,
    the one whose tasting note is most similar to the saved wines is shown (cosine similarity).
  - Removed `recommend_wines()` and `choose_wine_for_dish()` (no longer needed).
- **How it was tested:** with `AppTest`: nothing saved (5 dishes, 3 wines each), two saved pairings,
  a vegan + low calorie profile (only vegan dishes), and saving a wine from a recommendation.
- **What we checked / changed:** We tested saving and removing a wine under "Your next meal". The
  whole meal changed each time, which we did not want, so we asked the AI to keep it stable. We also
  asked for wine bottles instead of Greek letters and a "Generate again" button (entry 26).

## Entry 24 – "My dietary restrictions" and "In the mood for" (AI-generated code)

- **Prompt (summary):** "In the profile remove 'My goals' completely and only keep Diet and Allergies,
  and call it My dietary restrictions. Under Find a dish remove '02 Anything you cannot eat' (it is in
  the profile now), keep only 'What do you feel like', call it 'In the mood for' and give more options
  (quick, low calorie, ...) but without vegetarian and vegan, since that is in the profile."
- **What the AI changed:**
  - Profile box 1 is now *My dietary restrictions* with only *Diet* and *Allergies and intolerances*.
    "Other foods I do not eat" and "My goals" were removed (`load_profile()` / `save_profile()` only
    use diet and allergies; the old database columns stay empty).
  - "Find a dish": the allergy section was removed - the diet and allergies of the profile are always
    applied. "02 · In the mood for" offers `MOOD_OPTIONS`: Meat, Fish, Quick, Low calorie, High protein,
    Starter, Main course, Dessert, Festive (Meat / Fish are hidden if the diet does not allow them).
    `fits_preferences()` now also filters by course and festive occasion.
  - "Effortless evening": the same mood buttons, without Vegetarian / Vegan and without the course
    buttons (the evening is always a main course).
- **How it was tested:** with `AppTest`: all pages; saving a vegetarian + gluten profile; "Find a dish"
  with a Merlot showed 15 dishes without meat, fish or gluten; "Quick + Dessert" showed only quick
  desserts; the mood buttons with and without a profile.
- **What we checked / changed:** We decided to simplify the profile: "My goals" was removed, only
  diet and allergies stay, and they are now applied on every page, so the user does not enter them
  twice. On 9.12. we tested it: with a vegetarian profile, Meat and Fish disappeared from "In the
  mood for" and only vegetarian dishes were shown; "Quick" showed only quick dishes.

## Entry 25 – More detailed recipes and the doneness of meat (AI-generated content and code)

- **Prompt (summary):** "Add more detailed cooking recipes, and for meat dishes (except chicken and
  pork) add the internal temperature the meat should reach, after a button that asks for the
  doneness: well done, medium, medium rare, rare."
- **What the AI generated / changed:**
  - `dishes.csv`: all 60 recipes rewritten with 5 to 8 detailed steps (times, temperatures, how to see
    that something is ready, tips). The ingredients and all other columns are unchanged.
  - Doneness: for Grilled steak, Rack of lamb, Duck à l'orange, Vitello tonnato and Cheeseburger the
    recipe starts with the buttons "Well done / Medium / Medium rare / Rare" (`DONENESS_DISHES`,
    `CORE_TEMPERATURES`). The app shows the core temperature and when to take the meat off the heat
    (3 °C earlier, because it keeps rising while it rests), and puts these temperatures into the
    recipe steps (placeholders `{core}` and `{pull}` in `dishes.csv`). For the burger (minced meat)
    the app warns that it is only safe at 70 °C.
  - No doneness for chicken and pork, braised meat (Beef bourguignon, Ossobuco, Coq au vin), raw meat
    (Beef carpaccio) and thin meat that is always cooked through (Wiener schnitzel, Zürcher
    Geschnetzeltes, Lasagna).
  - `show_recipe()` got a `key` parameter, because the same dish can appear twice on one page.
- **Sources for the temperatures:** a culinary doneness chart (rare 50 °C, medium rare 54 °C,
  medium 60 °C, well done 70 °C; https://steakschool.com/learn/steak-temperature-chart/) and the
  USDA safe minimum internal temperatures (ground meat 71 °C; steaks, roasts and chops 63 °C with
  3 minutes rest; https://www.foodsafety.gov/food-safety-charts/safe-minimum-internal-temperatures).
  In the app we use 55 °C for medium rare beef, and about 2 °C more for lamb and veal. Rare, medium
  rare and medium are below the USDA minimum for whole cuts; this is a matter of taste. Minced meat
  is always 70 °C, 1 °C below the USDA value. Duck (52–70 °C in the app) is below the USDA minimum
  for poultry (74 °C).
- **How it was tested:** with `AppTest` on a newly built database: the five dishes with all doneness
  options, dishes without the buttons, the same dish twice in the favorites, all pages.
- **What we checked / changed:** We asked for doneness buttons only for meat that can be eaten pink,
  not for chicken and pork, which must always be cooked through. On 9.12. we tested it: for Grilled
  steak the core temperature changed from about 50 °C (rare) to 70 °C (well done), the Cheeseburger
  showed only 70 °C, and Roast chicken had no doneness buttons.

## Entry 26 – "Your next meal": wine bottles, stable recommendations, "Generate again" (AI-generated code)

- **Prompt (summary):** "Instead of the greek letters use a wine bottle shape with numbers in it. If I
  save a wine under Your next meal and then unsave it, the whole meal and wine combination changes -
  change that. And add a Generate again button at the very bottom."
- **What the AI changed:**
  - `wine_bottle()` draws a small gold wine bottle (SVG) with the numbers 1 to 5 on its label.
  - The recommendations are calculated once by `plan_next_meals()` and kept in `st.session_state`.
    Saving or removing a wine no longer changes them. They are only calculated again when the user
    clicks "Generate again" (then the model also learns from the wines saved or removed in the
    meantime) or when the dietary restrictions change.
  - The heart button is now a toggle: "Save" adds the pairing to the favorites, "Saved" removes it
    again (`remove_favorite()`).
  - "Generate again" shows five new main courses that were not shown yet; when all main courses have
    been shown, it starts from the beginning.
- **How it was tested:** with `AppTest`: save and unsave a wine (the five dishes stay the same, the
  favorites go from 0 to 1 to 0), "Generate again" ten times (always five main courses, no repeats
  until all were shown), changing the profile to vegan; the bottle was rendered as an image and checked.
- **What we checked / changed:** We pressed "Generate again" and it did not show new dishes. We
  reported this bug to the AI (entry 27).

## Entry 27 – Bug fix: "Generate again" did not change the dishes (AI-generated code)

- **Problem we reported:** "When I press the Generate again button it does not generate again."
- **What the AI found:** in a real browser (Chrome, controlled by a test script) the button worked
  locally but not online. The online app has a saved profile with dietary restrictions that only allow
  two main courses. The code from entry 26 only showed new dishes when at least five main courses had
  not been shown yet - with this profile that was never the case, so the same dishes came back.
- **What the AI changed:** `recommend_dishes()` now sorts by: main courses first, then dishes not
  shown yet, then similarity. With enough main courses, it shows five new ones each time; with fewer
  main courses, these are always shown and the other places rotate through the starters and desserts.
  It starts from the beginning only when everything was shown. If no other dish fits the profile at
  all, the app says "These are all the dishes that fit your dietary restrictions."
- **How it was tested:** `AppTest` without a profile (always five new main courses), with Vegan + soy
  (the starters change) and with Vegan + soy + gluten (only five dishes fit: the message is shown);
  in Chrome locally with a restrictive profile, and the online app was checked before the fix.
- **What we checked / changed:** We noticed on the live website that "Generate again" did not show
  new dishes, and reported it. On 9.12. we tested the button again: each click showed different
  dishes.

## Entry 28 – "Our classics" on "I know what I'm cooking" (AI-generated code)

- **Prompt (summary):** "Under I know what I'm cooking add Our classics: meat dishes with 10 meat
  dishes (only the image and the name), fish/seafood with 10 dishes and vegetarian with 10 dishes."
- **What the AI changed:** below the search bar, as long as no dish is chosen, the page shows
  "Our classics" in three groups (`CLASSICS`): Meat dishes, Fish & seafood and Vegetarian (vegan
  dishes count as vegetarian), 10 dishes each, five per row with photo and name. A click on the name
  puts the dish into the search bar (`choose_meal()`), and the wine pairing appears. The profile
  still counts: groups that do not fit the diet are hidden, and if an allergy removes some classics,
  `get_classics()` fills the gaps with other dishes of the same group.
- **How it was tested:** `AppTest` (30 classics without a profile; a click shows the pairing;
  vegetarian + gluten shows only the Vegetarian group with 10 gluten-free dishes) and screenshots
  in Chrome.
- **What we checked / changed:** We looked at "Our classics" with photos and then asked to change
  it: only the names, one below the other, in lists you can scroll, with bigger headings (entry 29).

## Entry 29 – "Our classics" as scrollable lists (AI-generated code)

- **Prompt (summary):** "Or choose from our classics, then in a bigger font Meat dishes with 10 meat
  dishes, no images, just the names one below the other, and when you scroll they move; the same
  for fish and seafood and for vegetarian."
- **What the AI changed:** the title is now "Or choose from our classics". The three groups stand next
  to each other with a big heading; below each heading the 10 names are listed one below the other
  in a box with a fixed height (`st.container(height=290)`), which the user scrolls through. The names
  are separated by thin lines (CSS) and still choose the dish with a click.
- **Change afterwards:** we tried "Or choose from our classics" in the small font of the label
  "Describe your meal", but went back to the heading in the font of the page title (a bit smaller).
- **Other photo for Rack of lamb:** we compared four cooked rack-of-lamb photos from Wikimedia Commons
  and chose "Roasted rack of lamb with potato gratin and ratatouille main course.jpg" (`CHOSEN_PHOTOS`).
- **How it was tested:** in Chrome: screenshot, scrolling inside the meat box (290 px visible of
  599 px), click on "Ossobuco" shows its pairing.
- **What we checked / changed:** We saw that the meat dishes were missing online. The AI explained
  that the saved profile there was "Pescatarian", so they were hidden. We tried the title in a
  smaller font, did not like it and went back to the original heading. For Rack of lamb the online
  app still showed raw meat, so we compared four photos and chose photo B.

## Entry 30 – My favorites: wine and match score only in the details (AI-generated code)

- **Prompt (summary):** "Under My favorites there is only one sentence about the wine and one about why
  it matches, and the 0-100 mark does not make sense there. Call the toggle 'Recipe, grocery list, wine
  and match score', show the match score only when it is opened, and describe the wine better."
- **What the AI changed:** a favorite now shows only the photo, the dish with the grape, the wine name,
  the date and the Remove button. The toggle "Recipe, grocery list, wine and match score" shows on the
  left *The wine*: name, region, country, vintage, producer, points and price (`find_wine_by_title()`),
  the style (`describe_wine_style()`, e.g. "Red wine · medium-bodied"), the taste of the grape and the
  sommelier's tasting note; on the right the *Match score* with its bar and why it matches; below the
  recipe and the grocery list. For a wine the user typed in (not in our database) the app shows the
  style and the taste of the grape.
- **How it was tested:** in Chrome with two favorites (a bottle from the database and a wine typed in):
  no match bar before opening, all details after opening.
- **What we checked / changed:** We looked at My favorites and found that there was too little
  information about the wine and that the match bar did not make sense in the list, so we asked for
  these changes. On 9.12. we saved a pairing and checked that the list shows no match bar and that
  the toggle shows the wine details and the match score.

## Entry 31 – Chart "Is a more expensive wine really better?" removed (AI-generated code)

- **Prompt (summary):** "The numbers behind it: is a more expensive Cabernet Sauvignon really better?
  - remove this part."
- **What the AI changed:** removed the expander with the chart from the page "I know what I'm cooking"
  and the function `get_share_of_top_wines()`, which was only used there. The chart "Where does the
  best wine come from?" on the page "I already have a wine" stays (data visualization requirement).
  README updated.
- **What we checked / changed:** We decided to remove this chart from "I know what I'm cooking". On
  9.12. we checked that it is gone. We also checked that the app still has enough data visualization
  for the course: the chart "Where does the best wine come from?", the match bars on every page and
  the three charts of the ML beta version.

## Entry 32 – Sidebar sections as drop-downs (AI-generated code)

- **Prompt (summary):** "In the sidebar only the titles should be visible; the text should appear as a
  drop-down only when we click on the title."
- **What the AI changed:** each sidebar section (About us, How the match works, Our data, Please enjoy
  responsibly, Your profile) is now an `st.sidebar.expander` instead of a title plus text. CSS makes the
  expander titles look like the old golden titles (small, uppercase, wide letter spacing) with a thin
  line between them.
- **What we checked / changed:** We tested the change together with Victoria in the app, and it
  worked: only the titles are visible, and the text opens when we click on a title.

## Entry 33 – TheMealDB as a fallback on "I know what I'm cooking" (AI-generated code)

- **Prompt (summary):** "Users can only find our 60 dishes. Add TheMealDB API (test key '1', as our
  professor recommended) as a fallback, so users can type any dish. Our own dishes and our wine scoring
  must keep working exactly as before. Do not use `kaggle_pairings` and do not change
  `predict_match_score` (the ML teammate replaces it on the branch `ml-model`). Choose the wines like for
  the most similar own dish. Also warn about the diet and the allergies of the profile, do not cache
  failed requests, and find our own dishes no matter the upper/lower case."
- **What the AI changed:**
  - New: `fetch_mealdb()` (cached for 24 hours with `st.cache_data`; raises an error if the request
    fails, so failures are not cached) and `search_mealdb()` (catches every error and returns `None`,
    so the app never crashes without internet).
  - New: `mealdb_to_dish()` turns a MealDB meal into a row with the same fields as our dishes table
    (ingredients "measure ingredient", recipe steps from the lines of the instructions, course from the
    MealDB category). `find_allergens()` guesses the allergens with a simple word list
    (`ALLERGEN_WORDS`).
  - New: `find_diet()`: Vegetarian/Vegan → vegetarian, Seafood → fish, Beef/Chicken/Lamb/Pork/Goat → meat;
    for all other categories (Dessert, Pasta, Side, Starter, Breakfast, Miscellaneous) the ingredients
    decide: a meat word (`MEAT_WORDS`) → meat, else a fish word (`FISH_WORDS`) → fish, else vegetarian.
  - New: `contains_word_start()`: the words are only found at the start of a word ('egg' is not found in
    'Parmigiano-Reggiano'), used for the allergens and the diet.
  - New: `find_similar_own_dish()`: among our dishes with the same course and diet, the one with the
    most similar name and ingredients (TF-IDF + cosine similarity, like `recommend_dishes()`).
    The MealDB dish gets its `dish_id`, so `predict_match_score()`, `get_top_wines_for_dish()` and
    `find_bottles()` work without any change.
  - New: `find_own_dish_name()`: "caprese salad " still finds our "Caprese salad".
  - `dish_facts()`: for a MealDB dish only course and diet (no cooking time, calories, protein).
  - Page "I know what I'm cooking": own dish → as before; otherwise MealDB first, with the caption
    "Recipe from TheMealDB · wines chosen like for our …"; if MealDB finds nothing → the closest own
    dish as before. For MealDB dishes: no "Save this pairing" (it would save our similar dish), a diet
    warning (`fits_diet`), an allergy warning ("Allergens are guessed from the ingredient names") and
    own keys for the buttons and fields.
- **How it was tested:** with `AppTest` and the real API: "Caprese salad" and "  caprese SALAD " (our
  dish, as before), "Lasagne", "Arrabiata", "Sticky Toffee Pudding", "Teriyaki Chicken Casserole" (MealDB),
  "xyzqq tomato" (closest own dish) and "xyzqqq" (warning). With a vegetarian profile without gluten and
  eggs: diet warning for "Lasagne", no diet warning for "Sticky Toffee Pudding" (now vegetarian), allergy
  warnings. `find_diet()` checked with example ingredients (e.g. "minced garlic" → vegetarian,
  "beef mince" → meat, "anchovies" → fish). Without internet (simulated): `None`, no crash, and the next
  request asks MealDB again.
- **Known limits:** MealDB has no diet field, so for categories like Dessert, Pasta or Side the diet is
  only guessed from the ingredient names, and the allergens are only a guess too. A meat or fish ingredient
  that is not in our word lists is missed (e.g. "wild boar", "game" or "eel" counts as vegetarian; for this
  reason we added shellfish, lobster, oyster, scallop and octopus to `FISH_WORDS` and venison, rabbit,
  mutton, goat, quail, pheasant, liver and kidney to `MEAT_WORDS`), and a word that only starts like one of
  our words is wrongly found (e.g. "hamburger buns" → meat). Before the meat check we remove the words in
  `NOT_MEAT_WORDS` ("minced", "kidney beans", "goat cheese", "goat milk" and their spellings), so
  "minced garlic", "kidney beans" and "goat's cheese" do not count as meat. "Nothing found" answers of
  MealDB are cached for 24 hours like successful results; only failed requests are not cached.
- **What we checked / changed:** We tested the page with our own dishes (Caprese salad works as before), with MealDB dishes (Lasagne, Beef Wellington, Sticky Toffee Pudding) and with a nonsense input (the old warning appears, no crash). We asked the AI to guess the diet from the ingredients instead of only the category, so desserts and pasta are no longer counted as meat, and to add more meat and fish words (e.g. shellfish, lobster, venison, rabbit) so vegetarians get correct warnings. We also asked it not to use the Kaggle pairing data, because our team decided earlier not to use it for recommendations.

## Entry 34 – MealDB dishes as favorites, doneness of the meat and servings (AI-generated code)

- **Prompt (summary):** "MealDB dishes should be saved like our own dishes, in a new table
  `mealdb_dishes`, without changing the dishes table, `predict_match_score` or the wines. My favorites
  must show the MealDB dish, recommendations still only our 60 dishes. MealDB steaks should get the
  same doneness choice as our own dishes (burgers only well done, like our Cheeseburger), and the recipe
  should show the servings if MealDB gives them. A MealDB dish should feel the same to the user as our
  own dishes."
- **What the AI changed:**
  - New table `mealdb_dishes` (created with `CREATE TABLE IF NOT EXISTS` at startup, like the profile
    table): the columns of the dishes table plus source, category, area, similar_dish, similar_dish_id
    and servings.
  - `mealdb_to_dish()`: a MealDB dish now has its own `dish_id` = 100000 + idMeal (idMeal is kept), and
    the new fields occasion, wiki_page, similar_dish_id and servings. `find_similar_own_dish()` now
    stores our similar dish in `similar_dish_id` instead of overwriting `dish_id`.
  - New `wine_dish()`: a copy of a MealDB dish with the id of our similar dish. It is passed to
    `get_top_wines_for_dish()`, `find_best_bottle()`, `show_wine_details()`/`get_why_text()` and
    `predict_match_score()`, so the wines are exactly the same as before (these functions are unchanged).
  - "Save this pairing" is shown for MealDB dishes again: new `save_mealdb_dish()` (INSERT OR REPLACE
    into `mealdb_dishes`), then `save_favorite()` as for our own dishes.
  - My profile: the query of the favorites is a `UNION ALL` of the JOIN with `dishes` and a JOIN with
    `mealdb_dishes` (same columns, own dishes get `source = 'own'` and `similar_dish_id = dish_id`).
    `recommend_dishes()` uses `similar_dish_id` for the taste; only really saved own dishes are not
    suggested again. The "why" text in My favorites uses `wine_dish()`.
  - New `find_doneness_meat()` and a new branch in `show_recipe()` for MealDB dishes: the same buttons
    and core temperature line as for our own dishes, above the steps. Our own dishes use
    `DONENESS_DISHES` as before.
  - `find_similar_own_dish()`: if `find_doneness_meat()` finds a whole cut (not minced), our dish with
    the doneness choice and the same kind of meat is taken as the similar dish instead of the TF-IDF
    result (beef → Grilled steak, lamb → Rack of lamb, duck → Duck à l'orange, veal → Vitello tonnato).
    So a MealDB steak gets the wines of our steak.
  - New `find_servings()` (with `re`, a new import): "serves 4", "serves 4-6", "for 4 people",
    "4 servings". `show_recipe()` shows "(serves N)" or "(servings not given)" for MealDB dishes; our own
    dishes keep "(serves 4)".
  - Choices made so that MealDB dishes behave like our own (going beyond the prompt):
    minced meat is only recognised from the dish name (minced beef in a Bolognese sauce gets no choice,
    like our Lasagna); pies, soups, stir-fries, stroganoff, noodles, empanadas, pho, shredded meat,
    breaded meat and meat that simmers for hours get no choice; 'fillet' and 'cutlet' only count
    together with the kind of meat (so "anchovy fillets" is no beef fillet); "chicken stock" does not
    make a steak a chicken dish.
- **How it was tested:** with `AppTest` and the real API, on a copy of `wine_dine.db` (the real database
  was not used):
  - before/after comparison: the three wines and "why" texts for Lasagne, Grilled steak and
    Cheeseburger are the same as before; Grilled steak and Cheeseburger show the same doneness choice and
    core temperature as before.
  - saved Lasagne (MealDB), Caprese salad (own) and Steak Diane (MealDB): My favorites shows all three
    with their own name, photo, recipe and grocery list, the "why" text, and the doneness choice for
    Steak Diane; recommendations work (only own dishes); Remove works for all three.
  - doneness: Beef Wellington, Steak Diane, lamb chops and leg of lamb → choice; Beef Bourguignon,
    Spaghetti Bolognese and all chicken and pork dishes → no choice; Aussie Burgers → only the core
    temperature of 70 °C, well done selected (like our Cheeseburger). `find_doneness_meat()` was also run
    on all MealDB dishes of the categories Beef, Lamb, Goat, Pork and Miscellaneous.
  - servings: "Beef Banh Mi Bowls" → "(serves 4)", Lasagne → "(servings not given)".
  - similar dish for whole cuts: Beef Wellington and Steak Diane → Grilled steak, Chilli ginger lamb
    chops and Leg of Lamb Armenian-Style → Rack of lamb; Lasagne (Lasagna), Aussie Burgers (Grilled steak,
    from TF-IDF) and Chicken Handi (Chicken tikka masala) unchanged.
- **Known limits:**
  - The doneness rules are word rules: a few dishes with thin or long-cooked meat still get a choice
    (e.g. "Picadillo de Vainicas", "Matambre a la Pizza"), and minced meat of lamb counts as beef
    (the core temperature for well done is the same, 70 °C).
  - Very few MealDB recipes say for how many people they are, so most show "(servings not given)".
  - The wines of a MealDB dish are those of our similar dish, so the "why" text can describe our dish
    (e.g. Beef Wellington gets the "why" texts of our Grilled steak, such as "a juicy, charred steak").
  - Removing a favorite does not remove the dish from `mealdb_dishes` (it is only overwritten when
    it is saved again); this does not change what the user sees.
- **What we checked / changed:** We saved a MealDB dish (Beef Wellington) and one of our own dishes (Caprese salad), checked that both appear in My favorites with their own photo and recipe, and removed them again. We checked that Beef Wellington shows the doneness choice and the core temperature, and that Lasagne shows "servings not given". We asked the AI to match steak and lamb dishes to our Grilled steak and Rack of lamb, so the wine explanation fits the dish.

---

## Entry 35 – Dish photos from Unsplash, loaded live (AI-generated code)

- **Prompt (summary):** "Our professor said our use of the Wikipedia API is not good: all photos are
  fetched once when the database is built, so the API is not used dynamically. Replace it with the
  Unsplash API, asked at the moment a dish is shown, for our 60 dishes and for TheMealDB dishes. Same
  layout and photo sizes, plus the photo credit Unsplash requires. Follow the Unsplash rules
  (hotlinking, credit with utm links, download_location when a pairing is saved, 50 requests per hour)
  and keep the Access Key secret (public repository, key only in `st.secrets`). Show the best 10
  dishes instead of 50 on 'I already have a wine'."
- **What the AI changed:**
  - Removed the Wikipedia photo code (`get_image_urls()`, `get_file_url()`, `add_dish_images()`,
    `CHOSEN_PHOTOS`, `WIKIPEDIA_API`, the call in `build_database()` and `import time`). `dishes.csv`
    is unchanged (the column `wiki_page` stays). New databases have no `image_url` column in `dishes`;
    old databases keep it, but it is no longer read. The database build now needs no internet.
  - New `get_unsplash_key()`: reads `UNSPLASH_ACCESS_KEY` with `st.secrets.get()` inside try/except, so
    the app also runs without a secrets file. `.streamlit/secrets.toml` was added to `.gitignore`.
  - New `fetch_unsplash()` / `search_unsplash_photo()`: `GET /search/photos` (per_page 5, landscape,
    content_filter high, headers `Authorization: Client-ID …` and `Accept-Version: v1`, timeout 10),
    same pattern as `fetch_mealdb()`: a found photo is cached for 24 hours with `st.cache_data`; a failure
    (403 rate limit, no photo, no internet) raises, so it is not cached.
  - Pause after a rate limit (added after our review): after a 403, `search_unsplash_photo()` stores
    the time until which it waits in `st.session_state['unsplash_pause_until']` and does not ask
    Unsplash again for 15 minutes in this session (`UNSPLASH_PAUSE_SECONDS`; `import time` is used again);
    the dishes meanwhile use their fallback. "No photo found" and other errors do not pause.
  - New table `photo_cache` (`CREATE TABLE IF NOT EXISTS`, like the profile table) with the photo, its
    credit, the search text and the date. New `get_dish_photo()`: `photo_cache` → Unsplash (a found photo
    is stored) → for TheMealDB dishes their TheMealDB photo ("Photo: TheMealDB"), for our own dishes no
    photo. A photo stored with another search text counts as not stored, so changing `PHOTO_QUERIES`
    gets a new photo.
  - New dictionary `PHOTO_QUERIES` with better search texts for 7 dishes (e.g. "Rack of lamb" →
    "roasted rack of lamb"). After our check of the real photos we changed two of them: "Ossobuco"
    (showed burning charcoal) → "braised veal shank tomato sauce", "Zürcher Geschnetzeltes" (showed a
    pork chop) → "creamy mushroom sauce sliced meat rösti".
  - New dictionary `PHOTO_IDS` {dish name: Unsplash photo id} (for now one photo, for Zürcher Geschnetzeltes) to choose one photo
    ourselves. For these dishes `get_dish_photo()` asks `GET /photos/<id>` live instead of searching
    (new `fetch_unsplash_photo_by_id()` / `get_unsplash_photo_by_id()`, same key, headers, 24-hour
    cache, `photo_cache`, 403 pause and fallback). The id is stored as the search text in `photo_cache`,
    so a changed id asks again. The search and the photo request share `ask_unsplash()` (key check,
    pause, try/except) and `unsplash_photo_to_dict()`.
  - `show_dish_photo()` uses `get_dish_photo()` and shows a small credit line under every photo
    ("Photo by *name* on Unsplash", both linked with `utm_source=wine_and_dine&utm_medium=referral`).
    Same photo heights as before. New CSS class `photo-credit` and `import html` (the name of the
    photographer is written safely into the page).
  - `save_favorite()` calls the new `trigger_unsplash_download()`: for a dish with a stored Unsplash
    photo it reads the key in the main thread and sends the request to `download_location` in a
    background thread (`import threading`), inside try/except, so saving never waits or fails.
  - My profile: the favorites query no longer reads `dishes.image_url` (our dishes get `''`, TheMealDB
    dishes keep their TheMealDB photo from `mealdb_dishes.image_url`).
  - "I already have a wine": the best 10 dishes instead of 50 (the 720 px box stays).
  - Texts: home page band "60" → "60+" dishes with recipes and the "Our data" text "60 own dishes with
    recipes plus any recipe from TheMealDB, 26 grape varieties. Recipes from TheMealDB and dish photos
    from Unsplash are loaded live." instead of "60 dishes with recipes ... Dish photos: Wikipedia" (users
    can find more than our 60 dishes since TheMealDB; the README already says this where it describes
    what users can find), "a few seconds" instead of
    "about 30 seconds" for the first start, README (new section *Dish photos*).
- **How it was tested:** with `AppTest` on copies of `wine_dine.db` (the real database was not used);
  Unsplash was simulated with `unittest.mock` (no real key), TheMealDB was the real API:
  - without a key: the app starts, our dishes show no photo, Beef Wellington shows its TheMealDB photo
    with "Photo: TheMealDB" (also in My favorites), no request to Unsplash, nothing crashes.
  - simulated answer: photo (with its ixid) and credit with utm links appear, the answer is stored in
    `photo_cache`, the second start makes no request; a changed search text asks again; saving sends one
    request to `download_location` in a background thread; "I already have a wine" made at most 10
    requests and 0 the second time.
  - simulated 403 and "no photo found": fallback as described, nothing stored, no crash.
  - pause: after a simulated 403 the pause is 15 minutes; in the same session Beef Wellington (TheMealDB
    photo) and "I already have a wine" (10 dishes) make no request; with the pause moved into the past
    the app asks again; a new session asks again. After "no photo found" there is no pause (the next view
    asks again).
  - `PHOTO_IDS` (filled only in a copy of the app for the test): Ossobuco asks `GET /photos/<id>` and
    makes no search; photo and credit appear, the id is stored as the search text, the second start makes
    no request, saving sends its `download_location`, a changed id asks again; a 403 sets the pause and
    the fallback is used, nothing stored; a wrong id (404) shows no photo, no pause, nothing stored.
    Zürcher Geschnetzeltes searches with its new text.
  - a new database built from scratch (1 s on our laptop, same number of rows as before, no Wikipedia
    request) works with saving and My favorites.
  - "I already have a wine" shows 10 dishes, best match first. The three wines, scores, "why" texts and
    best bottles of all 60 dishes, and the similar dish, doneness and servings of Lasagne and Beef
    Wellington, are the same as before.
- **Known limits:**
  - With the demo key (50 requests per hour), the first visits can use up the limit; until every dish is
    in `photo_cache`, some of our dishes have no photo for a while.
  - The pause is only per session: another user (or a reload of the browser tab) asks Unsplash again
    after a 403. "No photo found" is asked again on every view of that dish (it is not stored).
  - The first photo Unsplash finds is not always the right dish; it can be fixed with `PHOTO_QUERIES`.
  - On Streamlit Community Cloud the database (and so `photo_cache`) is rebuilt when the app restarts.
- **What we checked / changed:** We tested the app without a key (no crash, MealDB photos as fallback) and with our own key (Unsplash photos with photographer credit). We checked the photos of the special dishes ourselves: Ossobuco showed charcoal, so we changed its search text, and for Zürcher Geschnetzeltes the search found nothing, so we chose a photo on unsplash.com ourselves (PHOTO_IDS). We asked the AI to read the key before the background thread, to store the search text so we can fix bad photos later, and to pause requests for 15 minutes after the rate limit is reached. We checked that the wines are unchanged and that "I already have a wine" shows 10 dishes. We also changed "60 dishes" on the home page to "60+" and shortened the "Our data" text, because users can now find TheMealDB recipes too.

---

## Entry 36 – Better choice of the Unsplash photos (AI-generated code)

- **Prompt (summary):** "Some Unsplash photos are wrong because we always take the first search result
  (Eggplant parmigiana shows spaghetti, Spaghetti alle vongole shows spaghetti with tomato sauce). Still
  one request per dish: ask for 10 results and choose the one whose description and tags contain the most
  important words of the dish name or search text. New search texts for four dishes. Photos chosen with
  the old rule must be fetched again, but spread out, because we only have 50 requests per hour."
- **What the AI changed:**
  - `fetch_unsplash()` asks for `per_page=10` (still one request) and gets the dish name as a second
    value. New `choose_best_photo()`: counts for every result how many important words are in its
    `alt_description`, `description` and tag titles; the result with the most words wins (with the same
    number, the earlier one); no word at all → the first result, as before. The words come from new
    `get_important_words()` / `get_words()` / `simple_singular()`: lower case, simple plurals ("clams" →
    "clam", "tomatoes" → "tomato", "berries" → "berry"), without `ENGLISH_STOP_WORDS` (already used for
    TF-IDF) and a few more words in `PHOTO_IGNORE_WORDS` ("food", "alle", "au", "la", "di" ...).
  - New `PHOTO_QUERIES`: Eggplant parmigiana → "eggplant parmesan baked", Spaghetti alle vongole →
    "spaghetti clams", Coq au vin → "chicken red wine stew", Gravlax → "cured salmon dill".
  - `photo_cache` stores the search text with the version of the choice in front
    (`PHOTO_CHOICE_VERSION = 'v2:'`, no new column, so old databases keep working; photo ids from
    `PHOTO_IDS` without it, because there is nothing to choose). New `get_photo_cache_key()` and
    `get_photo_cache_state()`: a stored photo is "current", "stale" (same search text, chosen with the
    old rule) or "changed" (another search text or id). `read_photo_cache()` now reads the photo of a
    dish with its search text.
  - `get_dish_photo()`: "current" → no request; "changed" or missing → asked at once (as before);
    "stale" → the old photo is shown, and a new one is fetched only for 3 dishes per session
    (`STALE_FETCHES_PER_SESSION`, counted in `st.session_state`; not counted without a key or during the
    403 pause). If the new request fails, the old photo stays and is not overwritten.
  - New `unsplash_is_available()` (key and 403 pause, used by `ask_unsplash()` and `get_dish_photo()`);
    `ask_unsplash()` passes several values. `trigger_unsplash_download()` also sends the
    `download_location` of a stale photo (it was shown), not of a "changed" one.
  - README: section *Dish photos* explains the choice and the refetch.
- **How it was tested:** with `AppTest` on copies of `wine_dine.db` (the real database was not used);
  Unsplash was simulated with `unittest.mock` (no real key):
  - choice: "spaghetti with clams" wins over "spaghetti with tomato sauce"; tags count (also when the
    description is empty); case and plurals do not matter; no matching word → first result; same number of
    words → the earlier result; "food", "with", "and", "alle" are ignored. Spaghetti alle vongole on the
    page: one request with per_page 10, the clam photo and its credit are shown, stored as
    "v2:spaghetti clams".
  - refetch: a copy of the database with old rows for all dishes. "I already have a wine" (10 dishes)
    fetched 3 stale photos per session and showed the old photo for the others (sessions 1–4: 7, 4, 1, 0
    old photos; session 5: no request); more clicks in the same session made no more requests; Gravlax
    (old text "Gravlax food") was fetched at once; Zürcher Geschnetzeltes (photo id) was not fetched again;
    saving a dish with a stale photo sent its `download_location`.
  - a 403 during a stale fetch: one request, then the pause; all 10 old photos still shown, no row
    changed. Without a key: the old photos are shown, no request.
  - all tests of entry 35 again (no key, simulated answer, 403, no photo found, photo ids, new database).
    The wines, scores, "why" texts and best bottles of all 60 dishes and the MealDB dishes are unchanged.
- **Known limits:**
  - Words that are in every result (e.g. "spaghetti") count as much as the words that matter
    (e.g. "clams"): a photo described as "pasta with clams" ties with "spaghetti with tomato sauce", and
    then the earlier one wins. The search texts in `PHOTO_QUERIES` help here.
  - Many Unsplash descriptions are short or missing; then the first result is taken as before.
  - Until all old photos are fetched again (3 per session), some dishes still show their old photo.
- **What we checked / changed:** On the live website we found wrong photos (Eggplant parmigiana showed spaghetti, Spaghetti alle vongole showed tomato sauce) and dishes without a photo (Coq au vin, Gravlax), partly because we had used up the 50 requests per hour while testing. We asked the AI to choose the best matching photo from 10 results instead of the first one, gave four dishes clearer search texts, and asked it to refresh the old photos slowly (3 per visit) so the rate limit is not used up. We checked the four dishes again with our real key.

## Entry 37 – ML step 1: exploring the Kaggle pairing dataset (AI-generated code)

- **Prompt (summary):** "Read ml/ML_PLAN.md. We start with step 1. Explain in simple words what we do
  and why before writing code." Then section by section: overview, artificial rows, cleaning and
  label, wine names.
- **What the AI did:** wrote `ml/01_explore_data.py`, which only reads the data and prints counts.
  Findings: 70 % of the rows are placeholders (random scores or deliberately extreme examples);
  10,603 rows are left; only 8 of 12 food categories are left after cleaning (Cheese, Vegetarian,
  Salty Snack and Smoky BBQ disappear); 35.3 % of the pairings are "good" (score 4–5), so the
  baseline "always guess not good" has 64.7 % accuracy; 4 of our 26 wine types (Glera, Moscato,
  Pinot Grigio, Sparkling Blend) do not appear in the Kaggle data.
- **What we checked / changed:** we read the dataset description on Kaggle ourselves: it says the
  data is "synthetic", generated by a "rule-based AI knowledge engine". The accuracy figures in the
  first version of `ml/ML_PLAN.md` ("Vorabtest") had no code behind them; we marked them as not
  verified and do not use them. We also went through the exploration script section by section and
  asked questions before each next step (for example why 35 % of the pairings count as good, what a
  confusion matrix is, and where the "Vorabtest" numbers came from). We decided to use only numbers
  that our own code reproduces.

## Entry 38 – ML step 2a: taste features per wine type (AI-generated data, checked by us)

- **Prompt (summary):** "Create ml/wine_features.csv with acidity, tannin, sweetness, body and
  sparkling for every wine type." Then: "find a source" for the values we could not find ourselves.
- **What the AI did:** proposed values on a scale of 1–3 for 33 wine types (our 26 and 7 that only
  appear in the Kaggle data) and marked uncertain values. It later read 23 Wine Folly pages and
  translated the labels with a fixed rule (low / medium-low = 1, medium = 2, medium-high / high = 3;
  dry = 1, off-dry = 2, sweet = 3).
- **What we checked / changed:**
  - We checked 8 wines ourselves with screenshots (Wine Folly for most; vergani.ch and
    nobli-app.com for Moscato; totalwine.com for White Zinfandel).
  - For the 19 wines the AI read, we spot-checked 5 (Merlot, Zinfandel, Malbec, Chardonnay, Glera):
    all 5 were read correctly.
  - Decisions: Wine Folly is our main source when sources disagree (Pinot Grigio: a wine blog says
    "low acidity", Wine Folly says "medium-high"); body is taken from Wine Folly, not from
    `wine_styles.csv` (they differed for several wines); Sparkling Blend uses the values of
    Champagne, because it is a blend and has no own profile.
  - Result: 28 values in 21 of 33 wines were different from the AI's first proposal (column `note`
    shows the old value, e.g. "was 2"). Example: the AI gave Port medium tannin and acidity, Wine
    Folly says high tannins and medium-high acidity.

## Entry 39 – ML steps 2b to 8: dish categories, training, benchmark, charts (AI-generated code and data)

- **Prompt (summary):** "Commit and then continue with step 2b, run all the steps so that I can
  show it to my professor tomorrow and ask for help."
- **What the AI did:**
  - `ml/dish_categories.csv`: 1–2 of the 8 remaining food categories for each of the 60 dishes,
    based on the ingredients (not on the sommelier wines); the Kaggle category where Kaggle has
    the same dish. 14 dishes are marked "CHECK".
  - `ml/train_model.py`: label (score 4–5 = good), 80/20 train/test split, logistic regression with
    three feature sets compared on the same split; saves `ml/pairing_model.joblib`.
  - `ml/benchmark.py`: ranks the 26 wines for every dish and counts how many of the 180 sommelier
    wines are in the model's top 3, compared with random guessing; saves `ml/ml_scores.csv`.
  - `ml/make_charts.py`: confusion matrix, benchmark and feature weights (`ml/charts/`).
  - `ml/RESULTS.md`: summary of all results, limitations and questions for the professor.
  - Found and fixed a bug in its own earlier work: notes with commas had broken `ml/wine_features.csv`.
- **What we checked / changed:** we went through all 60 dish categories together (first the 14
  uncertain ones, then the rest). Rule: Kaggle category if Kaggle has the dish, otherwise the main
  ingredient, a second category only for a strong sauce; decided by the dish, not by the benchmark.
  Changed: Cheese fondue and Raclette + Acidic, Wiener schnitzel Poultry + Acidic (was Pork),
  Pizza Margherita + Creamy. Benchmark after the check: 20.0 % of the sommelier wines in the top 3
  (random 11.5 %). We had "variant A/B" renamed to "1 or 2 food categories per dish" because it
  confused us, and we went through train_model.py section by section. We showed the results and our
  open questions to our tutor, who approved them.

## Entry 40 – Beta switch: the match score from our ML model in the app (AI-generated code)

- **Prompt (summary):** "We hand in two versions: our main version keeps the existing
  predict_match_score, and a test/beta version uses our machine learning results - one app with a
  beta switch, and in the beta version for all places where predict_match_score is used."
- **What the AI did:** in `streamlit_app.py` it added the sidebar switch "Beta: machine learning
  score" (off by default) and the functions `ml_beta_is_on()`, `get_ml_dish_id()`,
  `predict_ml_match_score()` and `get_ml_why_text()`. `predict_match_score()` checks the switch,
  so every page uses the model when it is on. Scores are read from `ml/ml_scores.csv` and shown as they
  are (probability x 100) as a probability ("45 % · Possibly a good match") with their own limits for
  the colours and words of the match bar (Very likely from 70 %, Likely 55, Possibly 40, Unlikely 25,
  Very unlikely 10); desserts keep the sommelier table; wines with the same taste features
  (same score) are grouped and the top 3 shows one wine per group (sommelier table first, then the
  average Wine Enthusiast rating), the "why" text names the other wines of the group; MealDB dishes
  use `similar_dish_id`. Tested all pages with and without the switch.
- **What we checked / changed:** We tested the beta version in the browser. We decided that desserts
  always keep the sommelier table, and we asked for own colour limits for the ML scores and for
  probabilities instead of "Perfect match", which we found misleading. With a screenshot we reported
  that Pad thai showed three wines with the same score and the same explanation in alphabetical
  order; this led to one wine per taste group.

## Entry 41 – Beta charts: how our model decides (AI-generated code)

- **Prompt (summary):** "Can we show the machine learning, the logistic regression, visually, like
  the charts of another group, and put it nicely into the beta version? Can I see a preview before
  I push?"
- **What the AI did:** `ml/benchmark.py` also writes `ml/category_scores.csv` (probability for every
  wine x food category) and `ml/feature_weights.csv` (the weights of the model), and `ml_scores.csv`
  now also has the exact probability. In `streamlit_app.py`, with the beta switch on, the page
  "I know what I'm cooking" shows the box "How our model decides (beta)" with three Altair charts:
  the S-curve (sigmoid) with the 26 wines of the dish on it, the weights of the taste features for
  the food categories of the dish, and a heatmap of every wine x food category. Not for desserts.
- **What we checked / changed:** we looked at the charts in the browser before committing. The idea
  came from us: we showed screenshots of charts by another group and asked for a visual of the
  logistic regression.

## Entry 42 – Docstrings with input and output in the ML part (AI-generated documentation)

- **Prompt (summary):** "Please check that the ML part is well documented - our professor said every
  function needs a docstring with its input and output (if there is one)."
- **What the AI did:** checked all 41 functions of the ML part (`ml/01_explore_data.py`,
  `ml/train_model.py`, `ml/benchmark.py`, `ml/make_charts.py` and the ML functions in
  `streamlit_app.py`). Three `main()` functions had no docstring, most others had no input and output,
  and the docstring of `predict_match_score()` still called it a placeholder. Every docstring now has
  a short description, **Input:** (the parameters, if any) and **Output:** (the return value, or what
  the function prints, shows or saves). Only docstrings were changed; all scripts and pages were run
  again with the same results.
- **What we checked / changed:** The request came from our professor's feedback that every function
  needs a docstring with its input and output. We read the new docstrings ourselves afterwards.

## Entry 43 – Docstrings with input and output in the whole app (AI-generated documentation)

- **Prompt (summary):** "Every Python file and every function should be documented in one uniform
  format: a short description, the input and the output - exactly the format of the ML part
  (entry 42). Change only the text inside docstrings, nothing else, and prove that no code changed."
- **What the AI did:** added **Input:** and **Output:** to the 75 functions of `streamlit_app.py`
  that did not have them yet (loading the data, database, wine search, TheMealDB, profile,
  recommendations, Unsplash, saving and the page functions), and "Input: none" to the 8 ML
  functions without parameters. The same parameter always has the same wording (e.g. "dish: one
  row of the dishes table or a MealDB dish"). Lines of the old descriptions that already named a
  parameter or the return value moved into Input/Output (`recommend_dishes`, `ask_unsplash`,
  `show_recipe`, `ask_for_wine`); `plan_next_meals` now says that the page stores its result in
  st.session_state. The module docstring of `streamlit_app.py` now mentions TheMealDB, Unsplash and
  the beta switch. Four checks: the code without docstrings is identical before and after (AST of
  all 5 files), 0 changed lines outside docstrings, all 116 functions have Input and Output and
  all 5 files a module docstring, the app starts without errors (also with the beta switch on)
  and all 4 ML scripts can be imported.
- **What we checked / changed:** We asked the AI to change only the docstrings and to prove it with four checks: the code without docstrings is identical before and after (AST check), 0 changed lines are outside docstrings, all 116 functions have Input and Output, and the app and the ML scripts still run. We used the Input/Output format of the ML part so the whole project is uniform, and we only added "Input: none" to the ML docstrings after checking with our teammate. We clicked through the app ourselves and it looks and works exactly as before.

## Entry 44 – Taste radar ("spider web") in the wine cards (AI-generated code)

- **Why:** our visualization (requirement 3) was mostly the match bar and a bar chart. We wanted
  a chart that shows the core of our app: *why* a wine fits a dish.
- **Our idea and design:** one radar chart per wine card with two shapes: what the dish needs and
  what the wine has. Text (taste, why it matches, sommelier notes) on the left, chart on the right.
  We chose this design from two mockups the AI made for us.
- **Prompt (summary):** "Build the radar chart into our website: the dish's needs vs. the wine,
  next to the text of the wine card, exactly like the mockup."
- **What the AI generated:** in `streamlit_app.py` the functions `get_wine_taste`,
  `get_dish_taste_needs` and `show_taste_radar` (chart made with **plotly**, added to
  `requirements.txt`), and two columns in `show_wine_details`. The wine's shape uses the taste
  features of `ml/wine_features.csv` (body, acidity, tannin, sweetness, bubbles). The dish's needs
  are the weighted average of the features of the 3 wines the app recommends for the dish.
- **A decision the AI explained to us:** the first idea was to take the dish's needs from the top
  wines of our ML model. The AI checked this for several dishes and found that the model rates
  heavy reds best for the Caprese salad and dry wines best for desserts, so the chart would have
  contradicted the wines shown on the page. That is why the needs come from the 3 recommended
  wines (with the beta switch on, these come from our ML model too).
- **How it was tested:** started the app with Moules-frites, Caprese salad, Rack of lamb (beta
  switch on) and Apple strudel: no errors, 3 charts per page, values checked; screenshots of the
  wine cards.
- **What we checked / changed:** The radar chart was our own idea. In the first mockup there were two
  charts; we wanted only one, with the two lines (what the dish needs and what the wine has), and
  we asked to remove the line about mineral notes from the wine card. We put the changed files
  into our project, pushed them to GitHub ("Spider web for wine tastes", 9.12.) and tested the
  chart in the app with Moules-frites and a few other dishes.

---

## Reflection for the video

- **What worked well with AI:** AI was very helpful for quickly creating first versions and turning
  our descriptions into working code. In the machine learning part, it explained the theory step by
  step (for example what a label, a baseline or the AUC is) and wrote code that gives the same
  numbers every time it runs.
- **What did not work / where we had to correct the AI:** some of our ideas were not implemented the
  way we had imagined, and the AI sometimes misunderstood what we wanted. In the machine learning
  part, its first proposals were often not correct: when we checked the taste features of the wines
  against Wine Folly, 28 values for 21 of 33 wines had to be corrected. Numbers in our first plan
  had no code behind them, and the first beta version showed several wines with the same score and
  the same explanation. We only found these problems because we checked the results ourselves, in
  the data and in the browser.
- **How we changed our way of using AI during the project:** we learned to describe our ideas more
  precisely and in smaller steps, and we adjusted some parts ourselves. In the machine learning
  part, we went through the code section by section, used only numbers that our own scripts had
  produced, and checked every value the AI proposed against a source. For the last changes, we
  always asked the AI for a plan first, worked on a separate branch, checked the changes before
  saving them, and merged them into main through a pull request.
- **What we would do differently next time:** we would write down our ideas more clearly before we
  start and give them to the AI piece by piece with clearer instructions, so that fewer corrections
  are needed later. We would check every number and every value the AI proposes against our own code
  or a reliable source from the start, and test early in the real app, because some problems only
  become visible there.
