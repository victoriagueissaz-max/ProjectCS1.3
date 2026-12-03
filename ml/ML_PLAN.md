# ML-Plan Wine & Dine: predict_match_score

Stand: 26.11.2026. Diese Datei gehört in den Ordner `ml/` des Repos `ProjectCS1.3`.

## Arbeitsweise für Claude
- Ich (Christina) baue den ML-Teil und muss ihn in einer mündlichen Präsentation mit Q&A erklären können.
- Gehe Schritt für Schritt vor. Erkläre jeden Schritt in einfachen Worten, bevor du Code schreibst oder ausführst.
- Nutze das Vokabular aus meinem Kurs: instance, label, feature, generalization, train/test split.
- Schreibe kurze, kommentierte Skripte im Stil von `streamlit_app.py` (einfache Kommentare, Docstrings).
- Ändere `streamlit_app.py` nicht. Der ganze ML-Code liegt im Ordner `ml/`.
- Nach jedem Schritt: zwei, drei Sätze für die Präsentation und mögliche Fragen aus dem Q&A.

## Auftrag (Feedback Übungsleiter)
- `predict_match_score(wine_type, dish)` in `streamlit_app.py` ist ein Platzhalter mit festen Regeln. Er wird durch ein selbst trainiertes Modell ersetzt.
- Modell: scikit-learn Logistic Regression, trainiert auf dem Kaggle-Dataset `wine_food_pairings.csv` (liegt im Repo-Hauptordner).
- Training in einem separaten Skript (`ml/train_model.py`), nicht in der App. Die App liest nur das Resultat und trainiert beim Start nichts.
- Features aus dem Dataset holen und mit KI ergänzen (z. B. Säure, Tannin, Süsse, Körper pro Weinsorte). Die KI-Vorschläge prüfe ich selbst.
- Die Sommelier-Pairings in `pairings.csv` (3 pro Gericht, 60 Gerichte) sind der Benchmark (ground truth).
- Training auf dem Mac. Eine GPU ist nicht nötig.

## Daten im Repo
- `wine_food_pairings.csv`: Kaggle, 34'933 Zeilen. Spalten: wine_type, wine_category, food_item, food_category, cuisine, pairing_quality (1–5), quality_label, description.
  Viele Zeilen sind künstlich. Entfernen: description = "Heuristic pairing assessment.", "Deliberately bad pairing example for contrast.", "Idealized perfect pairing example for contrast." Danach bleiben 10'603 Zeilen.
  Einige Weinnamen weichen von unseren ab (siehe `KAGGLE_NAME_FIXES` in `streamlit_app.py`, z. B. 'Provence Rosé' → 'Rosé', 'Champagne' → 'Champagne Blend').
- `pairings.csv`: dish_id, wine_type, score (1–100), why. Die Sommelier-Pairings, unser Benchmark.
- `dishes.csv`: die 60 Gerichte (dish_id, dish, course, diet, ingredients, …).
- `wine_styles.csv`: die 26 Weinsorten der App mit color, body (1–3), taste.

## ML-Vokabular angewendet
- Instance: eine Zeile im Kaggle-Dataset (Weinsorte + Food-Kategorie + Bewertung)
- Label: gutes Pairing ja/nein (pairing_quality 4 oder 5 = ja). Anteil «gut»: 35 %
- Features: Weinsorte, Farbe, Körper, Säure, Tannin, Süsse; Food-Kategorie (12 Kategorien: Red Meat, Seafood, Creamy, Spicy, Dessert, Poultry, Pork, Acidic, Cheese, Vegetarian, Salty Snack, Smoky BBQ); Kombination Wein × Essen
- Score für die App: Wahrscheinlichkeit aus `predict_proba` × 100 = Match-Score 1–100

## Vorabtest (80/20-Split, bereinigte Daten)
> ⚠️ Nicht überprüft (27.11.2026): Für diese Zahlen gab es keinen Code im Repo, die Quelle ist unklar. Sie werden in der Präsentation nicht verwendet und in Schritt 4 mit eigenem Code neu berechnet. Überprüft ist bisher nur die Baseline: 6'862 von 10'603 Zeilen sind «nicht gut» (65 %).
> ✅ Nachgerechnet (04.12.2026, `train_model.py`): 69.5 % / 81.3 % Accuracy, AUC 0.795 / 0.846, Baseline 64.7 %. Für die Präsentation gelten diese Zahlen (siehe `RESULTS.md`).

- Nur einzelne Features: 71 % Accuracy, AUC 0.79
- Mit Kombinations-Feature (Weinsorte × Food-Kategorie): 81 % Accuracy, AUC 0.84
- Baseline «immer schlecht raten»: 65 %
- Grund für das Kombinations-Feature: Logistic Regression ist linear und kann Wechselwirkungen (Tannin passt zu Red Meat, nicht zu Seafood) sonst nicht lernen.

## Schritte
Stand 04.12.2026: Schritte 1–6 und 8 sind umgesetzt, Ergebnisse in `ml/RESULTS.md`. Offen: Prüfung von `dish_categories.csv` (14 Gerichte mit CHECK) und Schritt 7 (Einbau, Julia und Victoria).

1. Daten verstehen: `ml/01_explore_data.py`
2. Features mit KI erstellen und prüfen: `ml/wine_features.csv` (Säure, Tannin, Süsse, Körper pro Weinsorte) und `ml/dish_categories.csv` (Food-Kategorie für jedes der 60 Gerichte)
   - Befund 27.11. (`01_explore_data.py`, Abschnitt 3): Nach der Bereinigung bleiben nur 8 Food-Kategorien (Acidic, Red Meat, Seafood, Dessert, Creamy, Poultry, Pork, Spicy). Spicy hat nur 98 Zeilen. Cheese, Vegetarian, Salty Snack und Smoky BBQ fehlen ganz. Die Gerichte dürfen nur diesen 8 Kategorien zugeordnet werden.
   - Entscheid 27.11.: Variante B, also bis zu zwei Food-Kategorien pro Gericht; der Score ist der Durchschnitt beider Vorhersagen. Grund: Mit nur einer Kategorie hätten alle Gerichte einer Kategorie identische Scores. In Schritt 5 vergleichen wir B mit A (eine Kategorie).
3. Label festlegen (4–5 = gut)
4. Trainieren mit Train/Test-Split, Kennzahlen (Accuracy, Confusion Matrix, Vergleich mit Baseline)
5. Benchmark gegen Sommeliers: wie oft ist der Sommelier-Wein in den Top 3 des Modells? Vergleich mit den alten Regeln und mit Zufall
   - Befund 04.12.: Ein Vergleich mit den alten Regeln ist zirkulär (sie verwenden `pairings.csv` direkt), darum nur Vergleich mit Zufall und zwischen den Modellen.
6. Speichern: `ml/pairing_model.joblib` und `ml/ml_scores.csv` (Score pro Gericht × Weinsorte)
7. Einbau: `predict_match_score()` liest `ml_scores.csv` (machen Julia und Victoria)
8. Visualisierung (Confusion Matrix, Treffer gegen Sommeliers, Feature-Gewichte) und Eintrag in `AI_USE_LOG.md`

## Git
Ich arbeite im Branch `ml-model`, nur im Ordner `ml/`.
