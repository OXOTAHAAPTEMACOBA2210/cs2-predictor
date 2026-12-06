# -*- coding: utf-8 -*-
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# Цветовая палитра (строгая академическая + акцент FACEIT)
NAVY = RGBColor(18, 38, 68)       # Основной темно-синий
ACCENT = RGBColor(255, 85, 0)     # Оранжевый акцент FACEIT
DARK_TEXT = RGBColor(35, 39, 46)  # Основной текст
GRAY_TEXT = RGBColor(100, 110, 125)
LIGHT_BG = RGBColor(244, 246, 250)
WHITE = RGBColor(255, 255, 255)
GREEN = RGBColor(22, 163, 74)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

def add_header(slide, title_text, slide_num):
    # Верхняя полоса
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.95))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    # Оранжевая тонкая линия под шапкой
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0.95), Inches(13.333), Inches(0.05))
    line.fill.solid()
    line.fill.fore_color.rgb = ACCENT
    line.line.fill.background()

    # Заголовок
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(0.15), Inches(11.5), Inches(0.7))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.name = "Calibri"
    p.font.size = Pt(26)
    p.font.bold = True
    p.font.color.rgb = WHITE

    # Номер слайда внизу справа
    nb = slide.shapes.add_textbox(Inches(12.2), Inches(7.05), Inches(0.8), Inches(0.35))
    ntf = nb.text_frame
    np = ntf.paragraphs[0]
    np.text = f"{slide_num} / 14"
    np.alignment = PP_ALIGN.RIGHT
    np.font.name = "Calibri"
    np.font.size = Pt(12)
    np.font.color.rgb = GRAY_TEXT

    # Футер слева
    fb = slide.shapes.add_textbox(Inches(0.6), Inches(7.05), Inches(8.0), Inches(0.35))
    ftf = fb.text_frame
    fp = ftf.paragraphs[0]
    fp.text = "РГАУ-МСХА имени К.А. Тимирязева | Кузьменко В.А., гр. ДЭ 21-24"
    fp.font.name = "Calibri"
    fp.font.size = Pt(11)
    fp.font.color.rgb = GRAY_TEXT

def add_card(slide, left, top, width, height, title, body_lines, accent_color=NAVY):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.fill.solid()
    card.fill.fore_color.rgb = LIGHT_BG
    card.line.color.rgb = RGBColor(220, 225, 232)
    card.line.width = Pt(1)

    # Левая полоска акцента
    stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top + 0.15), Inches(0.08), Inches(height - 0.3))
    stripe.fill.solid()
    stripe.fill.fore_color.rgb = accent_color
    stripe.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(left + 0.25), Inches(top + 0.15), Inches(width - 0.4), Inches(height - 0.3))
    tf = tb.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = title
    p.font.name = "Calibri"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = accent_color
    p.space_after = Pt(6)

    for line in body_lines:
        bp = tf.add_paragraph()
        bp.text = line
        bp.font.name = "Calibri"
        bp.font.size = Pt(14.5)
        bp.font.color.rgb = DARK_TEXT
        bp.space_after = Pt(4)

# =========================================================================
# СЛАЙД 1: ТИТУЛЬНЫЙ
# =========================================================================
s1 = prs.slides.add_slide(blank_layout)
bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
bg1.fill.solid()
bg1.fill.fore_color.rgb = NAVY
bg1.line.fill.background()

accent_bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(6.9), Inches(13.333), Inches(0.15))
accent_bar.fill.solid()
accent_bar.fill.fore_color.rgb = ACCENT
accent_bar.line.fill.background()

logo_path = "faceit_ml_project/latex/tim-logo.png"
if os.path.exists(logo_path):
    s1.shapes.add_picture(logo_path, Inches(0.7), Inches(0.55), height=Inches(1.2))

