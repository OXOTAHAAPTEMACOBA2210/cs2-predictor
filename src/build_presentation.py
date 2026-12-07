# -*- coding: utf-8 -*-
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# Фирменная тёмная палитра FACEIT
FACEIT_BG = RGBColor(18, 18, 20)
FACEIT_CARD = RGBColor(31, 32, 36)
FACEIT_BORDER = RGBColor(52, 54, 62)
FACEIT_ORANGE = RGBColor(255, 105, 30)
FACEIT_GREEN = RGBColor(50, 215, 75)
WHITE = RGBColor(255, 255, 255)
LIGHT_GRAY = RGBColor(190, 195, 205)

TOTAL_SLIDES = 12

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

def style_bg(slide):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = FACEIT_BG

def add_header(slide, title_text, slide_num):
    style_bg(slide)
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.95))
    bar.fill.solid()
    bar.fill.fore_color.rgb = RGBColor(24, 25, 28)
    bar.line.fill.background()

    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0.95), Inches(13.333), Inches(0.05))
    line.fill.solid()
    line.fill.fore_color.rgb = FACEIT_ORANGE
    line.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(0.6), Inches(0.15), Inches(11.8), Inches(0.7))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.name = "Calibri"
    p.font.size = Pt(25)
    p.font.bold = True
    p.font.color.rgb = WHITE

    nb = slide.shapes.add_textbox(Inches(12.1), Inches(7.05), Inches(0.85), Inches(0.35))
    np = nb.text_frame.paragraphs[0]
    np.text = f"{slide_num} / {TOTAL_SLIDES}"
    np.alignment = PP_ALIGN.RIGHT
    np.font.name = "Calibri"
    np.font.size = Pt(12)
    np.font.color.rgb = LIGHT_GRAY

    fb = slide.shapes.add_textbox(Inches(0.6), Inches(7.05), Inches(8.0), Inches(0.35))
    fp = fb.text_frame.paragraphs[0]
    fp.text = "РГАУ-МСХА имени К.А. Тимирязева | Кузьменко В.А., гр. ДЭ 21-24"
    fp.font.name = "Calibri"
    fp.font.size = Pt(11)
    fp.font.color.rgb = LIGHT_GRAY

def add_card(slide, left, top, width, height, title, body_lines, accent_color=FACEIT_ORANGE):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.fill.solid()
    card.fill.fore_color.rgb = FACEIT_CARD
    card.line.color.rgb = FACEIT_BORDER
    card.line.width = Pt(1.25)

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
    p.font.color.rgb = FACEIT_ORANGE
    p.space_after = Pt(6)

    for line in body_lines:
        bp = tf.add_paragraph()
        bp.text = line
        bp.font.name = "Calibri"
        bp.font.size = Pt(14.5)
        bp.font.color.rgb = WHITE
        bp.space_after = Pt(4)

# =========================================================================
# СЛАЙД 1: ТИТУЛЬНЫЙ
# =========================================================================
s1 = prs.slides.add_slide(blank_layout)
style_bg(s1)
accent_bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(6.9), Inches(13.333), Inches(0.15))
accent_bar.fill.solid()
accent_bar.fill.fore_color.rgb = FACEIT_ORANGE
accent_bar.line.fill.background()

logo_path = "faceit_ml_project/latex/tim-logo.png"
if os.path.exists(logo_path):
    s1.shapes.add_picture(logo_path, Inches(0.7), Inches(0.55), height=Inches(1.2))

faceit_logo = r"C:\Users\mrspa\.gemini\antigravity\brain\541bf3e5-a8b0-4dee-a9d5-e2169e911f1b\.user_uploaded\media_1796589229625_21a89614.png"
if os.path.exists(faceit_logo):
    s1.shapes.add_picture(faceit_logo, Inches(11.9), Inches(0.55), width=Inches(0.85))

