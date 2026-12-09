"""Step 8 of the ML plan: charts for the presentation.

Creates three pictures in ml/charts/:
1. confusion_matrix.png  - where the final model is right and wrong on the test set
2. benchmark.png         - how often the sommelier wines are in the model's top 3
3. feature_weights.png   - which features push a pairing towards "good" or "not good"

Run train_model.py and benchmark.py first, then:  python3 ml/make_charts.py
"""

# AI-generated (Claude) - see AI_USE_LOG.md entry 39

import os

import joblib
import matplotlib.pyplot as plt
import pandas as pd

ML_FOLDER = os.path.dirname(os.path.abspath(__file__))
CHART_FOLDER = os.path.join(ML_FOLDER, 'charts')

# colours (one blue for magnitude, blue/red for positive/negative, grey for reference lines)
BLUE = '#257de0'
RED = '#ec4647'
GREY = '#666666'
TEXT = '#191919'
BLUES = ['#cce3fd', '#9dc8f7', '#6aabf1', '#338ced', '#2370cd', '#1757ac']


def style_axes(ax):
    """Thin, quiet axes: no top/right border, grey ticks.

    Input:
        ax: the matplotlib axes of a chart
    Output:
        nothing returned; changes the look of the axes
    """
    for side in ['top', 'right']:
        ax.spines[side].set_visible(False)
    for side in ['left', 'bottom']:
        ax.spines[side].set_color('#cccccc')
    ax.tick_params(colors=GREY)


def chart_confusion_matrix(saved):
    """Chart 1: the confusion matrix of the final model on the test set.

    Input:
        saved: the saved model and its test results (loaded from ml/pairing_model.joblib)
    Output:
        nothing returned; saves ml/charts/confusion_matrix.png
    """
    matrix = saved['test_result']['confusion_matrix']
    fig, ax = plt.subplots(figsize=(5.5, 4.5))
    ax.imshow(matrix, cmap=plt.matplotlib.colors.LinearSegmentedColormap.from_list('blues', BLUES))

    labels = ['not good', 'good']
    ax.set_xticks([0, 1], labels)
    ax.set_yticks([0, 1], labels)
    ax.set_xlabel('Prediction of the model', color=TEXT)
    ax.set_ylabel('Truth (label in the test set)', color=TEXT)
    # write the number into every cell (white text on dark cells, dark text on light cells)
    for row in range(2):
        for column in range(2):
            value = matrix[row, column]
            color = 'white' if value > matrix.max() / 2 else TEXT
            ax.text(column, row, str(value), ha='center', va='center', fontsize=16, color=color)
    accuracy = saved['test_result']['accuracy'] * 100
    ax.set_title(f'Confusion matrix of the final model\n'
                 f'test set: {matrix.sum()} instances, accuracy {accuracy:.1f} %', color=TEXT)
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_FOLDER, 'confusion_matrix.png'), dpi=150)
    plt.close(fig)


def chart_benchmark():
    """Chart 2: share of the 180 sommelier wines that are in the model's top 3.

    Input:
        none
    Output:
        nothing returned; reads ml/benchmark_results.csv and saves ml/charts/benchmark.png
    """
    results = pd.read_csv(os.path.join(ML_FOLDER, 'benchmark_results.csv'), index_col=0)
    names = {
        'names': 'Wine name + food category',
        'names_x_food': 'Wine name x food category',
        'taste_x_food': 'Taste x food category (final model)',
        'one_category': 'Final model, only 1 category per dish',
        'with_artificial_rows': 'Final model, trained with artificial rows',
    }
    values = results.loc[list(names), 'sommelier wines in top 3'] * 100
    random_value = results.loc['random', 'sommelier wines in top 3'] * 100

    fig, ax = plt.subplots(figsize=(8, 4))
    positions = range(len(values))[::-1]   # first model at the top
    ax.barh(list(positions), values, color=BLUE, height=0.7)
    for position, value in zip(positions, values):
        ax.text(value + 0.5, position, f'{value:.1f} %', va='center', color=TEXT)
    ax.axvline(random_value, color=GREY, linestyle='--', linewidth=1.5,
               label=f'random guessing ({random_value:.1f} %)')
    ax.legend(loc='upper right', frameon=False, labelcolor=TEXT)
    ax.set_yticks(list(positions), list(names.values()))
    ax.set_xlabel('Sommelier wines in the model\'s top 3 (of 180)', color=TEXT)
    ax.set_xlim(0, max(values) * 1.25)
    ax.set_title('Benchmark against the 180 sommelier pairings', color=TEXT)
    style_axes(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_FOLDER, 'benchmark.png'), dpi=150)
    plt.close(fig)


def chart_feature_weights(saved):
    """Chart 3: the 8 strongest positive and the 8 strongest negative weights of the model.

    Input:
        saved: the saved model and the names of its features (from ml/pairing_model.joblib)
    Output:
        nothing returned; saves ml/charts/feature_weights.png
    """
    weights = pd.Series(saved['model'].coef_[0], index=saved['columns']).sort_values()
    strongest = pd.concat([weights.head(8), weights.tail(8)])

    fig, ax = plt.subplots(figsize=(8, 6))
    colors = [BLUE if weight > 0 else RED for weight in strongest]
    ax.barh(range(len(strongest)), strongest, color=colors, height=0.7)
    ax.axvline(0, color=GREY, linewidth=1)
    ax.set_yticks(range(len(strongest)), strongest.index)
    ax.set_xlabel('Weight in the logistic regression\n'
                  '(blue: pushes towards "good pairing", red: towards "not good")', color=TEXT)
    ax.set_title('Feature weights of the final model (8 strongest in each direction)', color=TEXT)
    style_axes(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_FOLDER, 'feature_weights.png'), dpi=150)
    plt.close(fig)


def main():
    """Make the three charts.

    Input:
        none
    Output:
        nothing returned; saves three PNG files in ml/charts/
    """
    os.makedirs(CHART_FOLDER, exist_ok=True)
    saved = joblib.load(os.path.join(ML_FOLDER, 'pairing_model.joblib'))
    chart_confusion_matrix(saved)
    chart_benchmark()
    chart_feature_weights(saved)
    print('Saved 3 charts to ml/charts/')


if __name__ == '__main__':
    main()
