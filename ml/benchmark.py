"""Steps 5 and 6 of the ML plan: compare the model with our sommelier pairings and save the scores.

The test set in train_model.py only shows how well the model learned the Kaggle data.
Here we check something more important: does the model recommend the same wines as a sommelier?

For each of our 60 dishes the model ranks our 26 wine types (best score = rank 1).
pairings.csv contains 3 sommelier wines per dish (180 in total), our "ground truth".
We count how many of these 180 sommelier wines are in the model's top 3 for that dish.

At the end the scores of the final model are saved to ml/ml_scores.csv (60 dishes x 26 wines).

Run it from the repository folder with:  python3 ml/benchmark.py
"""

import os
from math import comb

import pandas as pd
from sklearn.model_selection import train_test_split

from train_model import (DATA_FOLDER, FEATURE_SETS, FINAL_FEATURE_SET, ML_FOLDER, RANDOM_STATE,
                         load_training_data, load_wine_features, make_features, train)

NUMBER_OF_APP_WINES = 26


def train_on_training_set(data, feature_set, all_wine_types):
    """Train a model on the same 80 % training set as in train_model.py."""
    train_rows, test_rows = train_test_split(
        data, test_size=0.2, random_state=RANDOM_STATE, stratify=data['good'])
    return train(make_features(train_rows, feature_set, all_wine_types), train_rows['good'])


def score_all_dishes(model, feature_set, all_wine_types, use_second_category=True):
    """Return a table with the match score (1-100) of every dish x every wine of our app.

    use_second_category=False -> variant A: only category_1 of the dish
    use_second_category=True  -> variant B: average of the predictions for category_1 and category_2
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
    """How well does the model's ranking match the 3 sommelier wines of each dish?"""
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
    """The same numbers for a model that ranks the 26 wines randomly (calculated, not simulated)."""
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
    """Print one line of the comparison table."""
    print(f"{name:<58}"
          f"{result['sommelier wines in top 3'] * 100:>6.1f} %"
          f"{result['dishes with at least 1 hit'] * 100:>9.1f} %"
          f"{result['average rank of sommelier wines']:>9.1f}"
          f"{result['unseen wines: in top 3'] * 100:>10.1f} %"
          f"{result['unseen wines: average rank']:>9.1f}")


def main():
    all_wine_types = sorted(load_wine_features()['wine_type'])
    cleaned = load_training_data()

    print('Benchmark: 180 sommelier pairings (3 per dish, 60 dishes), 26 wines per dish')
    print()
    print(f"{'':<58}{'in top 3':>8}{'dishes':>11}{'avg rank':>9}"
          f"{'unseen:':>10}{'unseen:':>10}")
    print(f"{'':<58}{'':>8}{'with hit':>11}{'(1-26)':>9}{'top 3':>10}{'avg rank':>10}")
    print_results('Random guessing', random_guessing())

    # 1. the three feature sets (variant B: up to two food categories per dish)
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

    # 2. variant A instead of B: only one food category per dish
    scores_a = score_all_dishes(final_model, FINAL_FEATURE_SET, all_wine_types,
                                use_second_category=False)
    all_results['variant_a'] = compare_with_sommeliers(scores_a)
    print_results('final model, variant A (only 1 food category per dish)', all_results['variant_a'])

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
    final_scores[['dish_id', 'dish', 'wine_type', 'score']].sort_values(
        ['dish_id', 'score'], ascending=[True, False]).to_csv(
        os.path.join(ML_FOLDER, 'ml_scores.csv'), index=False)
    print('Saved', len(final_scores), 'scores (60 dishes x 26 wines) to ml/ml_scores.csv')


if __name__ == '__main__':
    main()