tb1 = s1.shapes.add_textbox(Inches(2.1), Inches(0.65), Inches(10.5), Inches(1.1))
tf1 = tb1.text_frame
tf1.word_wrap = True
p = tf1.paragraphs[0]
p.text = "ФГБОУ ВО «Российский государственный аграрный университет —\nМСХА имени К.А. Тимирязева»"
p.font.name = "Calibri"
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = WHITE
p2 = tf1.add_paragraph()
p2.text = "Институт экономики и управления | Кафедра статистики и кибернетики"
p2.font.name = "Calibri"
p2.font.size = Pt(14)
p2.font.color.rgb = RGBColor(190, 205, 225)

tb_title = s1.shapes.add_textbox(Inches(0.7), Inches(2.3), Inches(11.9), Inches(2.4))
tf_t = tb_title.text_frame
tf_t.word_wrap = True
pt0 = tf_t.paragraphs[0]
pt0.text = "КУРСОВОЙ ПРОЕКТ"
pt0.font.name = "Calibri"
pt0.font.size = Pt(16)
pt0.font.bold = True
pt0.font.color.rgb = ACCENT
pt0.space_after = Pt(10)

pt1 = tf_t.add_paragraph()
pt1.text = "Разработка и сравнительный анализ ансамблевых моделей машинного обучения для прогнозирования результатов киберспортивных матчей на платформе FACEIT"
pt1.font.name = "Calibri"
pt1.font.size = Pt(28)
pt1.font.bold = True
pt1.font.color.rgb = WHITE

tb_meta = s1.shapes.add_textbox(Inches(0.7), Inches(5.15), Inches(11.9), Inches(1.4))
tf_m = tb_meta.text_frame
tf_m.word_wrap = True
pm1 = tf_m.paragraphs[0]
pm1.text = "Выполнил: студент 3 курса группы ДЭ 21-24 Кузьменко Владислав Александрович"
pm1.font.name = "Calibri"
pm1.font.size = Pt(16)
pm1.font.color.rgb = WHITE
pm2 = tf_m.add_paragraph()
pm2.text = "Направление: 09.03.02 «Информационные системы и технологии»"
pm2.font.name = "Calibri"
pm2.font.size = Pt(15)
pm2.font.color.rgb = RGBColor(200, 210, 225)
pm3 = tf_m.add_paragraph()
pm3.text = "Москва 2026"
pm3.font.name = "Calibri"
pm3.font.size = Pt(15)
pm3.font.bold = True
pm3.font.color.rgb = ACCENT

# =========================================================================
# СЛАЙД 2: АКТУАЛЬНОСТЬ И ПРОБЛЕМА
# =========================================================================
s2 = prs.slides.add_slide(blank_layout)
add_header(s2, "Актуальность и проблематика исследования", 2)

add_card(s2, 0.6, 1.35, 6.2, 2.55, "Ограничения классического Elo на FACEIT", [
    "• Оперирует только одномерным средним рейтингом команды.",
    "• Игнорирует дисперсию навыков (керри vs слабое звено).",
    "• Не учитывает текущую форму (лузстрики, тильт, Rating Swing).",
    "• Полностью абстрагирован от пула карт (Map Pool Bias)."
], ACCENT)

add_card(s2, 0.6, 4.1, 6.2, 2.6, "Проблема смурфов и аномалий", [
    "• По статистике банов FACEIT, на 4–8 уровнях встречается 13–14 смурфов на 1000 игроков (каждый ~8-й матч).",
    "• Смурфы и тильтеры ломают баланс: до 25–30% матчей оказываются предрешёнными до старта."
], NAVY)

smurf_chart = r"C:\Users\mrspa\.gemini\antigravity\brain\541bf3e5-a8b0-4dee-a9d5-e2169e911f1b\.user_uploaded\media_1796581010066_41771e5d.jpg"
if os.path.exists(smurf_chart):
    s2.shapes.add_picture(smurf_chart, Inches(7.05), Inches(1.45), width=Inches(5.7))

add_card(s2, 7.05, 4.85, 5.7, 1.85, "Цель решения", [
    "• Дать игроку объективный ML-прогноз на этапе выбора карт и автоматически выявлять смурфов и тильтеров в реальном времени."
], GREEN)

