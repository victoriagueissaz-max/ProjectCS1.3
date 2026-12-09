"""Steps 3 and 4 of the ML plan: define the label and train a logistic regression.

What this script does:
1. read the Kaggle pairing dataset and remove the artificial rows (see 01_explore_data.py)
2. label: a pairing is "good" if pairing_quality is 4 or 5
3. split the instances into a training set (80 %) and a test set (20 %)
4. train three models with different features and compare them on the test set
5. save the final model to ml/pairing_model.joblib

The app does NOT run this script. It only reads the results (ml/ml_scores.csv).

Run it from the repository folder with:  python3 ml/train_model.py
"""

# AI-generated (Claude) - see AI_USE_LOG.md entry 39

import os

import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, roc_auc_score
from sklearn.model_selection import train_test_split

ML_FOLDER = os.path.dirname(os.path.abspath(__file__))
DATA_FOLDER = os.path.join(ML_FOLDER, '..')

# the same random_state every time, so everybody gets exactly the same split and numbers
RANDOM_STATE = 42

# rows that are placeholders and not real reasons (see 01_explore_data.py, section 2)
SUSPICIOUS_DESCRIPTIONS = [
    'Heuristic pairing assessment.',
    'Deliberately bad pairing example for contrast.',
    'Idealized perfect pairing example for contrast.',
]

# same as KAGGLE_NAME_FIXES in streamlit_app.py
KAGGLE_NAME_FIXES = {
    'Syrah/Shiraz': 'Syrah',
    'Gamay (Beaujolais)': 'Gamay',
    'Riesling (dry)': 'Riesling',
    'Provence Rosé': 'Rosé',
    'Champagne': 'Champagne Blend',
}

# the 8 food categories that are left after cleaning (see 01_explore_data.py, section 3)
FOOD_CATEGORIES = ['Acidic', 'Creamy', 'Dessert', 'Pork', 'Poultry', 'Red Meat', 'Seafood', 'Spicy']

# the taste features of a wine (from ml/wine_features.csv)
WINE_FEATURES = ['body', 'acidity', 'tannin', 'sweetness', 'sparkling', 'red']

# the three feature sets we compare
FEATURE_SETS = {
    'names': 'wine name + food category',
    'names_x_food': 'wine name + food category + wine name x food category',
    'taste_x_food': 'taste features + food category + taste feature x food category',
}

# the feature set of our final model (chosen after comparing - see ml/RESULTS.md)
FINAL_FEATURE_SET = 'taste_x_food'


def load_wine_features():
    """Read ml/wine_features.csv and add the feature 'red' (1 = red wine, 0 = not red).

    Input:
        none
    Output:
        a table with one row per wine type (33) and its taste features
        (body, acidity, tannin, sweetness, sparkling, red)
    """
    wines = pd.read_csv(os.path.join(ML_FOLDER, 'wine_features.csv'))
    wines['red'] = (wines['color'] == 'red').astype(int)
    return wines


def load_training_data(remove_artificial_rows=True):
    """Read the Kaggle dataset, clean it and add the label and the taste features of each wine.

    Input:
        remove_artificial_rows: True (default) = remove the placeholder rows;
                                False = keep them (only for the comparison in benchmark.py)
    Output:
        a table with one row per instance: wine_type, food_category, the label 'good'
        (1 = score 4 or 5, 0 = otherwise) and the taste features of the wine
    """
    pairings = pd.read_csv(os.path.join(DATA_FOLDER, 'wine_food_pairings.csv'))
    if remove_artificial_rows:
        pairings = pairings[~pairings['description'].isin(SUSPICIOUS_DESCRIPTIONS)].copy()
        # Cheese, Vegetarian, Salty Snack and Smoky BBQ are only in the artificial rows
    else:
        # only used for the comparison in benchmark.py: keep the 8 categories our dishes use
        pairings = pairings[pairings['food_category'].isin(FOOD_CATEGORIES)].copy()
    pairings['wine_type'] = pairings['wine_type'].replace(KAGGLE_NAME_FIXES)

    # the label: 1 = good pairing (score 4 or 5), 0 = not good (score 1, 2 or 3)
    pairings['good'] = (pairings['pairing_quality'] >= 4).astype(int)

    # add the taste features of the wine to every row (like a VLOOKUP in Excel)
    pairings = pairings.merge(load_wine_features(), on='wine_type', how='left')
    return pairings


