# ML-Teil Wine & Dine: Ergebnisse und offene Fragen

Stand: 04.12.2026, Branch `ml-model`. Alle Zahlen stammen aus den Skripten in `ml/` und lassen sich reproduzieren.

```
python3 ml/01_explore_data.py   # Schritt 1: Daten verstehen
python3 ml/train_model.py       # Schritte 3-4: Label, Train/Test-Split, Training -> pairing_model.joblib
python3 ml/benchmark.py         # Schritte 5-6: Vergleich mit Sommeliers -> ml_scores.csv
python3 ml/make_charts.py       # Schritt 8: Grafiken -> ml/charts/
```

## Ziel
`predict_match_score(wine_type, dish)` in der App ist ein Platzhalter mit festen Regeln. Er soll durch eine selbst trainierte **Logistic Regression** ersetzt werden. Das Modell schätzt die Wahrscheinlichkeit, dass ein Pairing «gut» ist, und × 100 ergibt das den Match-Score (1–100).

## 1. Daten
- **Trainingsdaten:** Kaggle `wine_food_pairings.csv`, 34'933 Zeilen. Laut Autorin **synthetisch**, erzeugt von einer «rule-based AI knowledge engine».
- **70 % der Zeilen sind Platzhalter** und wurden entfernt: «Heuristic…» hat zufällige Noten (2/3/4 je ein Drittel), «Deliberately bad…» hat immer 1, «Idealized perfect…» immer 5. Es bleiben **10'603 instances**.
- Nach der Bereinigung gibt es nur noch **8 von 12 Food-Kategorien**. Cheese, Vegetarian, Salty Snack und Smoky BBQ kamen nur in den Platzhaltern vor. Spicy hat nur 98 Zeilen.
- **Label:** gutes Pairing = Note 4 oder 5. Das trifft auf **35.3 %** zu, also liegt die **Baseline** «immer ‹nicht gut›» bei **64.7 %** Accuracy.
- **Benchmark (ground truth):** `pairings.csv`, 3 Sommelier-Weine für jedes der 60 Gerichte (180 Pairings).

## 2. Features
- **Wein** (`wine_features.csv`, 33 Sorten): body, acidity, tannin, sweetness (je 1–3), sparkling (0/1), red (0/1). Die KI hat die Werte vorgeschlagen, sie wurden mit **Wine Folly** überprüft. 28 Werte bei 21 Weinen mussten korrigiert werden (Details in `AI_USE_LOG.md`, Entry 38).
- **Gericht** (`dish_categories.csv`): 1–2 der 8 Food-Kategorien pro Gericht (bei 2 Kategorien ist der Score der Durchschnitt). Wo Kaggle das Gericht kennt, wurde die Kaggle-Kategorie übernommen. Die KI hat die Zuordnung vorgeschlagen, wir haben sie gemeinsam geprüft. Geändert wurden 4 Gerichte: Fondue und Raclette + Acidic, Wiener Schnitzel Poultry + Acidic statt Pork, Pizza + Creamy.
- **Warum Geschmacks-features statt Weinnamen?** 4 unserer 26 Weine (Glera, Moscato, Pinot Grigio, Sparkling Blend) kommen in Kaggle nicht vor. Über die Geschmacks-features kann das Modell sie trotzdem bewerten (generalization).
- **Warum Kombinations-features (Geschmack × Food-Kategorie)?** Logistic Regression ist linear. Ohne Kombination kann sie nicht lernen, dass Tannin zu Red Meat passt, aber nicht zu Seafood.

## 3. Test-Set (80/20-Split, stratifiziert, random_state = 42)

| Features | Anzahl | Accuracy | AUC |
|---|---|---|---|
| Baseline «immer nicht gut» | – | 64.7 % | – |
| Weinname + Food-Kategorie | 41 | 69.5 % | 0.795 |
| Weinname + Food-Kategorie + Weinname × Food-Kategorie | 305 | **81.3 %** | 0.846 |
| **Geschmack + Food-Kategorie + Geschmack × Food-Kategorie (final)** | 62 | 79.1 % | **0.856** |