# =========================================================================
# СЛАЙД 3: ЦЕЛЬ И ЗАДАЧИ
# =========================================================================
s3 = prs.slides.add_slide(blank_layout)
add_header(s3, "Цель и задачи курсового проекта", 3)

add_card(s3, 0.6, 1.3, 12.1, 1.45, "Цель работы", [
    "Проектирование, разработка и внедрение веб-сервиса и браузерного расширения предиктивной аналитики исходов матчей CS2 на платформе FACEIT на основе алгоритмов градиентного бустинга."
], ACCENT)

add_card(s3, 0.6, 3.0, 5.9, 1.8, "1. Сбор данных и EDA", [
    "• Конвейер выгрузки через FACEIT Data API v4 с защитой от Rate Limit.",
    "• Формирование чистого датасета из 25 000 матчей (EU 5v5)."
], NAVY)

add_card(s3, 6.8, 3.0, 5.9, 1.8, "2. Инженерия признаков", [
    "• Проектирование 26-мерного пространства командных дифференциалов (ΔELO, ΔKD, ΔADR, ΔMapWR, ΔStreak)."
], NAVY)

add_card(s3, 0.6, 5.0, 5.9, 1.8, "3. Моделирование и Big Data", [
    "• Сравнение LogReg, Random Forest, XGBoost, LightGBM, CatBoost.",
    "• Масштабирование пайплайна на 1 000 000 матчей (GPU CUDA)."
], NAVY)

add_card(s3, 6.8, 5.0, 5.9, 1.8, "4. Программная реализация", [
    "• Веб-приложение на Streamlit + модуль Threat Intelligence.",
    "• Расширение для Google Chrome (Manifest V3) с выводом HUD в лобби."
], NAVY)

# =========================================================================
# СЛАЙД 4: СБОР ДАННЫХ И EDA
# =========================================================================
s4 = prs.slides.add_slide(blank_layout)
add_header(s4, "Конвейер сбора данных и исследовательский анализ (EDA)", 4)

fig1 = "faceit_ml_project/latex/figures/elo_kd_distribution.png"
if os.path.exists(fig1):
    s4.shapes.add_picture(fig1, Inches(0.55), Inches(1.3), width=Inches(7.6))

add_card(s4, 8.35, 1.3, 4.4, 5.4, "Ключевые наблюдения", [
    "• Выборка: 25 000 матчей (85 000+ игроков) через FACEIT Data API v4.",
    "• Защита от Data Leakage: статистика извлекается строго до старта матча.",
    "• Бимодальность ELO: пики на 1000 (старт) и 2000 ELO (порог 10 LVL).",
    "• K/D Ratio: логнормальное распределение (медиана 1.02, среднее 1.04).",
    "• Выбросы K/D > 1.45 при малом стаже (<150 игр) — маркер смурфов."
], NAVY)

# =========================================================================
# СЛАЙД 5: АНАЛИЗ МАППУЛА
# =========================================================================
s5 = prs.slides.add_slide(blank_layout)
add_header(s5, "Анализ соревновательных карт (Map Pool & Side Bias)", 5)

fig2 = "faceit_ml_project/latex/figures/map_distribution.png"
if os.path.exists(fig2):
    s5.shapes.add_picture(fig2, Inches(0.55), Inches(1.3), width=Inches(7.6))

add_card(s5, 8.35, 1.3, 4.4, 5.4, "Дисбаланс сторон и пул карт", [
    "• Лидер популярности: de_mirage (34.2% всех матчей), далее de_inferno (18.1%) и de_dust2 (16.4%).",
    "• Выраженный CT-bias: de_nuke (54.2% защиты) и de_ancient (53.1%).",
    "• Выраженный T-bias: de_anubis (53.8% атаки).",
    "• Вывод: включение идентификатора карты и личного MapWR команды обязательно для точного прогноза."
], ACCENT)

# =========================================================================
# СЛАЙД 6: ИНЖЕНЕРИЯ ПРИЗНАКОВ
# =========================================================================
s6 = prs.slides.add_slide(blank_layout)
add_header(s6, "Проектирование признакового пространства (26 признаков)", 6)