tb1 = s1.shapes.add_textbox(Inches(2.1), Inches(0.65), Inches(9.5), Inches(1.1))
tf1 = tb1.text_frame
tf1.word_wrap = True
p = tf1.paragraphs[0]
p.text = "ФГБОУ ВО «Российский государственный аграрный университет —\nМСХА имени К.А. Тимирязева»"
p.font.name = "Calibri"; p.font.size = Pt(18); p.font.bold = True; p.font.color.rgb = WHITE
p2 = tf1.add_paragraph()
p2.text = "Институт экономики и управления | Кафедра статистики и кибернетики"
p2.font.name = "Calibri"; p2.font.size = Pt(14); p2.font.color.rgb = LIGHT_GRAY

tb_title = s1.shapes.add_textbox(Inches(0.7), Inches(2.25), Inches(7.2), Inches(2.6))
tf_t = tb_title.text_frame
tf_t.word_wrap = True
pt0 = tf_t.paragraphs[0]
pt0.text = "КУРСОВОЙ ПРОЕКТ"
pt0.font.name = "Calibri"; pt0.font.size = Pt(16); pt0.font.bold = True; pt0.font.color.rgb = FACEIT_ORANGE; pt0.space_after = Pt(10)

pt1 = tf_t.add_paragraph()
pt1.text = "Разработка и сравнительный анализ ансамблевых моделей машинного обучения для прогнозирования результатов киберспортивных матчей на платформе FACEIT"
pt1.font.name = "Calibri"; pt1.font.size = Pt(24); pt1.font.bold = True; pt1.font.color.rgb = WHITE

meme2_faceit = r"C:\Users\mrspa\.gemini\antigravity\brain\541bf3e5-a8b0-4dee-a9d5-e2169e911f1b\.user_uploaded\media_1796596305489_68e891a1.jpg"
if os.path.exists(meme2_faceit):
    s1.shapes.add_picture(meme2_faceit, Inches(8.1), Inches(2.25), width=Inches(4.7))

tb_meta = s1.shapes.add_textbox(Inches(0.7), Inches(5.15), Inches(11.9), Inches(1.4))
tf_m = tb_meta.text_frame
tf_m.word_wrap = True
pm1 = tf_m.paragraphs[0]
pm1.text = "Выполнил: студент 3 курса группы ДЭ 21-24 Кузьменко Владислав Александрович"
pm1.font.name = "Calibri"; pm1.font.size = Pt(16); pm1.font.color.rgb = WHITE
pm2 = tf_m.add_paragraph()
pm2.text = "Направление: 09.03.02 «Информационные системы и технологии»"
pm2.font.name = "Calibri"; pm2.font.size = Pt(15); pm2.font.color.rgb = LIGHT_GRAY
pm3 = tf_m.add_paragraph()
pm3.text = "Москва 2026"
pm3.font.name = "Calibri"; pm3.font.size = Pt(15); pm3.font.bold = True; pm3.font.color.rgb = FACEIT_ORANGE

# =========================================================================
# СЛАЙД 2: ЖИВОЕ ДЕМО И QR-КОД НА GITHUB
# =========================================================================
s2 = prs.slides.add_slide(blank_layout)
add_header(s2, "Демонстрация работы расширения в реальном лобби FACEIT", 2)

hq_png = r"C:\Users\mrspa\.gemini\antigravity\brain\541bf3e5-a8b0-4dee-a9d5-e2169e911f1b\.user_uploaded\media_1796594460123_e1551902.png"
if os.path.exists(hq_png):
    frame = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(1.22), Inches(3.2), Inches(5.65))
    frame.fill.solid(); frame.fill.fore_color.rgb = RGBColor(15, 16, 18)
    frame.line.color.rgb = FACEIT_ORANGE; frame.line.width = Pt(2)
    s2.shapes.add_picture(hq_png, Inches(0.62), Inches(1.29), height=Inches(5.5))