def make_features(rows, feature_set, all_wine_types):
    """Turn rows (wine_type, food_category and taste features) into a table of numbers.

    Logistic regression only understands numbers, so every category becomes a 0/1 column
    ("one-hot encoding"). For example the column 'food=Seafood' is 1 for seafood dishes, else 0.

    Input:
        rows: a table with the columns wine_type, food_category and the taste features
        feature_set: which features to build - 'names', 'names_x_food' or 'taste_x_food'
        all_wine_types: the list of all 33 wine types (so every call gets the same columns)
    Output:
        a table of numbers with one row per input row and one column per feature
        (62 columns for 'taste_x_food')
    """
    # we collect the columns in a dictionary {column name: values} and build the table at the end
    features = {}

    # food category: one 0/1 column per category (used by all three feature sets)
    for category in FOOD_CATEGORIES:
        features['food=' + category] = (rows['food_category'] == category).astype(int)

    if feature_set in ['names', 'names_x_food']:
        # wine name: one 0/1 column per wine type
        for wine in all_wine_types:
            features['wine=' + wine] = (rows['wine_type'] == wine).astype(int)

    if feature_set == 'names_x_food':
        # combination: 1 only if BOTH the wine and the food category match
        for wine in all_wine_types:
            for category in FOOD_CATEGORIES:
                features['wine=' + wine + ' x food=' + category] = (
                    (rows['wine_type'] == wine) & (rows['food_category'] == category)).astype(int)

    if feature_set == 'taste_x_food':
        # the taste features themselves (numbers 1 to 3, or 0/1 for sparkling and red)
        for feature in WINE_FEATURES:
            features[feature] = rows[feature]
        # combination: the taste feature counts only for one food category
        # e.g. 'tannin x food=Red Meat' is the tannin value for red meat dishes and 0 otherwise
        for feature in WINE_FEATURES:
            for category in FOOD_CATEGORIES:
                features[feature + ' x food=' + category] = (
                    rows[feature] * (rows['food_category'] == category))
    return pd.DataFrame(features, index=rows.index)


def train(features, labels):
    """Train a logistic regression (max_iter: allow enough steps so the training finishes).

    Input:
        features: the table of numbers of the training set (from make_features)
        labels: the label of every row (1 = good pairing, 0 = not good)
    Output:
        the trained model (a scikit-learn LogisticRegression with one weight per feature)
    """
    model = LogisticRegression(max_iter=2000)
    model.fit(features, labels)
    return model


def evaluate(model, features, labels):
    """Return accuracy, AUC and confusion matrix of a model on the test set.

    Input:
        model: a trained model (from train)
        features: the table of numbers of the test set (from make_features)
        labels: the true label of every row of the test set
    Output:
        a dictionary with 'accuracy' (share of correct yes/no answers), 'auc' (how well the
        model ranks good above bad pairings) and 'confusion_matrix' (2 x 2 table)
    """
    predictions = model.predict(features)                 # 0 or 1 (threshold 0.5)
    probabilities = model.predict_proba(features)[:, 1]   # probability of "good"
    return {
        'accuracy': accuracy_score(labels, predictions),
        'auc': roc_auc_score(labels, probabilities),
        'confusion_matrix': confusion_matrix(labels, predictions),
    }


def main():
    """Train and compare the three feature sets on the same train/test split, then save the final model.

    Input:
        none
    Output:
        nothing returned; prints the numbers of every model and saves the final model
        to ml/pairing_model.joblib
    """
    data = load_training_data()
    all_wine_types = sorted(load_wine_features()['wine_type'])
    print('Instances after cleaning:', len(data))
    print('Share of good pairings (label = 1):', round(data['good'].mean() * 100, 1), '%')
    print()

    # train/test split: 80 % for training, 20 % for testing
    # stratify keeps the share of good pairings the same in both parts
    train_rows, test_rows = train_test_split(
        data, test_size=0.2, random_state=RANDOM_STATE, stratify=data['good'])
    print('Training set:', len(train_rows), 'instances | Test set:', len(test_rows), 'instances')
    print()

    # baseline: always guess "not good" (the most common label)
    baseline = 1 - test_rows['good'].mean()
    print('Baseline "always not good": accuracy', round(baseline * 100, 1), '%')
    print()

    # train and evaluate the three feature sets on the SAME split
    results = {}
    for feature_set, description in FEATURE_SETS.items():
        x_train = make_features(train_rows, feature_set, all_wine_types)
        x_test = make_features(test_rows, feature_set, all_wine_types)
        model = train(x_train, train_rows['good'])
        result = evaluate(model, x_test, test_rows['good'])
        results[feature_set] = (model, result, list(x_train.columns))

        print('Feature set:', description, '(' + str(x_train.shape[1]) + ' features)')
        print('  accuracy:', round(result['accuracy'] * 100, 1), '%  | AUC:', round(result['auc'], 3))
        print('  confusion matrix (rows = truth not good / good, columns = prediction not good / good):')
        print('   ', result['confusion_matrix'][0], '\n   ', result['confusion_matrix'][1])
        print()

    # save the final model together with the names of its features
    model, result, columns = results[FINAL_FEATURE_SET]
    joblib.dump({'model': model, 'feature_set': FINAL_FEATURE_SET, 'columns': columns,
                 'test_result': result, 'baseline': baseline},
                os.path.join(ML_FOLDER, 'pairing_model.joblib'))
    print('Saved final model (' + FEATURE_SETS[FINAL_FEATURE_SET] + ') to ml/pairing_model.joblib')


# only run main() when the script is started directly, not when another script imports it
if __name__ == '__main__':
    main()