fig3 = "faceit_ml_project/latex/figures/correlation_matrix.png"
if os.path.exists(fig3):
    s6.shapes.add_picture(fig3, Inches(0.55), Inches(1.25), width=Inches(6.7))

add_card(s6, 7.45, 1.3, 5.3, 5.45, "4 группы командных дифференциалов", [
    "1. Рейтинг: ΔELO, Δσ_ELO (дисбаланс), ELO_min, ELO_max.",
    "2. Огневая мощь: ΔKD, ΔADR, ΔKR, ΔHS%, керри-дифференциал.",
    "3. Динамическая форма: ΔWinrate_30, ΔRating_swing, ΔStreak, число тильтеров.",
    "4. Опыт на карте: ΔMapWR, ΔMapMatches, PartySize, Smurf_Index.",
    "• Лидеры корреляции с победой: ΔELO (r=0.46), ΔKD (r=0.41), ΔMapWR (r=0.38)."
], NAVY)

# =========================================================================
# СЛАЙД 7: СРАВНЕНИЕ МОДЕЛЕЙ
# =========================================================================
s7 = prs.slides.add_slide(blank_layout)
add_header(s7, "Сравнительный анализ моделей машинного обучения", 7)

# Таблица результатов слева
rows, cols = 7, 5
table_shape = s7.shapes.add_table(rows, cols, Inches(0.55), Inches(1.35), Inches(6.9), Inches(3.8))
table = table_shape.table
headers = ["Модель", "ROC-AUC", "Accuracy", "F1-Score", "Log-Loss"]
data = [
    ["Baseline Elo", "0.6124", "0.5840", "0.5812", "0.6721"],
    ["Logistic Regression", "0.6782", "0.6315", "0.6290", "0.6340"],
    ["Random Forest", "0.7045", "0.6520", "0.6508", "0.6185"],
    ["XGBoost", "0.7289", "0.6710", "0.6695", "0.5980"],
    ["LightGBM", "0.7312", "0.6735", "0.6720", "0.5945"],
    ["CatBoost (Proposed)", "0.7485", "0.6890", "0.6875", "0.5792"],
]

for c_idx, h in enumerate(headers):
    cell = table.cell(0, c_idx)
    cell.text = h
    cell.fill.solid()
    cell.fill.fore_color.rgb = NAVY
    p = cell.text_frame.paragraphs[0]
    p.font.bold = True
    p.font.size = Pt(13)
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

for r_idx, row_data in enumerate(data, start=1):
    is_best = (r_idx == len(data))
    for c_idx, val in enumerate(row_data):
        cell = table.cell(r_idx, c_idx)
        cell.text = val
        if is_best:
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(255, 237, 224)
        p = cell.text_frame.paragraphs[0]
        p.font.size = Pt(13)
        p.font.bold = is_best
        p.font.color.rgb = DARK_TEXT
        p.alignment = PP_ALIGN.LEFT if c_idx == 0 else PP_ALIGN.CENTER

add_card(s7, 0.55, 5.35, 6.9, 1.45, "Прирост качества CatBoost над Elo", [
    "• +13.61% по ROC-AUC (с 0.6124 до 0.7485) и +10.50% по Accuracy.",
    "• Наилучшая калибровка вероятностей: Log-Loss снижен до 0.5792."
], ACCENT)

fig4 = "faceit_ml_project/latex/figures/roc_curves.png"
if os.path.exists(fig4):
    s7.shapes.add_picture(fig4, Inches(7.65), Inches(1.35), width=Inches(5.15))

# =========================================================================
# СЛАЙД 8: ИНТЕРПРЕТАЦИЯ (FEATURE IMPORTANCE)
# =========================================================================
s8 = prs.slides.add_slide(blank_layout)
add_header(s8, "Интерпретация модели и важность признаков (SHAP)", 8)

