"""Steps 5 and 6 of the ML plan: compare the model with our sommelier pairings and save the scores.

The test set in train_model.py only shows how well the model learned the Kaggle data.
Here we check something more important: does the model recommend the same wines as a sommelier?

For each of our 60 dishes the model ranks our 26 wine types (best score = rank 1).
pairings.csv contains 3 sommelier wines per dish (180 in total), our "ground truth".
We count how many of these 180 sommelier wines are in the model's top 3 for that dish.

At the end the scores of the final model are saved to ml/ml_scores.csv (60 dishes x 26 wines).

Run it from the repository folder with:  python3 ml/benchmark.py
"""

# AI-generated (Claude) - see AI_USE_LOG.md entries 39 and 41

import os
from math import comb

import pandas as pd
from sklearn.model_selection import train_test_split

from train_model import (DATA_FOLDER, FEATURE_SETS, FINAL_FEATURE_SET, FOOD_CATEGORIES, ML_FOLDER,
                         RANDOM_STATE, load_training_data, load_wine_features, make_features, train)

NUMBER_OF_APP_WINES = 26


def train_on_training_set(data, feature_set, all_wine_types):
    """Train a model on the same 80 % training set as in train_model.py.

    Input:
        data: the table of instances (from load_training_data)
        feature_set: which features to use - 'names', 'names_x_food' or 'taste_x_food'
        all_wine_types: the list of all 33 wine types
    Output:
        the trained model (a scikit-learn LogisticRegression)
    """
    train_rows, test_rows = train_test_split(
        data, test_size=0.2, random_state=RANDOM_STATE, stratify=data['good'])
    return train(make_features(train_rows, feature_set, all_wine_types), train_rows['good'])


def score_all_dishes(model, feature_set, all_wine_types, use_second_category=True):
    """Return a table with the match score (1-100) of every dish x every wine of our app.

    Input:
        model: a trained model (from train_on_training_set)
        feature_set: the feature set the model was trained with
        all_wine_types: the list of all 33 wine types
        use_second_category: False = only category_1 of the dish;
                             True (default) = average of the predictions for category_1 and category_2
    Output:
        a table with one row per dish x wine (60 x 26 = 1,560 rows): dish_id, dish, wine_type,
        probability, score (probability x 100) and rank (1 = best wine for the dish)
    """
    wines = load_wine_features()
    app_wines = wines[wines['in_app'] == 'yes']
    dishes = pd.read_csv(os.path.join(ML_FOLDER, 'dish_categories.csv'))

    results = []
    for index, dish in dishes.iterrows():
        categories = [dish['category_1']]
        if use_second_category and isinstance(dish['category_2'], str):
            categories.append(dish['category_2'])

        # one row per wine and category, e.g. 26 wines x 2 categories = 52 rows
        rows = pd.concat([app_wines.assign(food_category=category) for category in categories],
                         ignore_index=True)
        rows['probability'] = model.predict_proba(
            make_features(rows, feature_set, all_wine_types))[:, 1]

        # average over the categories of the dish -> one probability per wine
        per_wine = rows.groupby('wine_type')['probability'].mean().reset_index()
        per_wine['dish_id'] = dish['dish_id']
        per_wine['dish'] = dish['dish']
        results.append(per_wine)

    scores = pd.concat(results, ignore_index=True)
    # probability x 100 = match score, at least 1
    scores['score'] = (scores['probability'] * 100).round().clip(lower=1).astype(int)
    # rank 1 = best wine for this dish (equal probabilities share the average rank)
    scores['rank'] = scores.groupby('dish_id')['probability'].rank(ascending=False, method='average')
    return scores[['dish_id', 'dish', 'wine_type', 'probability', 'score', 'rank']]


def compare_with_sommeliers(scores):
    """How well does the model's ranking match the 3 sommelier wines of each dish?

    Input:
        scores: the table of all scores (from score_all_dishes)
    Output:
        a dictionary with the share of sommelier wines in the model's top 3, the share of dishes
        with at least one hit, the average rank of the sommelier wines, and the same two numbers
        for the 4 wines the model never saw in training
    """
    sommelier = pd.read_csv(os.path.join(DATA_FOLDER, 'pairings.csv'))
    merged = sommelier.merge(scores, on=['dish_id', 'wine_type'], how='left')
    merged['in_top_3'] = merged['rank'] <= 3

    # wines that do not appear in the Kaggle data (the model never saw them in training)
    unseen_wines = ['Glera', 'Moscato', 'Pinot Grigio', 'Sparkling Blend']
    unseen = merged[merged['wine_type'].isin(unseen_wines)]

    return {
        'sommelier wines in top 3': merged['in_top_3'].mean(),
        'dishes with at least 1 hit': merged.groupby('dish_id')['in_top_3'].any().mean(),
        'average rank of sommelier wines': merged['rank'].mean(),
        'unseen wines: in top 3': unseen['in_top_3'].mean(),
        'unseen wines: average rank': unseen['rank'].mean(),
    }


def random_guessing():
    """The same numbers for a model that ranks the 26 wines randomly (calculated, not simulated).

    Input:
        none
    Output:
        a dictionary with the same keys as compare_with_sommeliers, for random guessing
    """
    n = NUMBER_OF_APP_WINES
    return {
        # each sommelier wine has a 3 in 26 chance to be in a random top 3
        'sommelier wines in top 3': 3 / n,
        # 1 - chance that none of the 3 sommelier wines is in the random top 3
        'dishes with at least 1 hit': 1 - comb(n - 3, 3) / comb(n, 3),
        # the average of the ranks 1 to 26
        'average rank of sommelier wines': (n + 1) / 2,
        'unseen wines: in top 3': 3 / n,
        'unseen wines: average rank': (n + 1) / 2,
    }