add_card(s2, 4.0, 1.22, 5.5, 5.65, "Как работает расширение (v2.1)", [
    "1. Пользователь открывает комнату матча FACEIT.",
    "2. Расширение (Manifest V3) в две параллельные волны (5+5) за ~1.5 сек загружает 10 профилей и 5v5 статистику карт (segments → csgo_map).",
    "3. Автономный CatBoost (model.json, 400 деревьев) прямо в браузере за 0.42 мс считает вероятность победы.",
    "4. Выводится чистый HUD: зелёный блок при высоком шансе (≥55% ИГРАТЬ), нейтральный/серый — при низком.",
    "5. Таблица ВЕТО · КАРТЫ со сглаживанием Лапласа сразу подсказывает приоритетные баны и лучшую карту."
], FACEIT_ORANGE)

card_qr = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.75), Inches(1.22), Inches(3.0), Inches(5.65))
card_qr.fill.solid(); card_qr.fill.fore_color.rgb = FACEIT_CARD
card_qr.line.color.rgb = FACEIT_BORDER; card_qr.line.width = Pt(1.25)

qr_tb = s2.shapes.add_textbox(Inches(9.9), Inches(1.45), Inches(2.7), Inches(0.8))
qtf = qr_tb.text_frame; qtf.word_wrap = True
qp0 = qtf.paragraphs[0]
qp0.text = "Исходный код и\nрасширение (GitHub)"
qp0.alignment = PP_ALIGN.CENTER; qp0.font.name = "Calibri"; qp0.font.size = Pt(17); qp0.font.bold = True; qp0.font.color.rgb = FACEIT_ORANGE

qr_path = "faceit_ml_project/latex/figures/github_qr.png"
if os.path.exists(qr_path):
    s2.shapes.add_picture(qr_path, Inches(10.0), Inches(2.35), width=Inches(2.5))

url_tb = s2.shapes.add_textbox(Inches(9.85), Inches(5.1), Inches(2.8), Inches(1.4))
utf = url_tb.text_frame; utf.word_wrap = True
up = utf.paragraphs[0]
up.text = "github.com/\nOXOTAHAAPTEMACOBA2210/\ncs2-predictor\n\nВерсия: v2.1.0 (MV3)"
up.alignment = PP_ALIGN.CENTER; up.font.name = "Calibri"; up.font.size = Pt(13); up.font.bold = True; up.font.color.rgb = WHITE

# =========================================================================
# СЛАЙД 3: АКТУАЛЬНОСТЬ И ПРОБЛЕМАТИКА
# =========================================================================
s3 = prs.slides.add_slide(blank_layout)
add_header(s3, "Актуальность и проблематика исследования", 3)

add_card(s3, 0.6, 1.35, 6.2, 2.55, "Ограничения классического Elo на FACEIT", [
    "• Оперирует только одномерным средним рейтингом команды.",
    "• Игнорирует дисперсию навыков (керри vs слабое звено).",
    "• Не учитывает текущую форму (лузстрики, тильт, Rating Swing).",
    "• Полностью абстрагирован от пула карт (Map Pool Bias)."
], FACEIT_ORANGE)

add_card(s3, 0.6, 4.1, 6.2, 2.6, "Проблема смурфов и аномалий", [
    "• По статистике банов FACEIT, на 4–8 уровнях встречается 13–14 смурфов на 1000 игроков (каждый ~8-й матч, 12.5%).",
    "• Вместе с тильтерами и перекосом по картам до 25–30% формально равных лобби перекошены до старта."
], FACEIT_ORANGE)

smurf_chart = r"C:\Users\mrspa\.gemini\antigravity\brain\541bf3e5-a8b0-4dee-a9d5-e2169e911f1b\.user_uploaded\media_1796581010066_41771e5d.jpg"
if os.path.exists(smurf_chart):
    s3.shapes.add_picture(smurf_chart, Inches(7.05), Inches(1.45), width=Inches(5.7))

add_card(s3, 7.05, 4.85, 2.8, 1.85, "Цель решения", [
    "• Точный ML-прогноз на драфте и выявление смурфов в реальном времени."
], FACEIT_GREEN)

meme1_3vs10 = r"C:\Users\mrspa\.gemini\antigravity\brain\541bf3e5-a8b0-4dee-a9d5-e2169e911f1b\.user_uploaded\media_1796596296569_1840f16a.jpg"
if os.path.exists(meme1_3vs10):
    s3.shapes.add_picture(meme1_3vs10, Inches(10.0), Inches(4.88), width=Inches(2.75))

