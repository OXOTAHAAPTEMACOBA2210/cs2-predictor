# Faceit CS2 Predictor — ML-модель прогнозирования исходов матчей CS2 на FACEIT

Курсовой проект: **«Разработка и сравнительный анализ ансамблевых моделей машинного обучения для прогнозирования результатов киберспортивных матчей на платформе FACEIT»**  
Автор: Кузьменко В.А., 3 курс, гр. ДЭ 21-24 (РГАУ-МСХА им. К.А. Тимирязева).

---

## Где находится модель машинного обучения

Все артефакты обученной модели, код обучения и графики расположены в репозитории:

* **Обученная модель CatBoost (бинарный формат `.cbm`):** [`models/catboost_faceit.cbm`](models/catboost_faceit.cbm)
* **Обученная модель CatBoost (JSON-формат деревьев для Python/JS):** [`models/catboost_faceit.json`](models/catboost_faceit.json) и [`chrome_extension/model.json`](chrome_extension/model.json)
* **Полный пайплайн обучения и сравнения 3 моделей (EDA → обучение → метрики → графики → экспорт модели):** [`src/pipeline.py`](src/pipeline.py)
* **Генерация и подготовка датасета (25 000 матчей, 10 карт CS2):** [`src/dataset_generator.py`](src/dataset_generator.py), [`data/faceit_matches.csv`](data/faceit_matches.csv)
* **Jupyter Notebook с кодом исследования:** [`notebooks/faceit_coursework.ipynb`](notebooks/faceit_coursework.ipynb)
* **Веб-приложение (Streamlit) с загрузкой модели:** [`app.py`](app.py)
* **Chrome-расширение (Manifest V3, автономный client-side инференс `model.json`):** [`chrome_extension/`](chrome_extension/)

---

## Результаты сравнения моделей (Test set, 20%)

Данные из [`data/metrics_summary.json`](data/metrics_summary.json):

| Модель | ROC-AUC | Accuracy | Precision | Recall | F1-Score | Log-Loss |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Логистическая регрессия | 0.7372 | 0.6713 | 0.6687 | 0.7029 | 0.6854 | 0.6017 |
| Случайный лес (Random Forest) | 0.7335 | 0.6693 | 0.6709 | 0.6885 | 0.6796 | 0.6079 |
| **CatBoost Classifier** | **0.7407** | **0.6760** | **0.6735** | **0.7062** | **0.6895** | **0.6002** |

### Визуализация качества и важности признаков

![ROC-кривые моделей](figures/roc_curves.png)
![Топ-12 признаков CatBoost](figures/feature_importance.png)
![Матрицы ошибок](figures/confusion_matrices.png)

---

## Быстрый запуск и загрузка модели

### Установка зависимостей
```bash
pip install -r requirements.txt
```

### Повторное обучение и сохранение модели
```bash
python src/pipeline.py
```

### Загрузка готовой модели CatBoost в Python
```python
from catboost import CatBoostClassifier

model = CatBoostClassifier()
model.load_model("models/catboost_faceit.cbm")
# или из JSON:
# model.load_model("models/catboost_faceit.json", format="json")
```

### Запуск веб-интерфейса Streamlit
```bash
streamlit run app.py
```