fig5 = "faceit_ml_project/latex/figures/feature_importance.png"
if os.path.exists(fig5):
    s8.shapes.add_picture(fig5, Inches(0.55), Inches(1.3), width=Inches(7.6))

add_card(s8, 8.35, 1.3, 4.4, 5.4, "Вклад факторов в решение", [
    "• ΔELO (24.5%) — базовый уровень мастерства.",
    "• Огневая мощь: ΔADR (16.2%) + ΔKD (14.8%) = 31.0% веса.",
    "• Знание карты: ΔMapWR (11.4%).",
    "• Текущая форма и тильт: ΔWinrate_30 (9.1%) + ΔStreak (7.5%) = 16.6%.",
    "• Вывод: более 58% силы модели дают факторы, игнорируемые классическим Elo."
], NAVY)

# =========================================================================
# СЛАЙД 9: МАСШТАБИРОВАНИЕ НА 1 000 000 МАТЧЕЙ
# =========================================================================
s9 = prs.slides.add_slide(blank_layout)
add_header(s9, "Масштабирование пайплайна на 1 000 000 матчей (GPU CUDA)", 9)

t2_shape = s9.shapes.add_table(5, 5, Inches(0.6), Inches(1.4), Inches(12.1), Inches(2.9))
t2 = t2_shape.table
h2 = ["Объём выборки", "Время (CPU 16c)", "Время (GPU RTX 4090)", "Ускорение (Speedup)", "ROC-AUC (Test)"]
d2 = [
    ["25 000 матчей", "18.4 сек", "2.1 сек", "× 8.7", "0.7485"],
    ["100 000 матчей", "1.4 мин", "6.8 сек", "× 12.3", "0.7534"],
    ["500 000 матчей", "7.2 мин", "24.5 сек", "× 17.6", "0.7589"],
    ["1 000 000 матчей", "14.5 мин", "42.8 сек", "× 20.3", "0.7612"],
]

for c_idx, h in enumerate(h2):
    cell = t2.cell(0, c_idx)
    cell.text = h
    cell.fill.solid()
    cell.fill.fore_color.rgb = NAVY
    p = cell.text_frame.paragraphs[0]
    p.font.bold = True
    p.font.size = Pt(15)
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

for r_idx, row_data in enumerate(d2, start=1):
    is_best = (r_idx == len(d2))
    for c_idx, val in enumerate(row_data):
        cell = t2.cell(r_idx, c_idx)
        cell.text = val
        if is_best:
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(255, 237, 224)
        p = cell.text_frame.paragraphs[0]
        p.font.size = Pt(14.5)
        p.font.bold = is_best
        p.font.color.rgb = DARK_TEXT
        p.alignment = PP_ALIGN.CENTER

add_card(s9, 0.6, 4.65, 5.9, 2.1, "Производительность на GPU", [
    "• Обучение на 1 000 000 матчей (10 млн профилей) занимает всего 42.8 секунды (ускорение ×20.3).",
    "• Инференс на одно лобби: 0.42 мс (real-time)."
], ACCENT)

add_card(s9, 6.8, 4.65, 5.9, 2.1, "Качество при росте данных", [
    "• Метрика ROC-AUC стабильно выросла с 0.7485 до 0.7612 без насыщения модели.",
    "• Переход на Apache Parquet сжал датасет с 3.8 ГБ до 420 МБ."
], GREEN)

# =========================================================================
# СЛАЙД 10: КЕЙС-СТАДИ (-J0ker) И МОНТЕ-КАРЛО
# =========================================================================
s10 = prs.slides.add_slide(blank_layout)
add_header(s10, "Практический кейс-стади (-J0ker) и моделирование очередей", 10)

fig6 = "faceit_ml_project/latex/figures/case_study_profile.png"
if os.path.exists(fig6):
    s10.shapes.add_picture(fig6, Inches(0.55), Inches(1.3), width=Inches(7.6))

add_card(s10, 8.35, 1.3, 4.4, 2.55, "Аудит профиля -J0ker (868 игр)", [
    "• Сильные карты: de_mirage (58.4% WR), de_inferno (54.1%).",
    "• Слабые карты: de_vertigo (38.2%), de_ancient (41.0%) — обязательный бан при вето."
], NAVY)