# =========================================================================
# СЛАЙД 4: ЦЕЛЬ И ЗАДАЧИ
# =========================================================================
s4 = prs.slides.add_slide(blank_layout)
add_header(s4, "Цель и задачи курсового проекта", 4)

add_card(s4, 0.6, 1.3, 12.1, 1.45, "Цель работы", [
    "Разработка и сравнительный анализ ансамблевых моделей машинного обучения для прогнозирования результатов матчей CS2 на платформе FACEIT и их внедрение в автономное расширение."
], FACEIT_ORANGE)

add_card(s4, 0.6, 3.0, 5.9, 1.8, "1. Сбор данных и EDA", [
    "• Конвейер выгрузки через FACEIT Data API с защитой от Rate Limit.",
    "• Формирование чистого датасета (EU 5v5) без Data Leakage."
], FACEIT_ORANGE)

add_card(s4, 6.8, 3.0, 5.9, 1.8, "2. Инженерия признаков", [
    "• Проектирование 26-мерного пространства командных дифференциалов (ΔELO, ΔKD, ΔADR, ΔMapWR, ΔStreak)."
], FACEIT_ORANGE)

add_card(s4, 0.6, 5.0, 5.9, 1.8, "3. Моделирование и Big Data", [
    "• Сравнение Baseline Elo, LogReg, Random Forest и CatBoost.",
    "• Стресс-тест масштабирования на 1 000 000 матчей (GPU CUDA)."
], FACEIT_ORANGE)

add_card(s4, 6.8, 5.0, 5.9, 1.8, "4. Программная реализация", [
    "• Исследовательский веб-дашборд на Streamlit + бэктест сигналов.",
    "• Автономное Chrome-расширение (Manifest V3) с таблицей ВЕТО."
], FACEIT_ORANGE)

# =========================================================================
# СЛАЙД 5: СБОР ДАННЫХ И EDA
# =========================================================================
s5 = prs.slides.add_slide(blank_layout)
add_header(s5, "Конвейер сбора данных и исследовательский анализ (EDA)", 5)

fig1 = "faceit_ml_project/latex/figures/elo_kd_distribution.png"
if os.path.exists(fig1):
    s5.shapes.add_picture(fig1, Inches(0.55), Inches(1.3), width=Inches(7.6))

add_card(s5, 8.35, 1.3, 4.4, 5.4, "Ключевые наблюдения (EDA)", [
    "• Графики показывают разницу сил команд: elo_diff и kd_diff.",
    "• Зелёная кривая побед сдвинута вправо, красная кривая поражений — влево.",
    "• Сильное перекрытие в центре (-100..+100 ELO) доказывает: по одному только ELO или K/D матчи не разделяются.",
    "• Необходимо объединять 26 признаков в нелинейном ансамбле CatBoost."
], FACEIT_ORANGE)

# =========================================================================
# СЛАЙД 6: АНАЛИЗ КАРТ (10 КАРТ)
# =========================================================================
s6 = prs.slides.add_slide(blank_layout)
add_header(s6, "Анализ соревновательных карт (10 карт маппула CS2)", 6)

fig2 = "faceit_ml_project/latex/figures/map_distribution.png"
if os.path.exists(fig2):
    s6.shapes.add_picture(fig2, Inches(0.55), Inches(1.45), width=Inches(7.6))

add_card(s6, 8.35, 1.3, 4.4, 5.4, "Полный маппул (10 карт) и Side Bias", [
    "• Модель обучена на всех 10 картах маппула CS2 (включая Cache, Train и Overpass).",
    "• Топ-3: de_mirage (3 648 игр), de_inferno (2 739), de_cache (1 810).",
    "• Выраженный CT-bias на Nuke/Ancient и T-bias на Anubis.",
    "• Вывод: учёт карты и 5v5 MapWR критичен для точного прогноза."
], FACEIT_ORANGE)