Confusion Matrix des finalen Modells (2'121 Test-instances): 1'068 richtig «nicht gut», 610 richtig «gut», 305 False Positives, 138 False Negatives → `charts/confusion_matrix.png`.

Die Feature-Gewichte sind weinfachlich plausibel: Am stärksten positiv ist *tannin × Red Meat*, am stärksten negativ *sweetness × Red Meat* → `charts/feature_weights.png`.

## 4. Benchmark gegen die Sommeliers
Für jedes Gericht ordnet das Modell die 26 Weine. Gezählt wird, wie viele der 180 Sommelier-Weine in den Top 3 des Modells landen.

| Modell | in Top 3 | Gerichte mit ≥ 1 Treffer | Ø Rang (1–26) | Ø Rang der 4 unbekannten Weine |
|---|---|---|---|---|
| Zufall (berechnet) | 11.5 % | 31.9 % | 13.5 | 13.5 |
| Weinname + Food-Kategorie | 5.0 % | 10.0 % | 13.7 | 13.5 |
| Weinname × Food-Kategorie | 17.8 % | 45.0 % | 11.0 | 15.5 |
| **Geschmack × Food-Kategorie (final)** | **20.0 %** | **46.7 %** | 10.3 | **9.1** |
| final, nur 1 Kategorie pro Gericht | 17.8 % | 46.7 % | 10.2 | 9.3 |
| final, trainiert **mit** den Platzhalter-Zeilen | 23.9 % | 53.3 % | 10.8 | 13.2 |

→ `charts/benchmark.png`

**Interpretation:**
- Das finale Modell trifft etwa **1.7-mal so oft wie Zufall**, ist aber weit von den Sommeliers entfernt.
- Die **höchste Test-Accuracy ist nicht das beste Modell**: Weinname × Food-Kategorie hat 81.3 % Accuracy, ist im Benchmark aber schlechter und kann die 4 unbekannten Weine nicht bewerten (Ø Rang 15.5, schlechter als Zufall).
- 2 Kategorien pro Gericht ergeben mehr Top-3-Treffer als 1 Kategorie (20.0 % gegen 17.8 %), der Ø Rang ist praktisch gleich (10.3 gegen 10.2).
- **Desserts: 0 von 30 Sommelier-Weinen in den Top 3** (Vorspeisen 13 von 54, Hauptgänge 23 von 96). Port und Moscato landen ganz unten. Ohne die Desserts, bei denen die synthetischen Daten nachweislich falsch sind (Port gilt dort als schlecht), sind es **24.0 %** (36 von 150). Das Modell trifft dabei nicht mehr, es fallen nur die 30 Dessert-Pairings ohne Treffer weg. Die Hauptzahl bleibt deshalb 20.0 % über alle Gerichte.
- Mit 60 Gerichten gibt es nur **17 verschiedene Ranglisten**, weil Gerichte mit denselben Kategorien identische Scores bekommen.

## 5. Grenzen (ehrlich)
1. **Die Trainingsdaten sind synthetisch und die Regeln grob.** Bei «Acidic» bewertet der Generator alle Weine gleich (~65 % gut), ausser vier «säurearmen» (0 %). Darum empfiehlt das Modell zu Caprese Rotweine.
2. **Dessert:** Nur 7 Weine haben Dessert-Zeilen. Port ist dort immer «nicht gut», obwohl Wine Folly und die Sommeliers das Gegenteil sagen. Für Moscato (leicht und süss) gibt es kein ähnliches Beispiel.
3. Die **Food-Kategorien** sind grob, und 14 Gerichte passen schlecht in die 8 verbleibenden Kategorien (Käse, vegetarisch).
4. **Der Benchmark ist klein** (180 Pairings). Unterschiede von wenigen Prozentpunkten sind wenige Treffer (z. B. 20.0 % = 36 Treffer, 23.9 % = 43 Treffer).
5. Die **alten Regeln** der App kann man nicht mit dem Benchmark vergleichen: Sie verwenden die Sommelier-Tabelle direkt und hätten automatisch 100 %.

## 6. Fragen an den Professor
1. **Platzhalter-Zeilen:** Mit ihnen ist der Benchmark bei «Top 3» besser (23.9 % gegen 20.0 %), aber der Ø Rang ist schlechter (10.8 gegen 10.3). Ist das Entfernen trotzdem richtig? Wie entscheidet man das bei so kleinen Unterschieden?
2. **Dessert-Problem:** Dürfen wir die Trainingsdaten korrigieren oder ergänzen (z. B. Port + Dessert)? Oder ist das ein Eingriff in die Daten, den man vermeiden sollte?
3. **Auswahl des Modells:** Ist es richtig, das finale Modell nach dem Benchmark zu wählen (Geschmack × Food) und nicht nach der Test-Accuracy (Weinname × Food)? Besteht dabei die Gefahr, auf den Benchmark zu «overfitten»?
4. **Skala:** Ist es in Ordnung, die features 1–3 als Zahlen zu behandeln (ordinal als numerisch)?
5. **Score:** Die Wahrscheinlichkeiten liegen zwischen 1 und 83. Sollen wir sie für die App umskalieren (z. B. bester Wein pro Gericht = 100) oder die Wahrscheinlichkeit direkt zeigen?

## Dateien
| Datei | Inhalt |
|---|---|
| `01_explore_data.py` | Schritt 1: Daten verstehen |
| `wine_features.csv` | Geschmacks-features der 33 Weine, mit Quelle pro Wein |
| `dish_categories.csv` | Food-Kategorien der 60 Gerichte (gemeinsam geprüft) |
| `train_model.py` | Label, Split, Vergleich von 3 Feature-Sets, speichert `pairing_model.joblib` |
| `benchmark.py` | Vergleich mit Sommeliers und Zufall, speichert `ml_scores.csv` und `benchmark_results.csv` |
| `make_charts.py` | 3 Grafiken in `charts/` |
| `ml_scores.csv` | Score für jedes Gericht × jeden Wein (1'560 Zeilen), für Schritt 7 (Einbau in die App) |