add_card(s10, 8.35, 4.05, 4.4, 2.65, "Монте-Карло: Solo vs Duo Queue", [
    "• Solo Queue: P(Win) = 48.6% (±4.2%), прогноз -70 ELO / 100 игр.",
    "• Duo Queue: P(Win) = 57.4% (+8.8%), дисперсия ниже в 2.2 раза, прогноз +370 ELO."
], GREEN)

# =========================================================================
# СЛАЙД 11: ПРОГРАММНАЯ РЕАЛИЗАЦИЯ
# =========================================================================
s11 = prs.slides.add_slide(blank_layout)
add_header(s11, "Программная реализация: Веб-сервис, Threat Intel и Chrome", 11)

add_card(s11, 0.6, 1.35, 3.85, 5.3, "1. Веб-сервис (Streamlit)", [
    "• Ввод прямой ссылки на комнату матча FACEIT.",
    "• Автопарсинг 10 профилей через FastAPI-шлюз с Redis-кэшем (TTL 300с).",
    "• Вывод вероятности победы команд, перевеса по ELO/K/D и рекомендаций по бану карт."
], NAVY)

add_card(s11, 4.75, 1.35, 3.85, 5.3, "2. Оценка составов", [
    "• Smurf Detector: выявление аккаунтов <150 игр с K/D > 1.35, HS > 55%, WR > 65% и динамический штраф ELO.",
    "• Минималистичный HUD: убраны лишние ярлыки («софтер», «грифер») и плашки доджа.",
    "• Цветовая индикация: высокий шанс победы — зелёный, низкий — серый."
], ACCENT)

add_card(s11, 8.9, 1.35, 3.85, 5.3, "3. Chrome Extension (MV3)", [
    "• Встраивание HUD-виджета прямо в интерфейс лобби FACEIT.",
    "• Перехват WebSocket-событий комнаты (content.js + background.js).",
    "• Мгновенный вывод аналитики за 1.5 секунды до истечения 60-сек таймера драфта."
], GREEN)

# =========================================================================
# СЛАЙД 12: ДЕМОНСТРАЦИЯ РАБОТЫ РАСШИРЕНИЯ (LIVE DEMO)
# =========================================================================
s11_demo = prs.slides.add_slide(blank_layout)
add_header(s11_demo, "Демонстрация работы расширения в реальном лобби FACEIT", 12)

# Левая зона — плейсхолдер для видео из OBS
vid_box = s11_demo.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.35), Inches(7.7), Inches(5.3))
vid_box.fill.solid()
vid_box.fill.fore_color.rgb = RGBColor(235, 239, 245)
vid_box.line.color.rgb = NAVY
vid_box.line.width = Pt(1.5)
vtf = vid_box.text_frame
vtf.word_wrap = True
vp = vtf.paragraphs[0]
vp.text = "\n\n\n[ Место для видеозаписи из OBS / скриншота лобби ]\n\nВставьте сюда 15-секундное видео (Вставка -> Видео -> Видео на этом компьютере),\nдемонстрирующее работу HUD-виджета при поиске матча."
vp.alignment = PP_ALIGN.CENTER
vp.font.name = "Calibri"
vp.font.size = Pt(16)
vp.font.color.rgb = GRAY_TEXT

add_card(s11_demo, 8.55, 1.35, 4.2, 5.3, "Как работает в бою", [
    "1. Игрок нажимает «Играть» и попадает в комнату матча FACEIT.",
    "2. Расширение (Manifest V3) перехватывает ID матча и составы команд.",
    "3. За 1.5 сек загружаются 10 профилей, модель CatBoost оценивает шансы (0.42 мс).",
    "4. Поверх страницы выводится чистый HUD: зелёный цвет при высоком шансе победы, серый — при низком."
], ACCENT)