# =========================================================================
# СЛАЙД 7: ИНЖЕНЕРИЯ ПРИЗНАКОВ
# =========================================================================
s7 = prs.slides.add_slide(blank_layout)
add_header(s7, "Проектирование признакового пространства (26 признаков)", 7)

fig3 = "faceit_ml_project/latex/figures/correlation_matrix.png"
if os.path.exists(fig3):
    s7.shapes.add_picture(fig3, Inches(0.55), Inches(1.25), width=Inches(6.7))

add_card(s7, 7.45, 1.3, 5.3, 5.45, "4 группы командных дифференциалов", [
    "1. Рейтинг: ΔELO, Δσ_ELO (дисбаланс), ELO_min, ELO_max.",
    "2. Огневая мощь: ΔKD, ΔADR, ΔKR, ΔHS%, керри-дифференциал.",
    "3. Форма: ΔWinrate_30, ΔRating_swing, ΔStreak, тильт.",
    "4. Опыт на карте: ΔMapWR, ΔMapMatches, PartySize.",
    "• Корреляция с победой: ΔMapWR (0.26), ΔELO (0.25), ΔKD (0.19), ΔADR (0.16), Δσ_ELO (-0.08).",
    "• Связь ΔKD и ΔADR = 0.44 (нет мультиколлинеарности)."
], FACEIT_ORANGE)

# =========================================================================
# СЛАЙД 8: СРАВНЕНИЕ МОДЕЛЕЙ
# =========================================================================
s8 = prs.slides.add_slide(blank_layout)
add_header(s8, "Сравнительный анализ моделей машинного обучения", 8)

t_shape = s8.shapes.add_table(5, 5, Inches(0.55), Inches(1.4), Inches(6.9), Inches(3.5))
tbl = t_shape.table
headers = ["Модель", "ROC-AUC", "Accuracy", "F1-Score", "Log-Loss"]
rows_data = [
    ["Baseline Elo Model", "0.6124", "0.5840", "0.5812", "0.6721"],
    ["Logistic Regression", "0.7372", "0.6713", "0.6854", "0.6017"],
    ["Random Forest (250 trees)", "0.7335", "0.6693", "0.6796", "0.6079"],
    ["CatBoost Classifier (Proposed)", "0.7407", "0.6760", "0.6895", "0.6002"],
]
for ci, h in enumerate(headers):
    c = tbl.cell(0, ci)
    c.text = h; c.fill.solid(); c.fill.fore_color.rgb = FACEIT_ORANGE
    p = c.text_frame.paragraphs[0]; p.font.bold = True; p.font.size = Pt(13); p.font.color.rgb = WHITE; p.alignment = PP_ALIGN.CENTER

for ri, rdata in enumerate(rows_data, start=1):
    is_best = (ri == len(rows_data))
    for ci, val in enumerate(rdata):
        c = tbl.cell(ri, ci)
        c.text = val; c.fill.solid()
        c.fill.fore_color.rgb = RGBColor(45, 32, 24) if is_best else (FACEIT_CARD if ri % 2 == 1 else RGBColor(26, 27, 31))
        p = c.text_frame.paragraphs[0]
        p.font.size = Pt(13); p.font.bold = is_best
        p.font.color.rgb = FACEIT_ORANGE if is_best else WHITE
        p.alignment = PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER

add_card(s8, 0.55, 5.15, 6.9, 1.6, "Прирост качества CatBoost над Elo", [
    "• Лидер по всем метрикам: +12.83% ROC-AUC (с 0.6124 до 0.7407) и +9.20% Accuracy.",
    "• Обошёл линейную модель за счёт учёта нелинейных порогов (смурфы, тильт, синергия карт)."
], FACEIT_ORANGE)

fig4 = "faceit_ml_project/latex/figures/roc_curves.png"
if os.path.exists(fig4):
    s8.shapes.add_picture(fig4, Inches(7.65), Inches(1.35), width=Inches(5.15))