def print_results(name, result):
    """Print one line of the comparison table.

    Input:
        name: the name of the model, shown at the start of the line
        result: a dictionary from compare_with_sommeliers or random_guessing
    Output:
        nothing returned; prints one line
    """
    print(f"{name:<58}"
          f"{result['sommelier wines in top 3'] * 100:>6.1f} %"
          f"{result['dishes with at least 1 hit'] * 100:>9.1f} %"
          f"{result['average rank of sommelier wines']:>9.1f}"
          f"{result['unseen wines: in top 3'] * 100:>10.1f} %"
          f"{result['unseen wines: average rank']:>9.1f}")


def main():
    """Compare all models with the sommelier pairings and save the results for the app.

    Input:
        none
    Output:
        nothing returned; prints the comparison table and saves ml/benchmark_results.csv,
        ml/ml_scores.csv, ml/category_scores.csv and ml/feature_weights.csv
    """
    all_wine_types = sorted(load_wine_features()['wine_type'])
    cleaned = load_training_data()

    print('Benchmark: 180 sommelier pairings (3 per dish, 60 dishes), 26 wines per dish')
    print()
    print(f"{'':<58}{'in top 3':>8}{'dishes':>11}{'avg rank':>9}"
          f"{'unseen:':>10}{'unseen:':>10}")
    print(f"{'':<58}{'':>8}{'with hit':>11}{'(1-26)':>9}{'top 3':>10}{'avg rank':>10}")
    print_results('Random guessing', random_guessing())

    # 1. the three feature sets (up to 2 food categories per dish)
    all_results = {'random': random_guessing()}
    final_scores = None
    for feature_set, description in FEATURE_SETS.items():
        model = train_on_training_set(cleaned, feature_set, all_wine_types)
        scores = score_all_dishes(model, feature_set, all_wine_types, use_second_category=True)
        result = compare_with_sommeliers(scores)
        all_results[feature_set] = result
        print_results(description, result)
        if feature_set == FINAL_FEATURE_SET:
            final_model = model
            final_scores = scores

    # 2. the final model with only 1 food category per dish
    scores_a = score_all_dishes(final_model, FINAL_FEATURE_SET, all_wine_types,
                                use_second_category=False)
    all_results['one_category'] = compare_with_sommeliers(scores_a)
    print_results('final model, only 1 food category per dish', all_results['one_category'])

    # 3. trained WITH the artificial rows (to check that removing them was right)
    with_artificial = load_training_data(remove_artificial_rows=False)
    model = train_on_training_set(with_artificial, FINAL_FEATURE_SET, all_wine_types)
    scores = score_all_dishes(model, FINAL_FEATURE_SET, all_wine_types, use_second_category=True)
    all_results['with_artificial_rows'] = compare_with_sommeliers(scores)
    print_results('final model, trained WITH the artificial rows', all_results['with_artificial_rows'])
    print()

    # save the results for the charts (make_charts.py)
    pd.DataFrame(all_results).T.to_csv(os.path.join(ML_FOLDER, 'benchmark_results.csv'))

    # step 6: save the scores of the final model for the app
    # (probability: the exact value, used by the S-curve chart in the app)
    final_scores[['dish_id', 'dish', 'wine_type', 'score', 'probability']].sort_values(
        ['dish_id', 'score'], ascending=[True, False]).round({'probability': 4}).to_csv(
        os.path.join(ML_FOLDER, 'ml_scores.csv'), index=False)
    print('Saved', len(final_scores), 'scores (60 dishes x 26 wines) to ml/ml_scores.csv')

    # for the charts of the beta version in the app: what the model learned
    save_chart_data(final_model, all_wine_types)


def save_chart_data(model, all_wine_types):
    """Save two small tables for the charts in the app (the app itself trains nothing).

    Input:
        model: the final trained model
        all_wine_types: the list of all 33 wine types
    Output:
        nothing returned; saves ml/category_scores.csv (the probability of a good pairing for
        every wine x food category) and ml/feature_weights.csv (the weight of every feature)
    """
    wines = load_wine_features()
    app_wines = wines[wines['in_app'] == 'yes']

    # every app wine with every food category: 26 x 8 = 208 rows
    rows = pd.concat([app_wines.assign(food_category=category) for category in FOOD_CATEGORIES],
                     ignore_index=True)
    features = make_features(rows, FINAL_FEATURE_SET, all_wine_types)
    rows['probability'] = model.predict_proba(features)[:, 1].round(4)
    rows[['wine_type', 'food_category', 'probability']].to_csv(
        os.path.join(ML_FOLDER, 'category_scores.csv'), index=False)

    # the weights: one number per feature column (positive = towards a good pairing)
    weights = pd.DataFrame({'feature': features.columns, 'weight': model.coef_[0].round(3)})
    weights.to_csv(os.path.join(ML_FOLDER, 'feature_weights.csv'), index=False)
    print('Saved the chart data to ml/category_scores.csv and ml/feature_weights.csv')


if __name__ == '__main__':
    main()
