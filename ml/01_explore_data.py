"""Step 1 of the ML plan: understand the Kaggle wine and food pairing dataset.

This script only reads the data and prints what it finds.
It does not change any file and does not train a model.

Run it from the repository folder with:  python3 ml/01_explore_data.py
"""

# AI-generated (Claude) - see AI_USE_LOG.md entry 37

import os

import pandas as pd

# the data files are in the main folder of the repository (one folder above ml/)
DATA_FOLDER = os.path.join(os.path.dirname(__file__), '..')


def load_pairings():
    """Read the Kaggle pairing dataset, exactly as it is (nothing removed yet).

    Input:
        none
    Output:
        a table (DataFrame) with all 34,933 rows of wine_food_pairings.csv
    """
    return pd.read_csv(os.path.join(DATA_FOLDER, 'wine_food_pairings.csv'))


def show_overview(pairings):
    """Section 1: how big is the dataset and what does one row (instance) look like?

    Input:
        pairings: the table of the Kaggle dataset (from load_pairings)
    Output:
        nothing returned; prints the number of rows and columns, five example rows and
        the number of different values per column
    """
    print('=== 1. Overview ===')
    print('Number of rows (instances):', len(pairings))
    print('Number of columns:', len(pairings.columns))
    print('Columns:', list(pairings.columns))
    print()

    # show 5 random rows - random_state=1 makes sure we always get the same 5 rows
    print('Five example rows:')
    print(pairings.sample(5, random_state=1).to_string())
    print()

    # how many different values does each column have?
    print('Number of different values per column:')
    for column in ['wine_type', 'wine_category', 'food_item', 'food_category', 'cuisine']:
        print(' ', column, ':', pairings[column].nunique())
    print()


# the three descriptions that look like placeholders and not like a real reason
SUSPICIOUS_DESCRIPTIONS = [
    'Heuristic pairing assessment.',
    'Deliberately bad pairing example for contrast.',
    'Idealized perfect pairing example for contrast.',
]


def show_artificial_rows(pairings):
    """Section 2: which rows are placeholders, and what scores do they have?

    Input:
        pairings: the table of the Kaggle dataset (from load_pairings)
    Output:
        nothing returned; prints how often each description appears, the scores of the
        three suspicious groups and their share of all rows
    """
    print('=== 2. Artificial rows ===')

    # how often does each reason (description) appear?
    print('Number of different descriptions:', pairings['description'].nunique())
    print()
    print('How often each description appears:')
    print(pairings['description'].value_counts().to_string())
    print()

    # for each suspicious group: how many rows have score 1, 2, 3, 4 and 5?
    for description in SUSPICIOUS_DESCRIPTIONS:
        group = pairings[pairings['description'] == description]
        scores = group['pairing_quality'].value_counts().sort_index()
        print('"' + description + '"')
        print('  rows:', len(group), '| rows per score:', scores.to_dict())
    print()

    # how big is the share of the suspicious rows?
    suspicious = pairings['description'].isin(SUSPICIOUS_DESCRIPTIONS)
    print('Suspicious rows in total:', suspicious.sum(),
          '(' + str(round(suspicious.mean() * 100)) + ' % of all rows)')
    print()


# some wine names in the Kaggle dataset differ from the names in our app
# (copied from KAGGLE_NAME_FIXES in streamlit_app.py - we do not import the app,
# because importing it would start the whole Streamlit app)
KAGGLE_NAME_FIXES = {
    'Syrah/Shiraz': 'Syrah',
    'Gamay (Beaujolais)': 'Gamay',
    'Riesling (dry)': 'Riesling',
    'Provence Rosé': 'Rosé',
    'Champagne': 'Champagne Blend',
}


def clean_pairings(pairings):
    """Remove the artificial rows and use the same wine names as our app.

    Input:
        pairings: the table of the Kaggle dataset (from load_pairings)
    Output:
        a new table without the placeholder rows (10,603 rows), with the wine names of our app
    """
    # same steps as load_kaggle_pairings() in streamlit_app.py
    cleaned = pairings[~pairings['description'].isin(SUSPICIOUS_DESCRIPTIONS)].copy()
    cleaned['wine_type'] = cleaned['wine_type'].replace(KAGGLE_NAME_FIXES)
    return cleaned


def show_cleaned_data(cleaned):
    """Section 3: what is left after cleaning, and what is our label?

    Input:
        cleaned: the cleaned table (from clean_pairings)
    Output:
        nothing returned; prints the rows per food category and per score, the share of
        good pairings (label) and the baseline accuracy
    """
    print('=== 3. Cleaned data and label ===')
    print('Rows left after cleaning:', len(cleaned))
    print()

    # which food categories are left? (some disappear with the artificial rows)
    print('Rows per food category after cleaning:')
    print(cleaned['food_category'].value_counts().to_string())
    print()

    # the scores 1 to 5
    print('Rows per score (pairing_quality):')
    print(cleaned['pairing_quality'].value_counts().sort_index().to_string())
    print()

    # our label: score 4 or 5 = good pairing (yes), score 1, 2 or 3 = not good (no)
    good = cleaned['pairing_quality'] >= 4
    print('Label "good pairing" (score 4 or 5):')
    print('  good:    ', good.sum(), '(' + str(round(good.mean() * 100, 1)) + ' %)')
    print('  not good:', (~good).sum(), '(' + str(round((1 - good.mean()) * 100, 1)) + ' %)')
    print()

    # baseline: a "model" that always says "not good" without learning anything
    print('Baseline "always guess not good": accuracy',
          str(round((1 - good.mean()) * 100, 1)) + ' %')
    print()


def show_wine_names(cleaned):
    """Section 4: do the Kaggle wine names match the 26 wine types of our app?

    Input:
        cleaned: the cleaned table (from clean_pairings)
    Output:
        nothing returned; prints which wine types are in both, only in our app or only in
        Kaggle, and how many sommelier pairings use a wine the model never sees
    """
    print('=== 4. Wine names: Kaggle vs. our app ===')
    our_wines = set(pd.read_csv(os.path.join(DATA_FOLDER, 'wine_styles.csv'))['wine_type'])
    kaggle_wines = set(cleaned['wine_type'])
    print('Wine types in our app:', len(our_wines))
    print('Wine types in the cleaned Kaggle data:', len(kaggle_wines))
    print()

    # sorted() puts the names in alphabetical order, so the output is easy to read
    print('In both (the model can learn these directly):', len(our_wines & kaggle_wines))
    print(' ', sorted(our_wines & kaggle_wines))
    print()
    missing = our_wines - kaggle_wines
    print('In our app, but NOT in Kaggle (the model never sees them):', len(missing))
    print(' ', sorted(missing))
    print()
    print('In Kaggle, but not in our app (useful for learning, not shown in the app):')
    print(' ', sorted(kaggle_wines - our_wines))
    print()

    # do the missing wines appear in the sommelier pairings (our benchmark)?
    sommelier = pd.read_csv(os.path.join(DATA_FOLDER, 'pairings.csv'))
    print('Sommelier pairings (pairings.csv):', len(sommelier))
    print('Sommelier pairings with a wine the model never sees:')
    print(sommelier[sommelier['wine_type'].isin(missing)]['wine_type'].value_counts().to_string())
    print()


# run the sections one after the other
pairings = load_pairings()
show_overview(pairings)
show_artificial_rows(pairings)
cleaned = clean_pairings(pairings)
show_cleaned_data(cleaned)
show_wine_names(cleaned)