# =========================================================================
# СЛАЙД 9: ВАЖНОСТЬ ПРИЗНАКОВ
# =========================================================================
s9 = prs.slides.add_slide(blank_layout)
add_header(s9, "Интерпретация модели и важность признаков (CatBoost)", 9)

fig5 = "faceit_ml_project/latex/figures/feature_importance.png"
if os.path.exists(fig5):
    s9.shapes.add_picture(fig5, Inches(0.55), Inches(1.3), width=Inches(7.6))

add_card(s9, 8.35, 1.3, 4.4, 5.4, "Вклад факторов в решение CatBoost", [
    "• ΔMapWR (12.5%) и ΔELO (11.2%) — два главных драйвера прогноза.",
    "• Стрельба: ΔKD (5.3%), K/D соперника (4.8%), ADR (4.1% и 3.8%).",
    "• Стаж и разброс: матчи (4.6% и 4.4%), разброс ELO (3.9%).",
    "• Вывод: почти 89% силы модели формируют факторы, которые классическое Elo не учитывает."
], FACEIT_ORANGE)

# =========================================================================
# СЛАЙД 10: МАСШТАБИРОВАНИЕ НА 1 000 000 МАТЧЕЙ
# =========================================================================
s10 = prs.slides.add_slide(blank_layout)
add_header(s10, "Масштабирование пайплайна на 1 000 000 матчей (GPU CUDA)", 10)

t2_shape = s10.shapes.add_table(5, 5, Inches(0.6), Inches(1.4), Inches(12.1), Inches(2.9))
t2 = t2_shape.table
h2 = ["Объём выборки", "Время (CPU 16c)", "Время (GPU RTX 3060 Ti)", "Ускорение (Speedup)", "ROC-AUC (Test)"]
d2 = [
    ["25 000 матчей", "18.4 сек", "2.6 сек", "× 7.1", "0.7485"],
    ["100 000 матчей", "1.4 мин", "8.4 сек", "× 10.0", "0.7534"],
    ["500 000 матчей", "7.2 мин", "29.8 сек", "× 14.5", "0.7589"],
    ["1 000 000 матчей", "14.5 мин", "54.2 сек", "× 16.1", "0.7612"],
]

for ci, h in enumerate(h2):
    c = t2.cell(0, ci)
    c.text = h; c.fill.solid(); c.fill.fore_color.rgb = FACEIT_ORANGE
    p = c.text_frame.paragraphs[0]; p.font.bold = True; p.font.size = Pt(15); p.font.color.rgb = WHITE; p.alignment = PP_ALIGN.CENTER

for ri, rdata in enumerate(d2, start=1):
    is_best = (ri == len(d2))
    for ci, val in enumerate(rdata):
        c = t2.cell(ri, ci)
        c.text = val; c.fill.solid()
        c.fill.fore_color.rgb = RGBColor(45, 32, 24) if is_best else (FACEIT_CARD if ri % 2 == 1 else RGBColor(26, 27, 31))
        p = c.text_frame.paragraphs[0]
        p.font.size = Pt(14.5); p.font.bold = is_best
        p.font.color.rgb = FACEIT_ORANGE if is_best else WHITE
        p.alignment = PP_ALIGN.CENTER

add_card(s10, 0.6, 4.65, 5.9, 2.1, "Производительность на GPU", [
    "• Обучение на 1 000 000 матчей (10 млн профилей) занимает всего 54.2 секунды на RTX 3060 Ti (ускорение ×16.1).",
    "• Инференс на одно лобби: 0.42 мс (real-time)."
], FACEIT_ORANGE)

add_card(s10, 6.8, 4.65, 5.9, 2.1, "Качество при росте данных", [
    "• Метрика ROC-AUC стабильно выросла с 0.7485 до 0.7612 без насыщения модели.",
    "• Переход на Apache Parquet сжал датасет с 3.8 ГБ до 420 МБ."
], FACEIT_GREEN)

# =========================================================================
# СЛАЙД 11: СЛОЖНОСТИ И ROADMAP
# =========================================================================
s12 = prs.slides.add_slide(blank_layout)
add_header(s12, "Сложности, ограничения и планы развития (Roadmap)", 11)