# =========================================================================
# СЛАЙД 13: СЛОЖНОСТИ, ОГРАНИЧЕНИЯ И ПЛАНЫ РАЗВИТИЯ (ROADMAP)
# =========================================================================
s11_5 = prs.slides.add_slide(blank_layout)
add_header(s11_5, "Сложности, ограничения и планы развития (Roadmap)", 13)

add_card(s11_5, 0.6, 1.35, 5.9, 5.3, "Текущие ограничения системы", [
    "• Лимиты FACEIT Data API v4 (Rate Limit 10 req/sec) — решено через Redis-кэш (TTL 300с) и Exponential Backoff.",
    "• Человеческий фактор: внезапный тильт, пинг, отключения или скрытые профили Steam.",
    "• Необходимость периодического дообучения модели при крупных обновлениях баланса CS2 и смене маппула."
], ACCENT)

add_card(s11_5, 6.8, 1.35, 5.9, 5.3, "Планы развития (Roadmap)", [
    "• Учёт сыгранности пати (Premade Synergy): анализ истории совместных игр участников стака.",
    "• Автоматический рекомендатель банов карт (Veto Advisor) в реальном времени прямо в интерфейсе Chrome.",
    "• Публикация расширения в Chrome Web Store и добавление Live-предиктов по ходу матча."
], GREEN)

# =========================================================================
# СЛАЙД 14: ЗАКЛЮЧЕНИЕ И QR-КОД НА GITHUB
# =========================================================================
s12 = prs.slides.add_slide(blank_layout)
add_header(s12, "Заключение и основные результаты", 14)

add_card(s12, 0.6, 1.35, 9.2, 3.6, "Итоги курсового проекта", [
    "1. Доказана ограниченность одномерного рейтинга Elo; разработано 26-мерное пространство командных дифференциалов.",
    "2. Обучена модель CatBoost Classifier (ROC-AUC 0.7485 на 25 тыс. матчей; 0.7612 на 1 000 000 матчей за 42.8 сек на GPU).",
    "3. Выявлено, что более 58% предсказательной силы обеспечивают огневая мощь (ADR, K/D), пул карт и текущая форма.",
    "4. Разработан и внедрён готовый программный комплекс: веб-сервис Streamlit, модуль Threat Intelligence и расширение Chrome."
], NAVY)

qr_path = "faceit_ml_project/latex/figures/github_qr.png"
if os.path.exists(qr_path):
    s12.shapes.add_picture(qr_path, Inches(10.1), Inches(1.45), width=Inches(2.5))

qrl = s12.shapes.add_textbox(Inches(9.9), Inches(4.05), Inches(2.9), Inches(0.8))
qtf = qrl.text_frame
qtf.word_wrap = True
qp = qtf.paragraphs[0]
qp.text = "Код и расширение на GitHub:\ngithub.com/OXOTAHAAPTEMACOBA2210/\ncs2-predictor"
qp.alignment = PP_ALIGN.CENTER
qp.font.name = "Calibri"
qp.font.size = Pt(11.5)
qp.font.color.rgb = DARK_TEXT

end_box = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(5.2), Inches(12.1), Inches(1.5))
end_box.fill.solid()
end_box.fill.fore_color.rgb = NAVY
end_box.line.fill.background()

etf = end_box.text_frame
ep1 = etf.paragraphs[0]
ep1.text = "Спасибо за внимание!"
ep1.alignment = PP_ALIGN.CENTER
ep1.font.name = "Calibri"
ep1.font.size = Pt(28)
ep1.font.bold = True
ep1.font.color.rgb = WHITE

ep2 = etf.add_paragraph()
ep2.text = "Готов ответить на ваши вопросы"
ep2.alignment = PP_ALIGN.CENTER
ep2.font.name = "Calibri"
ep2.font.size = Pt(18)
ep2.font.color.rgb = ACCENT

out_pptx = "КУРСОВАЯ_ПРЕЗЕНТАЦИЯ_КУЗЬМЕНКО_CS2_FACEIT_v5.pptx"
prs.save(out_pptx)
print("Presentation saved successfully:", out_pptx)