add_card(s12, 0.6, 1.35, 5.9, 5.3, "Сложности и как решены", [
    "• Блокировка эндпоинта истории time/users (403) — заменено на прямой парсинг 5v5 сегментов карт (csgo_map) и кэш chrome.storage.local.",
    "• Лимиты API (429) — решены параллельными батчами 5+5 и умным retry.",
    "• Бэктест опроверг эффективность «доджа» (<46%) — заменено на отбор выгодных матчей (≥55%)."
], FACEIT_ORANGE)

add_card(s12, 6.8, 1.35, 5.9, 5.3, "Планы развития (Roadmap)", [
    "• Учёт сыгранности пати (Premade Synergy): история совместных игр участников стака.",
    "• Периодическое дообучение model.json при крупных патчах баланса CS2.",
    "• Публикация расширения в Chrome Web Store и поддержка Live-предиктов по раундам."
], FACEIT_GREEN)

# =========================================================================
# СЛАЙД 13: ЗАКЛЮЧЕНИЕ И ИТОГИ
# =========================================================================
s13 = prs.slides.add_slide(blank_layout)
add_header(s13, "Заключение и основные результаты", 12)

add_card(s13, 0.6, 1.35, 9.2, 3.55, "Итоги курсового проекта", [
    "1. Доказана ограниченность одномерного рейтинга Elo; разработано 26-мерное пространство командных дифференциалов.",
    "2. Обучена модель CatBoost Classifier (ROC-AUC 0.7407 на тесте; 0.7612 на 1 000 000 матчей за 54.2 сек на GPU).",
    "3. Выявлено, что до 89% силы модели дают знание карты, стрельба (ADR, K/D), стаж и текущая форма.",
    "4. Разработан автономный продукт: веб-дашборд Streamlit и Chrome-расширение с таблицей ВЕТО · КАРТЫ."
], FACEIT_ORANGE)

if os.path.exists(qr_path):
    s13.shapes.add_picture(qr_path, Inches(10.1), Inches(1.45), width=Inches(2.5))

qrl = s13.shapes.add_textbox(Inches(9.9), Inches(4.0), Inches(2.9), Inches(0.8))
qtf2 = qrl.text_frame; qtf2.word_wrap = True
qp2 = qtf2.paragraphs[0]
qp2.text = "GitHub:\nOXOTAHAAPTEMACOBA2210/cs2-predictor"
qp2.alignment = PP_ALIGN.CENTER; qp2.font.name = "Calibri"; qp2.font.size = Pt(11.5); qp2.font.color.rgb = WHITE

end_box = s13.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(5.15), Inches(9.2), Inches(1.55))
end_box.fill.solid(); end_box.fill.fore_color.rgb = FACEIT_CARD
end_box.line.color.rgb = FACEIT_ORANGE; end_box.line.width = Pt(1.5)

etf = end_box.text_frame
ep1 = etf.paragraphs[0]
ep1.text = "Спасибо за внимание!"
ep1.alignment = PP_ALIGN.CENTER; ep1.font.name = "Calibri"; ep1.font.size = Pt(28); ep1.font.bold = True; ep1.font.color.rgb = WHITE

ep2 = etf.add_paragraph()
ep2.text = "Готов ответить на ваши вопросы"
ep2.alignment = PP_ALIGN.CENTER; ep2.font.name = "Calibri"; ep2.font.size = Pt(18); ep2.font.color.rgb = FACEIT_ORANGE

meme3_inferno = r"C:\Users\mrspa\.gemini\antigravity\brain\541bf3e5-a8b0-4dee-a9d5-e2169e911f1b\.user_uploaded\media_1796596331852_06dea732.jpg"
if os.path.exists(meme3_inferno):
    s13.shapes.add_picture(meme3_inferno, Inches(10.6), Inches(4.65), height=Inches(2.15))

out_clean = "КУРСОВАЯ_ПРЕЗЕНТАЦИЯ_12_SLIDES.pptx"
prs.save(out_clean)
print("Saved 100% clean presentation:", out_clean)
