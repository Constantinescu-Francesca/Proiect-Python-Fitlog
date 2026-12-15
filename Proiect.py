import os
import sys
import sqlite3

import hashlib
import re

from PyQt6.QtCore import Qt, QEvent, QTimer, QDate, QSize, QPropertyAnimation, QEasingCurve, QRectF, pyqtSignal
from PyQt6.QtGui import (
    QColor, QFont, QIcon, QPainter, QPixmap, QAction, QIntValidator,
    QPen, QPainterPath, QBrush
)
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QVBoxLayout, QPushButton, QMainWindow,
    QGraphicsDropShadowEffect, QLineEdit, QComboBox, QHBoxLayout, QScrollArea,
    QMessageBox, QGridLayout, QTextEdit, QFileDialog, QGraphicsOpacityEffect,
    QDialog
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BG_PATH = os.path.join(BASE_DIR, "pozabackground.jpeg").replace("\\", "/")
AVATARS_DIR = os.path.join(BASE_DIR, "avatars")
LOGO_PATH = os.path.join(BASE_DIR, "logo.png")


DINNER_1_PATH = os.path.join(BASE_DIR, "dinner1.jpeg").replace("\\", "/")
DINNER_2_PATH = os.path.join(BASE_DIR, "dinner2.jpeg").replace("\\", "/")
DINNER_3_PATH = os.path.join(BASE_DIR, "dinner3.jpeg").replace("\\", "/")
DINNER_4_PATH = os.path.join(BASE_DIR, "dinner4.jpeg").replace("\\", "/")
DINNER_5_PATH = os.path.join(BASE_DIR, "dinner5.jpeg").replace("\\", "/")
DINNER_6_PATH = os.path.join(BASE_DIR, "dinner6.jpeg").replace("\\", "/")
DINNER_7_PATH = os.path.join(BASE_DIR, "dinner7.jpeg").replace("\\", "/")
DINNER_8_PATH = os.path.join(BASE_DIR, "dinner8.jpeg").replace("\\", "/")
DINNER_9_PATH = os.path.join(BASE_DIR, "dinner9.jpeg").replace("\\", "/")
DINNER_10_PATH = os.path.join(BASE_DIR, "dinner10.jpeg").replace("\\", "/")
DINNER_11_PATH = os.path.join(BASE_DIR, "dinner11.jpeg").replace("\\", "/")
DINNER_12_PATH = os.path.join(BASE_DIR, "dinner12.jpeg").replace("\\", "/")


BREAKFAST_1_PATH = os.path.join(BASE_DIR, "breakfast1.jpeg").replace("\\", "/")
BREAKFAST_2_PATH = os.path.join(BASE_DIR, "breakfast2.jpeg").replace("\\", "/")
BREAKFAST_3_PATH = os.path.join(BASE_DIR, "breakfast3.jpeg").replace("\\", "/")
BREAKFAST_4_PATH = os.path.join(BASE_DIR, "breakfast 4.jpeg").replace("\\", "/")
BREAKFAST_5_PATH = os.path.join(BASE_DIR, "breakfast5.jpeg").replace("\\", "/")
BREAKFAST_6_PATH = os.path.join(BASE_DIR, "breakfast6.jpeg").replace("\\", "/")
BREAKFAST_7_PATH = os.path.join(BASE_DIR, "breakfast7.jpeg").replace("\\", "/")
BREAKFAST_8_PATH = os.path.join(BASE_DIR, "breakfast8.jpeg").replace("\\", "/")
BREAKFAST_9_PATH = os.path.join(BASE_DIR, "breakfast9.jpeg").replace("\\", "/")

LUNCH_1_PATH = os.path.join(BASE_DIR, "lunch1.jpeg").replace("\\", "/")
LUNCH_2_PATH = os.path.join(BASE_DIR, "lunch2.jpeg").replace("\\", "/")
LUNCH_3_PATH = os.path.join(BASE_DIR, "lunch3.jpeg").replace("\\", "/")
LUNCH_4_PATH = os.path.join(BASE_DIR, "lunch4.jpeg").replace("\\", "/")
LUNCH_5_PATH = os.path.join(BASE_DIR, "lunch5.jpeg").replace("\\", "/")
LUNCH_6_PATH = os.path.join(BASE_DIR, "lunch6.jpeg").replace("\\", "/")
LUNCH_7_PATH = os.path.join(BASE_DIR, "lunch7.jpeg").replace("\\", "/")
LUNCH_8_PATH = os.path.join(BASE_DIR, "lunch8.jpeg").replace("\\", "/")
LUNCH_9_PATH = os.path.join(BASE_DIR, "lunch9.jpeg").replace("\\", "/")
LUNCH_10_PATH = os.path.join(BASE_DIR, "lunch10.jpeg").replace("\\", "/")
LUNCH_11_PATH = os.path.join(BASE_DIR, "lunch11.jpeg").replace("\\", "/")
LUNCH_12_PATH = os.path.join(BASE_DIR, "lunch12.jpeg").replace("\\", "/")


def rezolva_cale_imagine(nume_fisier: str) -> str:
    if not nume_fisier:
        return ""
    if os.path.isabs(nume_fisier):
        return nume_fisier.replace("\\", "/")
    return os.path.join(BASE_DIR, nume_fisier).replace("\\", "/")


BREAKFAST_RECIPES = [
    {
        "title": "Scrambled Eggs Toast with Sautéed Mushrooms & Chives",
        "image_file": BREAKFAST_1_PATH,
        "calories": "~360 kcal",
        "ingredients": [
            "1 large slice of sourdough or whole-grain bread (~60–70 g)",
            "2 medium eggs",
            "70–80 g button or cremini mushrooms",
            "1 tsp olive oil or light butter",
            "1 tbsp finely chopped chives, salt, freshly ground black pepper",
        ],
        "instructions": [
            "Toast the bread slice until golden and crispy.",
            "Slice the mushrooms and sauté them in a non-stick pan with a little oil or butter until browned and moisture has evaporated; season with salt and pepper, then set aside.",
            "In the same pan over low-to-medium heat, pour in the beaten eggs and stir gently until soft, creamy scrambles form.",
            "Place the eggs on the toast, top with the mushrooms, and sprinkle with chives and pepper.",
        ],
    },
    {
        "title": "Avocado Toast with Cherry Tomatoes, Mozzarella & Balsamic Glaze",
        "image_file": BREAKFAST_2_PATH,
        "calories": "~430 kcal",
        "ingredients": [
            "1 thick slice of rustic or sourdough bread (~70 g)",
            "1/2 ripe avocado (~75 g)",
            "80–100 g cherry tomatoes (red and yellow)",
            "60 g fresh mozzarella or mozzarella pearls",
            "1 tsp balsamic glaze",
            "Fresh basil leaves, chili flakes, salt, black pepper",
        ],
        "instructions": [
            "Toast the bread in a toaster or on a grill pan.",
            "Mash the avocado with a fork along with a pinch of salt and pepper, then spread it over the toast.",
            "Halve the cherry tomatoes and arrange them over the avocado alongside pieces of mozzarella.",
            "Add fresh basil leaves, drizzle with balsamic glaze, and sprinkle chili flakes to taste.",
        ],
    },
    {
        "title": "Avocado Toast with Poached Eggs",
        "image_file": BREAKFAST_3_PATH,
        "calories": "~395 kcal",
        "ingredients": [
            "2 medium slices of whole-grain or seeded bread (~60 g total)",
            "1/2 avocado (~75 g)",
            "2 fresh eggs",
            "1 tbsp white vinegar (for poaching, optional)",
            "Salt, freshly ground black pepper",
        ],
        "instructions": [
            "Toast the bread slices.",
            "Mash the avocado with a fork, season with salt and pepper, and spread evenly onto the toast.",
            "Bring water to a gentle simmer in a small saucepan (not a rolling boil), add the vinegar, and create a slight swirl; crack each egg into a small bowl and slide it into the water for about 3 minutes for a runny yolk.",
            "Lift the eggs out with a slotted spoon, pat dry briefly on a paper towel, place them on top of the avocado, and season with pepper.",
        ],
    },
    {
        "title": "Avocado Toast with Smoked Salmon & Chia Seeds",
        "image_file": BREAKFAST_4_PATH,
        "calories": "~445 kcal",
        "ingredients": [
            "2 slices of toast or whole-grain bread (~60 g total)",
            "1/2 avocado (~75 g)",
            "70–80 g sliced smoked salmon",
            "1 tsp chia seeds",
            "Black pepper or a squeeze of lemon juice (optional)",
        ],
        "instructions": [
            "Lightly toast the slices of bread.",
            "Mash the avocado and spread it over each slice.",
            "Layer the smoked salmon slices over the avocado.",
            "Sprinkle chia seeds on top (plus optional lemon juice or black pepper).",
        ],
    },
    {
        "title": "Savory Stuffed Croissants (Ham & Mozzarella / Avocado & Tomato)",
        "image_file": BREAKFAST_5_PATH,
        "calories": "~490 kcal (per stuffed croissant; ~980 kcal for both shown)",
        "ingredients": [
            "Option 1 (top): 1 butter croissant (~65 g), 2 slices ham or turkey (~40 g), 30 g mozzarella, 2 tomato slices, 1–2 lettuce leaves",
            "Option 2 (bottom): 1 butter croissant (~65 g), 1 tbsp light cream cheese (~25 g), 1/4 sliced avocado (~40 g), 2 tomato slices, a few pine nuts or sesame seeds",
        ],
        "instructions": [
            "Slice the croissant horizontally without cutting all the way through, and warm it for 2–3 minutes in an oven or air fryer if desired.",
            "For the ham option: layer in the lettuce, ham, tomato slices, and mozzarella (warm for 1–2 extra minutes if you want the cheese slightly melted).",
            "For the avocado option: spread cream cheese on the bottom half, add sliced avocado and tomato, and sprinkle with seeds.",
        ],
    },
    {
        "title": "Caprese Salad with Avocado, Cherry Tomatoes & Mini Mozzarella",
        "image_file": BREAKFAST_6_PATH,
        "calories": "~380 kcal",
        "ingredients": [
            "150 g cherry tomatoes",
            "1/2 avocado (~75 g)",
            "100 g mini mozzarella balls (bocconcini or pearls)",
            "A handful of fresh basil leaves",
            "1 tsp extra-virgin olive oil",
            "1 tsp balsamic vinegar or balsamic glaze",
            "Salt, freshly ground black pepper",
        ],
        "instructions": [
            "Halve the cherry tomatoes (or leave tiny ones whole) and place them in a bowl.",
            "Dice or slice the avocado and add it to the bowl with drained mozzarella balls.",
            "Add whole fresh basil leaves, then drizzle with olive oil and balsamic vinegar or glaze.",
            "Season generously with salt and pepper and toss gently so the avocado holds its shape.",
        ],
    },
    {
        "title": "Yogurt Bowl with Banana, Berries, Chia Seeds & Honey",
        "image_file": BREAKFAST_7_PATH,
        "calories": "~410 kcal",
        "ingredients": [
            "200 g Greek yogurt (2% or 5% fat) or skyr",
            "1/2 banana, sliced (~50–60 g)",
            "50 g fresh strawberries, sliced",
            "30 g blueberries and 30 g raspberries",
            "1 tsp chia seeds",
            "1 tsp honey (optional, plus 1–2 tbsp granola on the side)",
        ],
        "instructions": [
            "Spoon the Greek yogurt or skyr into a bowl and smooth the top.",
            "Arrange banana slices on one side, strawberries and berries on the other, and scatter chia seeds down the center.",
            "Drizzle a thin line of honey over the top and serve immediately (with optional granola).",
        ],
    },
    {
        "title": "Yogurt Bowl with Banana, Blueberries, Raspberries & Granola",
        "image_file": BREAKFAST_8_PATH,
        "calories": "~435 kcal",
        "ingredients": [
            "200 g Greek yogurt or creamy plain yogurt",
            "1/2 banana, sliced (~60 g)",
            "40 g blueberries",
            "40 g raspberries (fresh, frozen, or freeze-dried pieces)",
            "30 g crunchy granola",
        ],
        "instructions": [
            "Add the yogurt to a breakfast bowl.",
            "Arrange the sliced banana, blueberries, and raspberries in rows or sections.",
            "Sprinkle the granola right before serving to keep it crisp.",
        ],
    },
    {
        "title": "Fitness Plate with Avocado Toast, Scrambled Eggs & Blueberries",
        "image_file": BREAKFAST_9_PATH,
        "calories": "~440 kcal",
        "ingredients": [
            "1 slice of whole-grain or sourdough bread (~55–60 g)",
            "1/2 avocado (~75 g)",
            "2 medium eggs",
            "70–80 g fresh blueberries",
            "1 tsp oil or butter for cooking",
            "Salt, black pepper, chili flakes",
        ],
        "instructions": [
            "Toast the bread slice, mash the avocado with salt and pepper, and spread it on the toast.",
            "Whisk the eggs with a pinch of salt and cook gently in a pan until soft and scrambled.",
            "Plate the avocado toast alongside the scrambled eggs (topped with chili flakes) and a generous serving of fresh blueberries.",
        ],
    },
]


LUNCH_RECIPES = [
    {
        "title": "Salmon Poke Bowl with Avocado, Mango & Edamame",
        "image_file": LUNCH_1_PATH,
        "calories": "~580 kcal",
        "ingredients": [
            "120 g sushi-grade raw salmon, diced",
            "120 g cooked sushi rice or jasmine rice",
            "1/2 ripe avocado, sliced (~75 g)",
            "60 g diced mango",
            "50 g shelled edamame",
            "50 g sliced cucumber, 30 g shredded red cabbage, 2 sliced radishes",
            "1 sheet nori (cut into thin strips), 1 tbsp sesame seeds, sliced green onion, 1 tbsp soy sauce",
        ],
        "instructions": [
            "Place the cooked rice as the base in a wide bowl.",
            "Arrange the diced salmon in the center, then group the sliced avocado, mango, edamame, cucumber, red cabbage, radishes, and nori strips neatly around it.",
            "Drizzle with soy sauce and garnish with sesame seeds and chopped green onions.",
        ],
    },
    {
        "title": "Teriyaki Tofu & Rice Buddha Bowl",
        "image_file": LUNCH_2_PATH,
        "calories": "~510 kcal",
        "ingredients": [
            "150 g firm tofu, cubed",
            "120 g cooked white or jasmine rice",
            "1/2 avocado, diced (~75 g)",
            "70 g sliced cucumber",
            "50 g shredded carrots",
            "1 tbsp teriyaki glaze or soy-honey sauce",
            "1 tsp sesame seeds, sliced green onion",
        ],
        "instructions": [
            "Pan-sear or air-fry the cubed tofu until golden, then toss it in teriyaki glaze until sticky and coated.",
            "Assemble the bowl with cooked rice, sliced cucumbers, shredded carrots, diced avocado, and glazed tofu.",
            "Top with sesame seeds and sliced green onions.",
        ],
    },
    {
        "title": "Beef & Rice Stuffed Bell Peppers",
        "image_file": LUNCH_3_PATH,
        "calories": "~460 kcal (for 2 stuffed halves)",
        "ingredients": [
            "2 large red bell peppers, halved and seeded",
            "150 g lean ground beef",
            "80 g cooked rice",
            "80 g crushed tomatoes or tomato sauce",
            "1/2 small onion, finely chopped, 1 clove garlic",
            "Fresh parsley, salt, black pepper, paprika",
        ],
        "instructions": [
            "Sauté the chopped onion and garlic in a pan, add the ground beef, and cook until browned; season with salt, pepper, and paprika.",
            "Stir in the cooked rice and tomato sauce, simmering for 3–4 minutes.",
            "Spoon the mixture into the bell pepper halves, place them in a baking dish, and bake at 190°C (375°F) for 25–30 minutes until the peppers are tender. Garnish with fresh parsley.",
        ],
    },
    {
        "title": "Crispy Chicken Alfredo Tagliatelle",
        "image_file": LUNCH_4_PATH,
        "calories": "~720 kcal",
        "ingredients": [
            "150 g chicken breast",
            "30 g panko breadcrumbs + 1 beaten egg (for crust)",
            "90 g dry tagliatelle or fettuccine pasta",
            "80 ml light cooking cream + 25 g grated Parmesan cheese",
            "2 cherry tomatoes (halved), fresh parsley, sage leaves, salt, black pepper",
        ],
        "instructions": [
            "Coat the chicken breast in beaten egg and panko breadcrumbs, then pan-fry or air-fry until crispy and cooked through; slice into strips.",
            "Boil the pasta until al dente, reserving a splash of pasta water.",
            "Warm the light cream and Parmesan in a pan with black pepper until smooth, then toss the pasta in the sauce.",
            "Plate the pasta, top with sliced crispy chicken, extra sauce, roasted cherry tomatoes, and fresh parsley.",
        ],
    },
    {
        "title": "Grilled Ribeye Steak with Mashed Potatoes & Asparagus",
        "image_file": LUNCH_5_PATH,
        "calories": "~640 kcal",
        "ingredients": [
            "180 g beef steak (sirloin or ribeye)",
            "180 g potatoes + 1 tbsp milk/butter (for mash)",
            "80 g asparagus spears & 50 g broccoli florets",
            "2 tbsp creamy peppercorn sauce",
            "Fresh rosemary sprigs, salt, black pepper",
        ],
        "instructions": [
            "Boil the potatoes until soft, then mash with milk, a touch of butter, salt, and pepper.",
            "Sear the seasoned steak in a hot skillet to your preferred doneness, resting it for 5 minutes before slicing; grill or steam the asparagus and broccoli alongside.",
            "Spread the mashed potatoes on a plate, layer the vegetables and sliced steak on top, drizzle with peppercorn sauce, and garnish with rosemary.",
        ],
    },
    {
        "title": "Sliced Beef Steak with Feta & Cherry Tomato Salad",
        "image_file": LUNCH_6_PATH,
        "calories": "~520 kcal",
        "ingredients": [
            "180 g lean beef steak (sirloin or tenderloin)",
            "80 g mixed salad greens (lettuce, radicchio)",
            "80 g cherry tomatoes, halved",
            "50 g feta cheese, cubed",
            "1 tsp whole-grain mustard + 1 tsp olive oil + lemon juice (dressing)",
            "Salt, black pepper",
        ],
        "instructions": [
            "Season the steak with salt and pepper and sear in a hot pan for 3–4 minutes per side; rest for 5 minutes, then slice into strips.",
            "Toss the mixed greens, halved cherry tomatoes, and cubed feta with the whole-grain mustard dressing.",
            "Serve the sliced steak right next to the fresh salad.",
        ],
    },
    {
        "title": "Pesto Fusilli with Cherry Tomatoes & Mini Mozzarella",
        "image_file": LUNCH_7_PATH,
        "calories": "~540 kcal",
        "ingredients": [
            "90 g dry fusilli pasta",
            "30 g basil pesto",
            "100 g cherry tomatoes, halved",
            "70 g mini mozzarella balls (bocconcini)",
            "Freshly ground black pepper",
        ],
        "instructions": [
            "Cook the fusilli in salted boiling water until al dente, then drain.",
            "Toss the warm pasta with basil pesto until evenly coated.",
            "Fold in the halved cherry tomatoes and mini mozzarella balls, finishing with freshly cracked black pepper.",
        ],
    },
    {
        "title": "Creamy Chicken & Broccoli Penne",
        "image_file": LUNCH_8_PATH,
        "calories": "~610 kcal",
        "ingredients": [
            "140 g chicken breast, cut into bite-sized pieces",
            "85 g dry penne pasta",
            "100 g broccoli florets",
            "70 ml light cream + 20 g grated Parmesan cheese",
            "1 tsp olive oil, garlic powder, salt, black pepper",
        ],
        "instructions": [
            "Boil the penne pasta, adding the broccoli florets to the pot during the last 3 minutes of cooking; drain.",
            "Season the chicken pieces with salt, pepper, and garlic powder, then sauté in olive oil until golden and cooked through.",
            "Pour the light cream and Parmesan into the pan with the chicken, stir until creamy, then toss in the penne and broccoli.",
        ],
    },
    {
        "title": "Rigatoni with Creamy Avocado-Basil Pesto & Parmesan",
        "image_file": LUNCH_9_PATH,
        "calories": "~530 kcal",
        "ingredients": [
            "95 g dry rigatoni pasta",
            "1/2 ripe avocado (~75 g)",
            "15 g fresh basil leaves + 1 small clove garlic",
            "20 g grated Parmesan cheese (plus extra for topping)",
            "1 tbsp lemon juice, 1 tsp olive oil, salt, black pepper",
        ],
        "instructions": [
            "Boil the rigatoni until al dente, reserving 2–3 tablespoons of pasta water.",
            "Blend the avocado, basil, garlic, Parmesan, lemon juice, olive oil, salt, and reserved pasta water into a smooth green sauce.",
            "Toss the hot rigatoni in the sauce and serve topped with grated Parmesan and sliced fresh basil.",
        ],
    },
    {
        "title": "Scrambled Egg, Avocado & Tomato Breakfast-Lunch Wrap",
        "image_file": LUNCH_10_PATH,
        "calories": "~500 kcal",
        "ingredients": [
            "1 large flour tortilla wrap (~65 g)",
            "2 large eggs",
            "1/2 ripe avocado, diced (~75 g)",
            "50 g diced tomato",
            "20 g shredded cheddar cheese",
            "Microgreens, paprika, salt, black pepper",
        ],
        "instructions": [
            "Scramble the eggs in a non-stick skillet over low heat, folding in the shredded cheddar cheese just before they finish cooking.",
            "Layer the cheesy scrambled eggs, diced avocado, and diced tomatoes onto the center of the tortilla; season with salt and pepper.",
            "Roll tightly into a wrap, toast briefly in a dry pan until golden grill marks appear, slice in half, and garnish with microgreens and a dusting of paprika.",
        ],
    },
    {
        "title": "Grilled Chicken & Quinoa Bowl with Avocado, Tomatoes & Cucumber",
        "image_file": LUNCH_11_PATH,
        "calories": "~525 kcal",
        "ingredients": [
            "150 g grilled chicken breast, sliced",
            "120 g cooked quinoa",
            "1/2 ripe avocado, sliced (~75 g)",
            "80 g cherry tomatoes, quartered",
            "80 g diced cucumber",
            "1 tsp olive oil, paprika, garlic powder, salt, freshly ground black pepper",
        ],
        "instructions": [
            "Season the chicken breast with salt, pepper, paprika, and garlic powder, then grill or pan-sear until cooked through and golden; let rest briefly and slice into strips.",
            "Rinse and cook the quinoa according to package instructions, then fluff with a fork.",
            "Assemble the bowl with cooked quinoa, sliced chicken, diced cucumber, quartered cherry tomatoes, and sliced avocado.",
            "Drizzle lightly with olive oil and finish with freshly cracked black pepper.",
        ],
    },
    {
        "title": "Mediterranean Grilled Chicken & Quinoa Bowl with Chickpeas & Feta",
        "image_file": LUNCH_12_PATH,
        "calories": "~585 kcal",
        "ingredients": [
            "150 g grilled chicken breast, sliced",
            "110 g cooked quinoa",
            "60 g cooked or canned chickpeas (drained and rinsed)",
            "1/2 ripe avocado, sliced (~75 g)",
            "35 g crumbled feta cheese",
            "60 g cherry tomatoes (halved), 60 g diced cucumber, 20 g thinly sliced red onion",
            "Fresh parsley leaves, 1 tsp extra-virgin olive oil, 1 tsp lemon juice, salt, black pepper",
        ],
        "instructions": [
            "Season the chicken breast with salt and pepper, grill until cooked through, and slice into strips.",
            "Place the cooked quinoa in a wide bowl and arrange the sliced chicken, chickpeas, cucumber, cherry tomatoes, sliced avocado, red onion, and crumbled feta on top.",
            "Garnish with fresh parsley, drizzle with olive oil and lemon juice, and season with black pepper.",
        ],
    },
]


DINNER_RECIPES = [
    {
        "title": "Grilled Chicken Skewers with Mediterranean Salad & Tzatziki",
        "image_file": DINNER_1_PATH,
        "calories": "~540 kcal",
        "ingredients": [
            "160 g chicken breast or boneless thigh, cubed (for 2 skewers)",
            "100 g diced cucumber & 100 g wedged tomatoes",
            "30 g Kalamata olives, halved",
            "60 g Greek yogurt tzatziki (with grated cucumber, garlic, dill, and olive oil)",
            "1 tsp olive oil, dried oregano, lemon juice, salt, black pepper",
        ],
        "instructions": [
            "Toss the chicken cubes with olive oil, oregano, lemon juice, salt, and pepper, thread onto two skewers, and grill over medium-high heat for 8–10 minutes until charred and cooked through.",
            "Combine diced cucumber, wedged tomatoes, and halved Kalamata olives for the salad.",
            "Plate the skewers alongside the salad and a small bowl of tzatziki drizzled with olive oil.",
        ],
    },
    {
        "title": "Grilled Garlic Shrimp Bowl with Rice, Carrots & Broccoli",
        "image_file": DINNER_2_PATH,
        "calories": "~490 kcal",
        "ingredients": [
            "150 g peeled shrimp",
            "110 g cooked white or jasmine rice",
            "80 g diced carrots",
            "80 g broccoli and cauliflower florets",
            "1 tsp olive oil, garlic powder, fresh parsley, salt, black pepper",
        ],
        "instructions": [
            "Season the shrimp with salt, pepper, and garlic powder, then sear in a hot skillet or grill pan with a little oil for 1.5–2 minutes per side until pink and charred.",
            "Sauté or steam the diced carrots and broccoli/cauliflower florets until tender-crisp.",
            "Serve the shrimp over cooked rice with the carrots and broccoli/cauliflower on the side, garnished with chopped fresh parsley.",
        ],
    },
    {
        "title": "Loaded Ground Beef Taco Bowl with Guacamole & Cheddar",
        "image_file": DINNER_3_PATH,
        "calories": "~660 kcal",
        "ingredients": [
            "140 g lean ground beef",
            "110 g cooked white rice",
            "60 g guacamole (mashed avocado with lime, cilantro, and salt)",
            "60 g diced tomatoes",
            "35 g shredded cheddar cheese",
            "Fresh cilantro, taco seasoning (cumin, paprika, garlic), salt, pepper",
        ],
        "instructions": [
            "Brown the ground beef in a skillet with taco spices, salt, and pepper until cooked through.",
            "Spoon the cooked rice into a bowl and top with sections of seasoned ground beef, shredded cheddar cheese, diced tomatoes, guacamole, and chopped fresh cilantro.",
        ],
    },
    {
        "title": "Crispy Chicken Rice Bowl with Sweet Corn, Tomatoes & Cucumber",
        "image_file": DINNER_4_PATH,
        "calories": "~630 kcal",
        "ingredients": [
            "150 g crispy breaded chicken breast/thigh, sliced",
            "110 g cooked white rice",
            "60 g sweet corn kernels",
            "60 g diced tomatoes & 70 g sliced cucumber",
            "Leaf lettuce, 1 tsp olive oil or light dressing, salt, pepper",
        ],
        "instructions": [
            "Pan-fry or air-fry the breaded chicken until golden and crispy, then slice into strips.",
            "Arrange the cooked rice, sliced crispy chicken, sliced cucumber, sweet corn, and diced tomatoes in a bowl lined with lettuce leaves.",
        ],
    },
    {
        "title": "Sesame Garlic Shrimp Bowl with Rice & Avocado",
        "image_file": DINNER_5_PATH,
        "calories": "~550 kcal",
        "ingredients": [
            "150 g cooked or sautéed shrimp",
            "120 g cooked white or jasmine rice",
            "1/2 ripe avocado, sliced (~75 g)",
            "1 tbsp white and black sesame seeds",
            "2 tbsp sliced green onions, 1 tsp light mayo/sriracha glaze or soy sauce",
        ],
        "instructions": [
            "Cook the shrimp and toss lightly with your chosen glaze or seasoning.",
            "Place the rice in a bowl and top with the shrimp and sliced avocado.",
            "Sprinkle generously with white and black sesame seeds and sliced green onions.",
        ],
    },
    {
        "title": "Pan-Seared Salmon Fillet with Crispy Potato Wedges & Broccoli",
        "image_file": DINNER_6_PATH,
        "calories": "~670 kcal",
        "ingredients": [
            "170 g salmon fillet",
            "160 g baby or Yukon gold potatoes, halved/quartered",
            "100 g broccoli florets",
            "1.5 tsp olive oil, lemon wedges, garlic powder, salt, freshly cracked black pepper",
        ],
        "instructions": [
            "Toss the potato halves with a little oil, salt, and pepper, and roast in the oven or air fryer at 200°C (400°F) for 20–25 minutes until golden and tender.",
            "Steam or blanch the broccoli florets until bright green and tender.",
            "Season the salmon with salt and cracked black pepper and pan-sear in a lightly oiled skillet for 3–4 minutes per side; serve with the roasted potatoes, broccoli, and lemon wedges.",
        ],
    },
    {
        "title": "Herb Grilled Chicken with Mashed Potatoes & Arugula Tomato Salad",
        "image_file": DINNER_7_PATH,
        "calories": "~580 kcal",
        "ingredients": [
            "160 g grilled chicken breast, sliced",
            "160 g mashed potatoes + 1 tsp butter + chopped chives",
            "60 g fresh arugula, 60 g halved cherry tomatoes, 40 g sliced cucumber",
            "1 tsp olive oil + splash of lemon juice or balsamic (for salad)",
            "Salt, black pepper, Italian herbs",
        ],
        "instructions": [
            "Season the chicken breast with salt, pepper, and herbs, grill or pan-sear until cooked through, and slice.",
            "Mash boiled potatoes with a touch of salt, pepper, and a small pat of butter on top, garnished with chives.",
            "Toss arugula, halved cherry tomatoes, and cucumber with a light dressing and plate alongside the chicken and mash.",
        ],
    },
    {
        "title": "Grilled Chicken with Mashed Potatoes & Creamy Coleslaw",
        "image_file": DINNER_8_PATH,
        "calories": "~640 kcal",
        "ingredients": [
            "170 g grilled chicken breast or tenders",
            "160 g mashed potatoes + parsley",
            "100 g coleslaw (shredded cabbage and carrots tossed in a light yogurt/mayo dressing)",
            "1 tsp olive oil, garlic powder, paprika, salt, black pepper",
        ],
        "instructions": [
            "Season the chicken pieces with salt, pepper, garlic powder, and paprika, then cook in a skillet or grill until golden and juicy.",
            "Prepare creamy mashed potatoes and mix shredded cabbage and carrots with a light dressing for the slaw.",
            "Serve the chicken with mashed potatoes and coleslaw on the side.",
        ],
    },
    {
        "title": "Loaded Baked Sweet Potato with Ground Beef, Guacamole & Salsa",
        "image_file": DINNER_9_PATH,
        "calories": "~590 kcal",
        "ingredients": [
            "1 large sweet potato (~220–250 g)",
            "120 g seasoned lean ground beef",
            "50 g guacamole + 2 tbsp tomato salsa",
            "25 g diced tomatoes & red onion + 20 g shredded cheddar cheese",
            "Fresh cilantro, lime wedge, salt, pepper",
        ],
        "instructions": [
            "Bake the whole sweet potato at 200°C (400°F) for 35–45 minutes (or air-fry) until soft inside, then slice lengthwise and fluff the flesh.",
            "Cook the seasoned ground beef in a skillet until browned.",
            "Spoon the ground beef into the sweet potato and top with shredded cheddar, salsa, guacamole, diced tomatoes/onion, and cilantro; serve with a lime wedge.",
        ],
    },
    {
        "title": "Herb Burger Patties with Roasted Potato Wedges, Grilled Zucchini & Tomatoes",
        "image_file": DINNER_10_PATH,
        "calories": "~680 kcal",
        "ingredients": [
            "2 lean beef or turkey burger patties (~180 g total cooked weight), seasoned with herbs and parsley",
            "160 g potato wedges, seasoned and roasted",
            "80 g sliced zucchini, grilled with grill marks",
            "80 g halved cherry tomatoes",
            "1.5 tsp olive oil, salt, black pepper, garlic/paprika",
        ],
        "instructions": [
            "Season potato wedges and roast or air-fry until crisp and golden.",
            "Grill or pan-sear the burger patties and sliced zucchini until cooked through and nicely charred.",
            "Plate the patties with potato wedges, grilled zucchini slices, and halved cherry tomatoes.",
        ],
    },
    {
        "title": "Grilled Chicken Strips with Sweet Potato Fries, Avocado Tomato Salad & Tzatziki",
        "image_file": DINNER_11_PATH,
        "calories": "~610 kcal",
        "ingredients": [
            "150 g grilled chicken breast strips",
            "160 g sweet potato fries (baked or air-fried)",
            "1/2 ripe avocado, diced (~75 g)",
            "70 g cherry tomatoes, halved",
            "25 g thinly sliced red onion",
            "60 g Greek yogurt tzatziki (with grated cucumber, garlic, dill, and olive oil)",
            "Fresh parsley, 1.5 tsp olive oil, salt, black pepper, paprika",
        ],
        "instructions": [
            "Cut sweet potatoes into fries, toss with a little oil, salt, pepper, and paprika, and bake or air-fry at 200°C (400°F) for 20–25 minutes until crispy and tender.",
            "Season the chicken strips with salt, pepper, and herbs, then grill or pan-sear until golden and cooked through.",
            "Toss diced avocado, halved cherry tomatoes, and thinly sliced red onion for the salad.",
            "Plate the chicken strips, sweet potato fries, salad, and tzatziki, garnishing with chopped fresh parsley.",
        ],
    },
    {
        "title": "Greek Chicken Gyros Plate with Fries, Tzatziki, Feta & Greek Salad",
        "image_file": DINNER_12_PATH,
        "calories": "~690 kcal",
        "ingredients": [
            "160 g spiced grilled chicken breast, sliced",
            "140 g crispy french fries (baked or air-fried)",
            "60 g Greek yogurt tzatziki",
            "35 g crumbled feta cheese (sprinkled with oregano and olive oil)",
            "70 g diced cucumber, 60 g halved cherry tomatoes, 30 g sliced red onion, 25 g Kalamata olives",
            "1.5 tsp olive oil, dried oregano, lemon juice, salt, black pepper",
        ],
        "instructions": [
            "Season the chicken breast with oregano, salt, pepper, and a touch of oil, grill or pan-sear until charred and cooked through, and slice.",
            "Bake or air-fry the fries until golden and crisp.",
            "Assemble the plate with sliced chicken, fries, tzatziki, crumbled feta with oregano, sliced red onion, and a mix of cucumber, cherry tomatoes, and Kalamata olives.",
        ],
    },
]



def init_db():
    os.makedirs(AVATARS_DIR, exist_ok=True)
    conn = sqlite3.connect("fitlog.db")
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fullname TEXT,
            age INTEGER,
            email TEXT UNIQUE,
            password TEXT,
            height INTEGER,
            weight INTEGER,
            goal TEXT,
            is_athlete TEXT,
            avatar_path TEXT,
            bio TEXT
        )
    ''')
    cursor.execute("PRAGMA table_info(users)")
    coloane_existente = {row[1] for row in cursor.fetchall()}
    if "avatar_path" not in coloane_existente:
        cursor.execute("ALTER TABLE users ADD COLUMN avatar_path TEXT")
    if "bio" not in coloane_existente:
        cursor.execute("ALTER TABLE users ADD COLUMN bio TEXT")

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS workouts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            workout_date TEXT UNIQUE,
            workout_type TEXT DEFAULT 'Workout',
            done INTEGER DEFAULT 1
        )
    ''')
    cursor.execute("PRAGMA table_info(workouts)")
    coloane_workouts = {row[1] for row in cursor.fetchall()}
    if "workout_type" not in coloane_workouts:
        cursor.execute("ALTER TABLE workouts ADD COLUMN workout_type TEXT DEFAULT 'Workout'")

    conn.commit()
    conn.close()


def salveaza_antrenament_detaliat(data_str, workout_type="Workout", activ=True):
    conn = sqlite3.connect("fitlog.db")
    cursor = conn.cursor()
    if activ:
        cursor.execute(
            """
            INSERT INTO workouts (workout_date, workout_type, done)
            VALUES (?, ?, 1)
            ON CONFLICT(workout_date) DO UPDATE SET
                workout_type = excluded.workout_type,
                done = 1
            """,
            (data_str, workout_type or "Workout")
        )
    else:
        cursor.execute("DELETE FROM workouts WHERE workout_date = ?", (data_str,))
    conn.commit()
    conn.close()


class NotificareAntrenamentDialog(QDialog):
    def __init__(self, tip_antrenament: str, data_qdate: QDate, parent=None):
        super().__init__(parent)
        self.setWindowFlags(Qt.WindowType.Dialog | Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setModal(True)
        self.setFixedSize(316, 265)

        outer_layout = QVBoxLayout(self)
        outer_layout.setContentsMargins(8, 8, 8, 12)

        card = QWidget()
        card.setObjectName("notif_card")
        card.setStyleSheet(
            "#notif_card {"
            "    background-color: white;"
            "    border: 2px solid #1A1A1A;"
            "    border-radius: 22px;"
            "}"
        )
        card_shadow = QGraphicsDropShadowEffect(card)
        card_shadow.setBlurRadius(18)
        card_shadow.setOffset(0, 6)
        card_shadow.setColor(QColor(0, 0, 0, 95))
        card.setGraphicsEffect(card_shadow)

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(20, 18, 20, 20)
        card_layout.setSpacing(10)

        badge = QLabel("✓")
        badge.setFixedSize(54, 54)
        badge.setAlignment(Qt.AlignmentFlag.AlignCenter)
        badge.setStyleSheet(
            "background-color: #FF5CA8;"
            "color: white;"
            "border: 2px solid #1A1A1A;"
            "border-radius: 27px;"
            "font-size: 26px;"
            "font-weight: bold;"
            "font-family: Segoe UI;"
        )
        card_layout.addWidget(badge, alignment=Qt.AlignmentFlag.AlignHCenter)

        lbl_titlu = QLabel("Workout Logged!")
        lbl_titlu.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lbl_titlu.setStyleSheet(
            "color: #1A1A1A;"
            "font-size: 21px;"
            "font-weight: bold;"
            "font-family: Segoe UI;"
            "background: transparent;"
        )
        card_layout.addWidget(lbl_titlu)

        lbl_grupa = QLabel(tip_antrenament)
        lbl_grupa.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lbl_grupa.setStyleSheet(
            "color: #FF5CA8;"
            "background-color: #FFF0F7;"
            "border: 1px solid #FFB6D9;"
            "border-radius: 12px;"
            "padding: 4px 14px;"
            "font-size: 16px;"
            "font-weight: bold;"
            "font-family: Segoe UI;"
        )
        card_layout.addWidget(lbl_grupa, alignment=Qt.AlignmentFlag.AlignHCenter)

        lbl_data = QLabel(f"Added to your calendar for\n{data_qdate.toString('dddd, dd MMM yyyy')}")
        lbl_data.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lbl_data.setWordWrap(True)
        lbl_data.setStyleSheet(
            "color: #555555;"
            "font-size: 13px;"
            "font-weight: bold;"
            "font-family: Segoe UI;"
            "background: transparent;"
        )
        card_layout.addWidget(lbl_data)

        card_layout.addSpacing(4)

        btn_ok = QPushButton("Awesome!")
        btn_ok.setFixedHeight(38)
        btn_ok.setFixedWidth(150)
        btn_ok.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_ok.setStyleSheet(
            "QPushButton {"
            "    color: white;"
            "    background-color: black;"
            "    border: none;"
            "    border-radius: 19px;"
            "    font-size: 15px;"
            "    font-weight: bold;"
            "    font-family: Segoe UI;"
            "}"
            "QPushButton:hover {"
            "    background-color: #FF5CA8;"
            "}"
        )
        btn_shadow = QGraphicsDropShadowEffect(btn_ok)
        btn_shadow.setBlurRadius(0)
        btn_shadow.setOffset(0, 4)
        btn_shadow.setColor(QColor(85, 85, 85))
        btn_ok.setGraphicsEffect(btn_shadow)
        btn_ok.clicked.connect(self.accept)

        card_layout.addWidget(btn_ok, alignment=Qt.AlignmentFlag.AlignHCenter)
        outer_layout.addWidget(card)

        if parent is not None:
            parent_geo = parent.frameGeometry()
            self.move(
                parent_geo.center().x() - self.width() // 2,
                parent_geo.center().y() - self.height() // 2
            )


def fixeaza_antrenament_in_calendar(parent_widget, tip_antrenament: str, target_date: QDate = None):
    data_qdate = target_date if (target_date and target_date.isValid()) else QDate.currentDate()
    data_iso = data_qdate.toString(Qt.DateFormat.ISODate)
    salveaza_antrenament_detaliat(data_iso, workout_type=tip_antrenament, activ=True)
    dialog = NotificareAntrenamentDialog(
        tip_antrenament=tip_antrenament,
        data_qdate=data_qdate,
        parent=parent_widget
    )
    dialog.exec()


def hash_password(password):
    return hashlib.sha256(password.encode('utf-8')).hexdigest()


def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return re.match(pattern, email) is not None


def creeaza_buton_meniu_roz(text: str) -> QPushButton:
    btn = QPushButton(text)
    btn.setFixedHeight(50)
    btn.setFixedWidth(200)
    btn.setCursor(Qt.CursorShape.PointingHandCursor)
    btn.setStyleSheet(
        "QPushButton{"
        "background-color: white;"
        "border: none;"
        "border-radius: 25px;"
        "font-size: 25px;"
        "font-family: Segoe UI;"
        "font-weight: bold;"
        "}"
        "QPushButton:hover{"
        "color: white;"
        "background-color: black;"
        "}"
    )
    shadow = QGraphicsDropShadowEffect()
    shadow.setBlurRadius(0)
    shadow.setOffset(0, 5)
    shadow.setColor(QColor(85, 85, 85))
    btn.setGraphicsEffect(shadow)
    return btn


def incarca_pixmap_preparat(image_file: str, width: int, height: int) -> QPixmap:
    cale = rezolva_cale_imagine(image_file)
    canvas = QPixmap(width, height)
    canvas.fill(Qt.GlobalColor.transparent)

    painter = QPainter(canvas)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)

    rect = QRectF(0, 0, width, height)
    path = QPainterPath()
    path.addRoundedRect(rect, 14, 14)
    painter.setClipPath(path)

    sursa = QPixmap(cale) if cale and os.path.exists(cale) else QPixmap()
    if not sursa.isNull():
        scalata = sursa.scaled(
            width,
            height,
            Qt.AspectRatioMode.KeepAspectRatioByExpanding,
            Qt.TransformationMode.SmoothTransformation
        )
        x = (width - scalata.width()) // 2
        y = (height - scalata.height()) // 2
        painter.drawPixmap(x, y, scalata)
    else:
        painter.fillRect(rect, QColor("#F3E8EE"))
        painter.setClipping(False)
        painter.setPen(QPen(QColor("#555555"), 1.5, Qt.PenStyle.DashLine))
        painter.drawRoundedRect(rect.adjusted(1, 1, -1, -1), 14, 14)

        painter.setPen(QColor("#444444"))
        font_titlu = QFont("Segoe UI", 12)
        font_titlu.setBold(True)
        painter.setFont(font_titlu)
        painter.drawText(
            QRectF(12, height * 0.32, width - 24, 28),
            Qt.AlignmentFlag.AlignCenter,
            "Adauga poza preparatului"
        )

        font_sub = QFont("Segoe UI", 10)
        painter.setFont(font_sub)
        painter.setPen(QColor("#777777"))
        painter.drawText(
            QRectF(12, height * 0.52, width - 24, 24),
            Qt.AlignmentFlag.AlignCenter,
            os.path.basename(image_file) if image_file else "fisier_imagine.jpg"
        )

    if not sursa.isNull():
        painter.setClipping(False)

    painter.setPen(QPen(QColor("#222222"), 1.2))
    painter.drawRoundedRect(rect.adjusted(0.6, 0.6, -0.6, -0.6), 14, 14)
    painter.end()

    return canvas


class CardPreparat(QWidget):
    clicked = pyqtSignal(dict)

    def __init__(self, recipe: dict, parent=None):
        super().__init__(parent)
        self.recipe = recipe
        self.setObjectName("card_preparat")
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setStyleSheet(
            "#card_preparat {"
            "    background-color: white;"
            "    border: 1px solid black;"
            "    border-radius: 16px;"
            "}"
            "#card_preparat:hover {"
            "    background-color: #FFF5FA;"
            "    border: 2px solid #FF5CA8;"
            "}"
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 12)
        layout.setSpacing(8)

        self.lbl_poza = QLabel()
        self.lbl_poza.setFixedSize(256, 160)
        self.lbl_poza.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_poza.setStyleSheet("background: transparent; border: none;")
        self.lbl_poza.setPixmap(
            incarca_pixmap_preparat(recipe.get("image_file", ""), 256, 160)
        )
        layout.addWidget(self.lbl_poza, alignment=Qt.AlignmentFlag.AlignHCenter)

        self.lbl_titlu = QLabel(recipe.get("title", ""))
        self.lbl_titlu.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_titlu.setWordWrap(True)
        self.lbl_titlu.setStyleSheet(
            "color: #1A1A1A;"
            "font-size: 14px;"
            "font-weight: bold;"
            "font-family: Segoe UI;"
            "background: transparent;"
            "border: none;"
        )
        layout.addWidget(self.lbl_titlu)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.clicked.emit(self.recipe)
        super().mousePressEvent(event)


class DetaliiPreparatPage(QMainWindow):
    def __init__(self, recipe: dict, nume_categorie: str = "Breakfast", fereastra_inapoi=None, current_user_email=None):
        super().__init__()
        self.recipe = recipe
        self.nume_categorie = nume_categorie
        self.fereastra_inapoi = fereastra_inapoi
        self.current_user_email = current_user_email

        titlu_preparat = recipe.get("title", "Recipe")
        self.setWindowTitle(f"Fitlog - {titlu_preparat}")
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)

        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(24, 15, 18, 30)

        layout = QVBoxLayout(widgetprincipal)
        layout.setSpacing(10)

        header_layout = QHBoxLayout()
        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)

        lbl_header = QLabel(self.nume_categorie)
        lbl_header.setStyleSheet(
            "color: white; font-size: 22px; font-weight: bold; font-family: Segoe UI;"
        )

        header_layout.addWidget(btn_back)
        header_layout.addStretch()
        header_layout.addWidget(lbl_header)
        header_layout.addStretch()
        header_layout.addSpacing(40)
        layout.addLayout(header_layout)

        card = QWidget()
        card.setObjectName("detalii_card")
        card.setStyleSheet(
            "#detalii_card {"
            "    background-color: white;"
            "    border: 1px solid black;"
            "    border-radius: 16px;"
            "}"
        )
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(14, 14, 14, 18)
        card_layout.setSpacing(10)

        lbl_titlu = QLabel(titlu_preparat)
        lbl_titlu.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lbl_titlu.setWordWrap(True)
        lbl_titlu.setStyleSheet(
            "color: #111111;"
            "font-size: 18px;"
            "font-weight: bold;"
            "font-family: Segoe UI;"
            "background: transparent;"
        )
        card_layout.addWidget(lbl_titlu)

        lbl_poza = QLabel()
        lbl_poza.setFixedSize(276, 175)
        lbl_poza.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lbl_poza.setStyleSheet("background: transparent;")
        lbl_poza.setPixmap(
            incarca_pixmap_preparat(recipe.get("image_file", ""), 276, 175)
        )
        card_layout.addWidget(lbl_poza, alignment=Qt.AlignmentFlag.AlignHCenter)

        calorii = recipe.get("calories", "")
        if calorii:
            lbl_cal = QLabel(f"Calories: {calorii}")
            lbl_cal.setAlignment(Qt.AlignmentFlag.AlignCenter)
            lbl_cal.setWordWrap(True)
            lbl_cal.setStyleSheet(
                "color: #FF5CA8;"
                "font-size: 14px;"
                "font-weight: bold;"
                "font-family: Segoe UI;"
                "background: #FFF0F7;"
                "border-radius: 10px;"
                "padding: 6px 10px;"
            )
            card_layout.addWidget(lbl_cal)

        lbl_ingr_titlu = QLabel("Ingredients:")
        lbl_ingr_titlu.setStyleSheet(
            "color: #111111;"
            "font-size: 16px;"
            "font-weight: bold;"
            "font-family: Segoe UI;"
        )
        card_layout.addWidget(lbl_ingr_titlu)

        for ingr in recipe.get("ingredients", []):
            lbl_ingr = QLabel(f"• {ingr}")
            lbl_ingr.setWordWrap(True)
            lbl_ingr.setStyleSheet(
                "color: #2B2B2B;"
                "font-size: 13px;"
                "font-weight: bold;"
                "font-family: Segoe UI;"
                "padding-left: 4px;"
            )
            card_layout.addWidget(lbl_ingr)

        card_layout.addSpacing(4)

        lbl_prep_titlu = QLabel("Instructions:")
        lbl_prep_titlu.setStyleSheet(
            "color: #111111;"
            "font-size: 16px;"
            "font-weight: bold;"
            "font-family: Segoe UI;"
        )
        card_layout.addWidget(lbl_prep_titlu)

        for idx, pas in enumerate(recipe.get("instructions", []), start=1):
            lbl_pas = QLabel(f"{idx}. {pas}")
            lbl_pas.setWordWrap(True)
            lbl_pas.setStyleSheet(
                "color: #2B2B2B;"
                "font-size: 13px;"
                "font-weight: bold;"
                "font-family: Segoe UI;"
                "padding-left: 4px;"
            )
            card_layout.addWidget(lbl_pas)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(card)
        scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background: transparent;
            }
            QScrollBar:vertical {
                border: 1px solid rgba(255, 255, 255, 0.35);
                background: rgba(0, 0, 0, 0.25);
                width: 10px;
                margin: 2px 0px 2px 2px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical {
                background: white;
                min-height: 45px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical:hover {
                background: #FFB6D9;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        layout.addWidget(scroll)
        self.setCentralWidget(widgetprincipal)

    def go_back(self):
        if self.fereastra_inapoi:
            self.fereastra_inapoi.show()
            self.close()


class PaginaListaPreparate(QMainWindow):
    def __init__(self, nume_categorie: str, recipes: list, fereastra_inapoi=None, current_user_email=None):
        super().__init__()
        self.nume_categorie = nume_categorie
        self.recipes = recipes
        self.fereastra_inapoi = fereastra_inapoi
        self.current_user_email = current_user_email
        self.fereastra_detalii = None

        self.setWindowTitle(f"Fitlog - {nume_categorie}")
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)

        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(24, 15, 16, 30)

        layout = QVBoxLayout(widgetprincipal)
        layout.setSpacing(10)

        header_layout = QHBoxLayout()
        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)

        titlu = QLabel(nume_categorie)
        titlu.setStyleSheet(
            "color: white; font-size: 28px; font-weight: bold; font-family: Segoe UI;"
        )

        header_layout.addWidget(btn_back)
        header_layout.addStretch()
        header_layout.addWidget(titlu)
        header_layout.addStretch()
        header_layout.addSpacing(40)
        layout.addLayout(header_layout)

        list_container = QWidget()
        list_container.setStyleSheet("background: transparent;")
        list_layout = QVBoxLayout(list_container)
        list_layout.setContentsMargins(4, 4, 6, 10)
        list_layout.setSpacing(14)

        for recipe in self.recipes:
            card = CardPreparat(recipe)
            card.clicked.connect(self.deschide_preparat)
            list_layout.addWidget(card)

        list_layout.addStretch()

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(list_container)
        scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background: transparent;
            }
            QScrollBar:vertical {
                border: 1px solid rgba(255, 255, 255, 0.35);
                background: rgba(0, 0, 0, 0.25);
                width: 10px;
                margin: 2px 0px 2px 2px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical {
                background: white;
                min-height: 45px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical:hover {
                background: #FFB6D9;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        layout.addWidget(scroll)
        self.setCentralWidget(widgetprincipal)

    def deschide_preparat(self, recipe: dict):
        self.fereastra_detalii = DetaliiPreparatPage(
            recipe=recipe,
            nume_categorie=self.nume_categorie,
            fereastra_inapoi=self,
            current_user_email=self.current_user_email
        )
        self.fereastra_detalii.show()
        self.hide()

    def go_back(self):
        if self.fereastra_inapoi:
            self.fereastra_inapoi.show()
            self.close()


class SplashScreen(QWidget):
    def __init__(self, on_finished=None):
        super().__init__(None, Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)
        self.on_finished = on_finished
        self.setFixedSize(380, 720)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)

        self.setStyleSheet("background-color: #F9A8D4;")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.addStretch()

        self.badge = QLabel()
        self.badge.setFixedSize(176, 176)
        self.badge.setPixmap(self._build_fitlog_badge(176))
        layout.addWidget(self.badge, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addStretch()

        self.opacity_effect = QGraphicsOpacityEffect(self)
        self.opacity_effect.setOpacity(1.0)
        self.setGraphicsEffect(self.opacity_effect)

        QTimer.singleShot(400, self.start_fade_out)

    def _draw_dumbbell(self, painter: QPainter, cx: float, cy: float, angle: float, scale: float):
        painter.save()
        painter.translate(cx, cy)
        painter.rotate(angle)
        painter.scale(scale, scale)

        dumbbell_color = QColor("#E282B8")
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QBrush(dumbbell_color))

        painter.drawRoundedRect(QRectF(-34, -4, 68, 8), 4, 4)

        for x_pos in (-22, 14):
            painter.drawRoundedRect(QRectF(x_pos, -15, 8, 30), 3.5, 3.5)

        for x_pos in (-32, 24):
            painter.drawRoundedRect(QRectF(x_pos, -11, 7, 22), 3, 3)

        painter.restore()

    def _build_fitlog_badge(self, size: int) -> QPixmap:
        pm = QPixmap(size, size)
        pm.fill(Qt.GlobalColor.transparent)

        painter = QPainter(pm)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)

        rect = QRectF(6, 6, size - 12, size - 12)
        path = QPainterPath()
        path.addRoundedRect(rect, 22, 22)

        painter.fillPath(path, QBrush(QColor("#F9A8D4")))
        painter.setPen(QPen(QColor("#1A1A1A"), 2.2))
        painter.drawPath(path)

        painter.setClipPath(path)
        self._draw_dumbbell(painter, size * 0.52, size * 0.44, -34, 1.15)
        self._draw_dumbbell(painter, size * 0.48, size * 0.52, 34, 1.15)
        painter.setClipping(False)

        font = QFont("Segoe Script", 30)
        if not font.exactMatch():
            font = QFont("Brush Script MT", 32)
        if not font.exactMatch():
            font = QFont("Segoe UI", 28)
        font.setBold(True)
        font.setItalic(True)
        painter.setFont(font)

        text_rect = QRectF(10, size * 0.34, size - 20, 62)

        painter.setPen(QPen(QColor("#FFF0F7"), 3))
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            painter.drawText(text_rect.translated(dx, dy), Qt.AlignmentFlag.AlignCenter, "Fitlog")

        painter.setPen(QColor("#FFFFFF"))
        painter.drawText(text_rect, Qt.AlignmentFlag.AlignCenter, "Fitlog")

        painter.end()
        return pm

    def start_fade_out(self):
        self.anim = QPropertyAnimation(self.opacity_effect, b"opacity")
        self.anim.setDuration(150)
        self.anim.setStartValue(1.0)
        self.anim.setEndValue(0.0)
        self.anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        self.anim.finished.connect(self._finish)
        self.anim.start()

    def _finish(self):
        if callable(self.on_finished):
            self.on_finished()
        self.close()


class Upperbody(QMainWindow):
    def __init__(self, fereastra_upper=None, current_user_email=None, target_date=None):
        super().__init__()
        self.fereastra_upper = fereastra_upper
        self.current_user_email = current_user_email
        self.target_date = target_date or QDate.currentDate()
        self.setWindowTitle('Fitlog - UpperBody')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)

        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 5, 40, 70)
        layout = QVBoxLayout(widgetprincipal)
        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)

        header_layout.addStretch()

        layout.addLayout(header_layout)
        layout.addSpacing(50)
        Titlul = QLabel("Upper Body")
        Titlul.setStyleSheet("color: white; font-size: 40px; font-weight: bold; font-family: Segoe UI;")
        layout.addWidget(Titlul, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addSpacing(40)

        Chest = creeaza_buton_meniu_roz("Chest")
        Chest.clicked.connect(lambda: self.selecteaza_grupa("Chest"))
        layout.addWidget(Chest, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(20)

        Arms = creeaza_buton_meniu_roz("Arms")
        Arms.clicked.connect(lambda: self.selecteaza_grupa("Arms"))
        layout.addWidget(Arms, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(20)
        Shoulders = creeaza_buton_meniu_roz("Shoulders")
        Shoulders.clicked.connect(lambda: self.selecteaza_grupa("Shoulders"))
        layout.addWidget(Shoulders, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(20)
        Back = creeaza_buton_meniu_roz("Back")
        Back.clicked.connect(lambda: self.selecteaza_grupa("Back"))
        layout.addWidget(Back, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addSpacing(20)
        layout.addStretch()
        self.setCentralWidget(widgetprincipal)

    def selecteaza_grupa(self, grupa: str):
        fixeaza_antrenament_in_calendar(self, grupa, self.target_date)

    def go_back(self):
        if self.fereastra_upper:
            self.fereastra_upper.show()
            self.close()


class Lowerbody(QMainWindow):
    def __init__(self, fereastra_lower=None, current_user_email=None, target_date=None):
        super().__init__()
        self.fereastra_lower = fereastra_lower
        self.current_user_email = current_user_email
        self.target_date = target_date or QDate.currentDate()
        self.setWindowTitle('Fitlog - LowerBody')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)
        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 5, 40, 70)
        layout = QVBoxLayout(widgetprincipal)
        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)

        header_layout.addStretch()

        layout.addLayout(header_layout)
        layout.addSpacing(50)
        Titlul = QLabel("Lower Body")
        Titlul.setStyleSheet("color: white; font-size: 40px; font-weight: bold; font-family: Segoe UI;")
        layout.addWidget(Titlul, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addSpacing(40)
        Glutes = creeaza_buton_meniu_roz("Glutes")
        Glutes.clicked.connect(lambda: self.selecteaza_grupa("Glutes"))
        layout.addWidget(Glutes, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(20)

        Legs = creeaza_buton_meniu_roz("Legs")
        Legs.clicked.connect(lambda: self.selecteaza_grupa("Legs"))
        layout.addWidget(Legs, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(20)

        layout.addStretch()
        self.setCentralWidget(widgetprincipal)

    def selecteaza_grupa(self, grupa: str):
        fixeaza_antrenament_in_calendar(self, grupa, self.target_date)

    def go_back(self):
        if self.fereastra_lower:
            self.fereastra_lower.show()
            self.close()


class sport(QMainWindow):
    def __init__(self, fereastra_sport=None, current_user_email=None, target_date=None):
        super().__init__()
        self.fereastra_sport = fereastra_sport
        self.current_user_email = current_user_email
        self.target_date = target_date or QDate.currentDate()
        self.setWindowTitle('Fitlog - Sport')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)
        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 5, 40, 70)
        layout = QVBoxLayout(widgetprincipal)
        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)

        header_layout.addStretch()

        layout.addLayout(header_layout)
        layout.addSpacing(50)
        Question = QLabel("What would you like to do today?")
        Question.setStyleSheet("color: white; font-size: 32px; font-weight: bold; font-family: Segoe UI;")
        Question.setAlignment(Qt.AlignmentFlag.AlignCenter)
        Question.setWordWrap(True)
        layout.addWidget(Question)
        layout.addSpacing(40)
        UpperBody = creeaza_buton_meniu_roz("UpperBody")
        layout.addWidget(UpperBody, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(20)

        LowerBody = creeaza_buton_meniu_roz("LowerBody")
        layout.addWidget(LowerBody, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(20)
        Core = creeaza_buton_meniu_roz("Core")
        Core.clicked.connect(lambda: self.selecteaza_antrenament("Core"))
        layout.addWidget(Core, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(20)
        Cardio = creeaza_buton_meniu_roz("Cardio")
        Cardio.clicked.connect(lambda: self.selecteaza_antrenament("Cardio"))
        layout.addWidget(Cardio, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(20)
        layout.addStretch()
        UpperBody.clicked.connect(self.paginaupper)
        LowerBody.clicked.connect(self.paginalower)
        self.setCentralWidget(widgetprincipal)

    def selecteaza_antrenament(self, tip: str):
        fixeaza_antrenament_in_calendar(self, tip, self.target_date)

    def paginaupper(self):
        self.fereastranoua = Upperbody(
            fereastra_upper=self,
            current_user_email=self.current_user_email,
            target_date=self.target_date
        )
        self.fereastranoua.show()
        self.hide()

    def paginalower(self):
        self.fereastranoua = Lowerbody(
            fereastra_lower=self,
            current_user_email=self.current_user_email,
            target_date=self.target_date
        )
        self.fereastranoua.show()
        self.hide()

    def go_back(self):
        if self.fereastra_sport:
            self.fereastra_sport.show()
            self.close()


class PaginaMasaGoala(QMainWindow):
    def __init__(self, nume_masa: str, fereastra_inapoi=None, current_user_email=None):
        super().__init__()
        self.nume_masa = nume_masa
        self.fereastra_inapoi = fereastra_inapoi
        self.current_user_email = current_user_email
        self.setWindowTitle(f"Fitlog - {nume_masa}")
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)

        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 5, 40, 70)

        layout = QVBoxLayout(widgetprincipal)
        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)
        header_layout.addStretch()

        layout.addLayout(header_layout)
        layout.addStretch()
        self.setCentralWidget(widgetprincipal)

    def go_back(self):
        if self.fereastra_inapoi:
            self.fereastra_inapoi.show()
            self.close()


class BreakfastPage(PaginaListaPreparate):
    def __init__(self, fereastra_inapoi=None, current_user_email=None):
        super().__init__(
            nume_categorie="Breakfast",
            recipes=BREAKFAST_RECIPES,
            fereastra_inapoi=fereastra_inapoi,
            current_user_email=current_user_email
        )


class LunchPage(PaginaListaPreparate):
    def __init__(self, fereastra_inapoi=None, current_user_email=None):
        super().__init__(
            nume_categorie="Lunch",
            recipes=LUNCH_RECIPES,
            fereastra_inapoi=fereastra_inapoi,
            current_user_email=current_user_email
        )


class DinnerPage(PaginaListaPreparate):
    def __init__(self, fereastra_inapoi=None, current_user_email=None):
        super().__init__(
            nume_categorie="Dinner",
            recipes=DINNER_RECIPES,
            fereastra_inapoi=fereastra_inapoi,
            current_user_email=current_user_email
        )


class SnackPage(PaginaMasaGoala):
    def __init__(self, fereastra_inapoi=None, current_user_email=None):
        super().__init__("Snack", fereastra_inapoi=fereastra_inapoi, current_user_email=current_user_email)


class food(QMainWindow):
    def __init__(self, fereastra_food=None, current_user_email=None):
        super().__init__()
        self.fereastra_food = fereastra_food
        self.current_user_email = current_user_email
        self.setWindowTitle('Fitlog - Food')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)
        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 5, 40, 70)
        layout = QVBoxLayout(widgetprincipal)
        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)

        header_layout.addStretch()

        layout.addLayout(header_layout)
        layout.addSpacing(50)
        Question = QLabel("What part of the day is it?")
        Question.setStyleSheet("color: white; font-size: 32px; font-weight: bold; font-family: Segoe UI;")
        Question.setAlignment(Qt.AlignmentFlag.AlignCenter)
        Question.setWordWrap(True)
        layout.addWidget(Question)
        layout.addSpacing(40)

        Breakfast = creeaza_buton_meniu_roz("Breakfast")
        layout.addWidget(Breakfast, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addSpacing(20)

        Lunch = creeaza_buton_meniu_roz("Lunch")
        layout.addWidget(Lunch, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addSpacing(20)

        Dinner = creeaza_buton_meniu_roz("Dinner")
        layout.addWidget(Dinner, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addSpacing(20)

        Snack = creeaza_buton_meniu_roz("Snack")
        layout.addWidget(Snack, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addStretch()

        Breakfast.clicked.connect(self.deschide_breakfast)
        Lunch.clicked.connect(self.deschide_lunch)
        Dinner.clicked.connect(self.deschide_dinner)
        Snack.clicked.connect(self.deschide_snack)

        self.setCentralWidget(widgetprincipal)

    def deschide_breakfast(self):
        self.fereastranoua = BreakfastPage(fereastra_inapoi=self, current_user_email=self.current_user_email)
        self.fereastranoua.show()
        self.hide()

    def deschide_lunch(self):
        self.fereastranoua = LunchPage(fereastra_inapoi=self, current_user_email=self.current_user_email)
        self.fereastranoua.show()
        self.hide()

    def deschide_dinner(self):
        self.fereastranoua = DinnerPage(fereastra_inapoi=self, current_user_email=self.current_user_email)
        self.fereastranoua.show()
        self.hide()

    def deschide_snack(self):
        self.fereastranoua = SnackPage(fereastra_inapoi=self, current_user_email=self.current_user_email)
        self.fereastranoua.show()
        self.hide()

    def go_back(self):
        if self.fereastra_food:
            self.fereastra_food.show()
            self.close()


class PaginaCalendar(QMainWindow):
    def __init__(self, fereastra_inapoi=None, current_user_email=None):
        super().__init__()
        self.fereastra_inapoi = fereastra_inapoi
        self.current_user_email = current_user_email
        self.setWindowTitle('Fitlog - Calendar')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)

        azi = QDate.currentDate()
        self.current_year = azi.year()
        self.current_month = azi.month()
        self.selected_date = azi
        self.workout_dates = self.incarca_antrenamente()

        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(35, 40, 25, 45)
        layout = QVBoxLayout(widgetprincipal)
        layout.setSpacing(14)

        header_layout = QHBoxLayout()
        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)

        titlu = QLabel("Calendar")
        titlu.setStyleSheet(
            "color: white; font-size: 26px; font-weight: bold; font-family: Segoe UI;"
        )

        header_layout.addWidget(btn_back)
        header_layout.addStretch()
        header_layout.addWidget(titlu)
        header_layout.addStretch()
        header_layout.addSpacing(40)
        layout.addLayout(header_layout)

        calendar_card = QWidget()
        calendar_card.setObjectName("calendar_card")
        calendar_card.setStyleSheet(
            "#calendar_card {"
            "background-color: #EDEDED;"
            "border-radius: 18px;"
            "}"
        )
        layout_cal = QVBoxLayout(calendar_card)
        layout_cal.setContentsMargins(12, 14, 12, 16)
        layout_cal.setSpacing(10)

        header_cal = QHBoxLayout()
        btn_prev_month = QPushButton("←")
        btn_prev_month.setFixedSize(32, 28)
        btn_prev_month.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_prev_month.setStyleSheet(
            "QPushButton { color: #555555; font-size: 18px; font-weight: bold; background: transparent; border: none; }"
            "QPushButton:hover { color: black; }"
        )
        btn_prev_month.clicked.connect(self.luna_anterioara)

        self.lbl_luna = QLabel("")
        self.lbl_luna.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_luna.setStyleSheet(
            "color: #444444; font-size: 18px; font-weight: bold; font-family: Segoe UI;"
        )

        btn_next_month = QPushButton("→")
        btn_next_month.setFixedSize(32, 28)
        btn_next_month.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_next_month.setStyleSheet(
            "QPushButton { color: #555555; font-size: 18px; font-weight: bold; background: transparent; border: none; }"
            "QPushButton:hover { color: black; }"
        )
        btn_next_month.clicked.connect(self.luna_urmatoare)

        header_cal.addStretch()
        header_cal.addWidget(btn_prev_month)
        header_cal.addSpacing(12)
        header_cal.addWidget(self.lbl_luna)
        header_cal.addSpacing(12)
        header_cal.addWidget(btn_next_month)
        header_cal.addStretch()
        layout_cal.addLayout(header_cal)

        grid_zile = QGridLayout()
        grid_zile.setHorizontalSpacing(4)
        grid_zile.setVerticalSpacing(6)

        nume_zile = ["Mon", "Tues", "Wed", "Thr", "Fri", "Sat", "Sun"]
        for col in range(7):
            lbl_zi = QLabel(nume_zile[col])
            lbl_zi.setAlignment(Qt.AlignmentFlag.AlignCenter)
            lbl_zi.setStyleSheet(
                "color: #555555; font-size: 11px; font-weight: bold; font-family: Segoe UI;"
            )
            grid_zile.addWidget(lbl_zi, 0, col, alignment=Qt.AlignmentFlag.AlignCenter)

        self.celule_zile = []
        for row in range(6):
            for col in range(7):
                celula = QWidget()
                celula.setFixedSize(40, 44)
                celula_layout = QVBoxLayout(celula)
                celula_layout.setContentsMargins(0, 0, 0, 0)
                celula_layout.setSpacing(2)

                btn_zi = QPushButton("")
                btn_zi.setFixedSize(34, 32)
                btn_zi.setCursor(Qt.CursorShape.PointingHandCursor)
                btn_zi.clicked.connect(self.selecteaza_zi)

                bulina = QLabel()
                bulina.setFixedSize(6, 6)
                bulina.setStyleSheet(
                    "background-color: #FF5CA8;"
                    "border-radius: 3px;"
                )
                bulina.hide()

                celula_layout.addWidget(btn_zi, alignment=Qt.AlignmentFlag.AlignHCenter)
                celula_layout.addWidget(bulina, alignment=Qt.AlignmentFlag.AlignHCenter)

                grid_zile.addWidget(celula, row + 1, col, alignment=Qt.AlignmentFlag.AlignCenter)
                self.celule_zile.append({
                    "widget": celula,
                    "btn": btn_zi,
                    "bulina": bulina,
                    "data": None
                })

        layout_cal.addLayout(grid_zile)
        layout.addWidget(calendar_card)

        action_card = QWidget()
        action_card.setObjectName("action_card")
        action_card.setStyleSheet(
            "#action_card {"
            "background-color: #EDEDED;"
            "border-radius: 18px;"
            "}"
        )
        layout_act = QVBoxLayout(action_card)
        layout_act.setContentsMargins(16, 14, 16, 16)
        layout_act.setSpacing(8)

        self.lbl_data_selectata = QLabel("")
        self.lbl_data_selectata.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_data_selectata.setStyleSheet(
            "color: #333333; font-size: 16px; font-weight: bold; font-family: Segoe UI;"
        )

        self.lbl_tip_antrenament = QLabel("")
        self.lbl_tip_antrenament.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_tip_antrenament.setStyleSheet(
            "color: #FF5CA8; font-size: 14px; font-weight: bold; font-family: Segoe UI;"
        )
        self.lbl_tip_antrenament.hide()

        self.btn_marcheaza_antrenament = QPushButton("Mark workout done")
        self.btn_marcheaza_antrenament.setFixedHeight(42)
        self.btn_marcheaza_antrenament.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_marcheaza_antrenament.clicked.connect(self.comuta_antrenament)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 4)
        shadow.setColor(QColor(85, 85, 85))
        self.btn_marcheaza_antrenament.setGraphicsEffect(shadow)

        layout_act.addWidget(self.lbl_data_selectata)
        layout_act.addWidget(self.lbl_tip_antrenament)
        layout_act.addWidget(self.btn_marcheaza_antrenament)
        layout.addWidget(action_card)

        layout.addStretch()
        self.setCentralWidget(widgetprincipal)
        self.actualizeaza_calendar()

    def showEvent(self, event):
        super().showEvent(event)
        self.workout_dates = self.incarca_antrenamente()
        self.actualizeaza_calendar()

    def incarca_antrenamente(self):
        conn = sqlite3.connect("fitlog.db")
        cursor = conn.cursor()
        cursor.execute("SELECT workout_date, COALESCE(workout_type, 'Workout') FROM workouts WHERE done = 1")
        rows = cursor.fetchall()
        conn.close()
        return {r[0]: (r[1] or "Workout") for r in rows}

    def salveaza_antrenament(self, data_str, activ, workout_type="Workout"):
        salveaza_antrenament_detaliat(data_str, workout_type=workout_type, activ=activ)

    def actualizeaza_calendar(self):
        azi = QDate.currentDate()
        prima_zi_luna = QDate(self.current_year, self.current_month, 1)
        self.lbl_luna.setText(prima_zi_luna.toString("MMMM yyyy"))

        offset_start = prima_zi_luna.dayOfWeek() - 1
        zile_in_luna = prima_zi_luna.daysInMonth()

        for idx, celula_info in enumerate(self.celule_zile):
            btn = celula_info["btn"]
            bulina = celula_info["bulina"]
            zi_numar = idx - offset_start + 1

            if 1 <= zi_numar <= zile_in_luna:
                data_curenta = QDate(self.current_year, self.current_month, zi_numar)
                celula_info["data"] = data_curenta
                btn.setText(f"{zi_numar:02d}")
                btn.setEnabled(True)

                data_iso = data_curenta.toString(Qt.DateFormat.ISODate)
                are_antrenament = data_iso in self.workout_dates
                bulina.setVisible(are_antrenament)

                if data_curenta == self.selected_date:
                    btn.setStyleSheet(
                        "QPushButton {"
                        "background-color: #F26B6B;"
                        "color: white;"
                        "border: none;"
                        "border-radius: 8px;"
                        "font-size: 14px;"
                        "font-weight: bold;"
                        "font-family: Segoe UI;"
                        "}"
                    )
                elif data_curenta == azi:
                    btn.setStyleSheet(
                        "QPushButton {"
                        "background-color: transparent;"
                        "color: #F26B6B;"
                        "border: 1px solid #F26B6B;"
                        "border-radius: 8px;"
                        "font-size: 14px;"
                        "font-weight: bold;"
                        "font-family: Segoe UI;"
                        "}"
                    )
                else:
                    btn.setStyleSheet(
                        "QPushButton {"
                        "background-color: transparent;"
                        "color: #666666;"
                        "border: none;"
                        "border-radius: 8px;"
                        "font-size: 14px;"
                        "font-weight: bold;"
                        "font-family: Segoe UI;"
                        "}"
                        "QPushButton:hover {"
                        "background-color: #DFDFDF;"
                        "}"
                    )
            else:
                celula_info["data"] = None
                btn.setText("")
                btn.setEnabled(False)
                btn.setStyleSheet("background: transparent; border: none;")
                bulina.hide()

        self.actualizeaza_panou_actiune()

    def actualizeaza_panou_actiune(self):
        data_iso = self.selected_date.toString(Qt.DateFormat.ISODate)
        este_marcat = data_iso in self.workout_dates
        self.lbl_data_selectata.setText(self.selected_date.toString("dddd, dd MMM yyyy"))

        if este_marcat:
            tip = self.workout_dates[data_iso]
            self.lbl_tip_antrenament.setText(f"Workout: {tip}")
            self.lbl_tip_antrenament.show()
            self.btn_marcheaza_antrenament.setText(f"{tip} done ✓")
            self.btn_marcheaza_antrenament.setStyleSheet(
                "QPushButton {"
                "color: white;"
                "background-color: #FF5CA8;"
                "border: none;"
                "border-radius: 20px;"
                "font-size: 15px;"
                "font-family: Segoe UI;"
                "font-weight: bold;"
                "}"
                "QPushButton:hover {"
                "background-color: #E04890;"
                "}"
            )
        else:
            self.lbl_tip_antrenament.hide()
            self.btn_marcheaza_antrenament.setText("Mark workout done")
            self.btn_marcheaza_antrenament.setStyleSheet(
                "QPushButton {"
                "color: white;"
                "background-color: black;"
                "border: none;"
                "border-radius: 20px;"
                "font-size: 15px;"
                "font-family: Segoe UI;"
                "font-weight: bold;"
                "}"
                "QPushButton:hover {"
                "background-color: #2B2B2B;"
                "}"
            )

    def selecteaza_zi(self):
        buton_apasat = self.sender()
        for celula_info in self.celule_zile:
            if celula_info["btn"] is buton_apasat and celula_info["data"] is not None:
                self.selected_date = celula_info["data"]
                self.actualizeaza_calendar()
                break

    def comuta_antrenament(self):
        data_iso = self.selected_date.toString(Qt.DateFormat.ISODate)
        if data_iso in self.workout_dates:
            del self.workout_dates[data_iso]
            self.salveaza_antrenament(data_iso, False)
        else:
            self.workout_dates[data_iso] = "Workout"
            self.salveaza_antrenament(data_iso, True, workout_type="Workout")
        self.actualizeaza_calendar()

    def luna_anterioara(self):
        if self.current_month == 1:
            self.current_month = 12
            self.current_year -= 1
        else:
            self.current_month -= 1
        self.actualizeaza_calendar()

    def luna_urmatoare(self):
        if self.current_month == 12:
            self.current_month = 1
            self.current_year += 1
        else:
            self.current_month += 1
        self.actualizeaza_calendar()

    def go_back(self):
        if self.fereastra_inapoi:
            self.fereastra_inapoi.show()
            self.close()


class PaginaProgres(QMainWindow):
    def __init__(self, fereastra_inapoi=None, current_user_email=None):
        super().__init__()
        self.fereastra_inapoi = fereastra_inapoi
        self.current_user_email = current_user_email
        self.setWindowTitle('Fitlog - Progress')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)

        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(35, 25, 27, 35)

        layout = QVBoxLayout(widgetprincipal)
        layout.setSpacing(12)

        header_layout = QHBoxLayout()
        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)

        titlu = QLabel("Progress")
        titlu.setStyleSheet(
            "color: white; font-size: 26px; font-weight: bold; font-family: Segoe UI;"
        )

        header_layout.addWidget(btn_back)
        header_layout.addStretch()
        header_layout.addWidget(titlu)
        header_layout.addStretch()
        header_layout.addSpacing(40)
        layout.addLayout(header_layout)

        summary_card = QWidget()
        summary_card.setObjectName("summary_card")
        summary_card.setStyleSheet(
            "#summary_card {"
            "background-color: #EDEDED;"
            "border-radius: 16px;"
            "}"
        )
        summary_layout = QHBoxLayout(summary_card)
        summary_layout.setContentsMargins(14, 12, 14, 12)
        summary_layout.setSpacing(10)

        self.lbl_total_antrenamente = QLabel("0 workouts")
        self.lbl_total_antrenamente.setStyleSheet(
            "color: #222222; font-size: 16px; font-weight: bold; font-family: Segoe UI;"
        )

        self.lbl_total_saptamani = QLabel("0 weeks")
        self.lbl_total_saptamani.setStyleSheet(
            "color: #FF5CA8; font-size: 15px; font-weight: bold; font-family: Segoe UI;"
        )

        summary_layout.addWidget(self.lbl_total_antrenamente)
        summary_layout.addStretch()
        summary_layout.addWidget(self.lbl_total_saptamani)
        layout.addWidget(summary_card)

        self.list_container = QWidget()
        self.list_container.setStyleSheet("background: transparent;")
        self.list_layout = QVBoxLayout(self.list_container)
        self.list_layout.setContentsMargins(0, 0, 4, 0)
        self.list_layout.setSpacing(12)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(self.list_container)
        scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background: transparent;
            }
            QScrollBar:vertical {
                border: 1px solid rgba(255, 255, 255, 0.35);
                background: rgba(0, 0, 0, 0.25);
                width: 10px;
                margin: 2px 0px 2px 2px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical {
                background: white;
                min-height: 45px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical:hover {
                background: #FFB6D9;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        layout.addWidget(scroll)
        self.setCentralWidget(widgetprincipal)

        self.incarca_progres()

    def showEvent(self, event):
        super().showEvent(event)
        self.incarca_progres()

    def incarca_progres(self):
        while self.list_layout.count():
            item = self.list_layout.takeAt(0)
            w = item.widget()
            if w is not None:
                w.deleteLater()

        conn = sqlite3.connect("fitlog.db")
        cursor = conn.cursor()
        cursor.execute(
            "SELECT workout_date, COALESCE(workout_type, 'Workout') FROM workouts WHERE done = 1 ORDER BY workout_date DESC"
        )
        rows = cursor.fetchall()
        conn.close()

        saptamani = {}
        valide = 0

        for data_str, tip_antrenament in rows:
            qdate = QDate.fromString(data_str, Qt.DateFormat.ISODate)
            if not qdate.isValid():
                continue
            valide += 1
            luni = qdate.addDays(-(qdate.dayOfWeek() - 1))
            cheie_sapt = luni.toString(Qt.DateFormat.ISODate)
            duminica = luni.addDays(6)

            if cheie_sapt not in saptamani:
                saptamani[cheie_sapt] = {
                    "luni": luni,
                    "titlu": f"{luni.toString('dd MMM')} - {duminica.toString('dd MMM yyyy')}",
                    "zile": []
                }

            saptamani[cheie_sapt]["zile"].append({
                "qdate": qdate,
                "zi_text": qdate.toString("dddd, dd MMM"),
                "activitate": tip_antrenament or "Workout"
            })

        self.lbl_total_antrenamente.setText(
            f"{valide} {'workout' if valide == 1 else 'workouts'}"
        )
        self.lbl_total_saptamani.setText(
            f"{len(saptamani)} {'week' if len(saptamani) == 1 else 'weeks'}"
        )

        if not saptamani:
            empty_card = QWidget()
            empty_card.setObjectName("empty_card")
            empty_card.setStyleSheet(
                "#empty_card {"
                "background-color: white;"
                "border: 1px solid black;"
                "border-radius: 14px;"
                "}"
            )
            empty_layout = QVBoxLayout(empty_card)
            empty_layout.setContentsMargins(16, 20, 16, 20)
            lbl_empty = QLabel("No workouts marked yet.\nMark a day in Calendar to see your weekly progress here.")
            lbl_empty.setAlignment(Qt.AlignmentFlag.AlignCenter)
            lbl_empty.setWordWrap(True)
            lbl_empty.setStyleSheet(
                "color: #444444; font-size: 14px; font-weight: bold; font-family: Segoe UI;"
            )
            empty_layout.addWidget(lbl_empty)
            self.list_layout.addWidget(empty_card)
            self.list_layout.addStretch()
            return

        saptamani_ordonate = sorted(
            saptamani.values(),
            key=lambda s: s["luni"].toString(Qt.DateFormat.ISODate),
            reverse=True
        )

        for sapt in saptamani_ordonate:
            week_card = QWidget()
            week_card.setObjectName("week_card")
            week_card.setStyleSheet(
                "#week_card {"
                "background-color: white;"
                "border: 1px solid black;"
                "border-radius: 14px;"
                "}"
            )
            week_layout = QVBoxLayout(week_card)
            week_layout.setContentsMargins(14, 12, 14, 14)
            week_layout.setSpacing(8)

            header_week = QHBoxLayout()
            lbl_week = QLabel(sapt["titlu"])
            lbl_week.setStyleSheet(
                "color: black; font-size: 15px; font-weight: bold; font-family: Segoe UI;"
            )
            count_zile = len(sapt["zile"])
            lbl_count = QLabel(f"{count_zile} {'day' if count_zile == 1 else 'days'}")
            lbl_count.setStyleSheet(
                "color: #FF5CA8; font-size: 13px; font-weight: bold; font-family: Segoe UI;"
            )
            header_week.addWidget(lbl_week)
            header_week.addStretch()
            header_week.addWidget(lbl_count)
            week_layout.addLayout(header_week)

            zile_ordonate = sorted(
                sapt["zile"],
                key=lambda z: z["qdate"].toString(Qt.DateFormat.ISODate),
                reverse=True
            )

            for zi_item in zile_ordonate:
                row_widget = QWidget()
                row_widget.setStyleSheet(
                    "background-color: #F6F6F6;"
                    "border-radius: 10px;"
                )
                row_layout = QHBoxLayout(row_widget)
                row_layout.setContentsMargins(10, 8, 10, 8)
                row_layout.setSpacing(8)

                lbl_zi = QLabel(f"✓ {zi_item['zi_text']}")
                lbl_zi.setStyleSheet(
                    "color: #222222; font-size: 13px; font-weight: bold; font-family: Segoe UI;"
                )

                lbl_tip = QLabel(zi_item["activitate"])
                lbl_tip.setStyleSheet(
                    "color: white;"
                    "background-color: black;"
                    "border-radius: 8px;"
                    "padding: 3px 8px;"
                    "font-size: 12px;"
                    "font-weight: bold;"
                    "font-family: Segoe UI;"
                )

                row_layout.addWidget(lbl_zi)
                row_layout.addStretch()
                row_layout.addWidget(lbl_tip)
                week_layout.addWidget(row_widget)

            self.list_layout.addWidget(week_card)

        self.list_layout.addStretch()

    def go_back(self):
        if self.fereastra_inapoi:
            self.fereastra_inapoi.show()
            self.close()


class PaginaPoliticaAjutor(QMainWindow):
    def __init__(self, fereastra_inapoi=None, current_user_email=None):
        super().__init__()
        self.fereastra_inapoi = fereastra_inapoi
        self.current_user_email = current_user_email
        self.setWindowTitle('Fitlog - Help')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)

        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 5, 40, 70)
        layout = QVBoxLayout(widgetprincipal)
        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)
        header_layout.addStretch()

        layout.addLayout(header_layout)
        layout.addSpacing(35)

        card = QWidget()
        card.setObjectName('card')
        card.setStyleSheet(
            "#card{"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 10px;"
            "}"
        )
        layoutcard = QVBoxLayout(card)
        layoutcard.setContentsMargins(18, 20, 18, 20)

        titlu_help = QLabel("How can we help you?")
        titlu_help.setStyleSheet(
            "color: black;"
            "font-size: 24px;"
            "font-weight: bold;"
            "font-family: Segoe UI;"
        )
        titlu_help.setAlignment(Qt.AlignmentFlag.AlignCenter)
        titlu_help.setWordWrap(True)

        lbl_email = QLabel("Email:")
        lbl_email.setStyleSheet(
            "color: black;"
            "font-size: 20px;"
            "font-weight: bold;"
            "font-family: Segoe UI;"
        )

        self.email_help_text = QLineEdit()
        self.email_help_text.setPlaceholderText("Write your email")
        if self.current_user_email:
            self.email_help_text.setText(self.current_user_email)
        self.email_help_text.setFixedHeight(40)
        self.email_help_text.setStyleSheet(
            "QLineEdit{"
            "color: black;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 20px;"
            "padding: 0 15px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QLineEdit:focus{"
            "border: 1px solid pink;"
            "}"
        )

        lbl_problem = QLabel("Your problem:")
        lbl_problem.setStyleSheet(
            "color: black;"
            "font-size: 20px;"
            "font-weight: bold;"
            "font-family: Segoe UI;"
        )

        self.problem_help_text = QTextEdit()
        self.problem_help_text.setPlaceholderText("Write your problem")
        self.problem_help_text.setFixedHeight(130)
        self.problem_help_text.setStyleSheet(
            "QTextEdit{"
            "color: black;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 15px;"
            "padding: 10px 14px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QTextEdit:focus{"
            "border: 1px solid pink;"
            "}"
        )

        btn_send = QPushButton("Send")
        btn_send.setFixedHeight(40)
        btn_send.setFixedWidth(150)
        btn_send.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_send.setStyleSheet(
            "QPushButton{"
            "color: white;"
            "background-color: black;"
            "border: none;"
            "border-radius: 20px;"
            "font-size: 18px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QPushButton:hover{"
            "background-color: #2B2B2B;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        btn_send.setGraphicsEffect(shadow)
        btn_send.clicked.connect(self.trimite_ajutor)

        layoutcard.addWidget(titlu_help)
        layoutcard.addSpacing(18)
        layoutcard.addWidget(lbl_email)
        layoutcard.addWidget(self.email_help_text)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(lbl_problem)
        layoutcard.addWidget(self.problem_help_text)
        layoutcard.addSpacing(20)
        layoutcard.addWidget(btn_send, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addWidget(card)
        layout.addStretch()
        self.setCentralWidget(widgetprincipal)

    def trimite_ajutor(self):
        email_curat = self.email_help_text.text().strip()
        problema_curata = self.problem_help_text.toPlainText().strip()

        if email_curat == "" or problema_curata == "":
            QMessageBox.warning(self, "Error", "Please fill in both your email and your problem!")
            return

        if not is_valid_email(email_curat):
            QMessageBox.warning(self, "Error", "Please enter a valid email address!")
            return

        QMessageBox.information(self, "Sent", "Your message has been sent!")
        self.email_help_text.clear()
        self.problem_help_text.clear()

    def go_back(self):
        if self.fereastra_inapoi:
            self.fereastra_inapoi.show()
            self.close()


class PaginaCont(QMainWindow):
    def __init__(self, fereastra_inapoi=None, current_user_email=None):
        super().__init__()
        self.fereastra_inapoi = fereastra_inapoi
        self.current_user_email = current_user_email
        self.selected_avatar_path = None
        self.user_id = None

        self.setWindowTitle('Fitlog - Account')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)

        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(35, 10, 35, 35)

        layout = QVBoxLayout(widgetprincipal)
        layout.setSpacing(10)

        header_layout = QHBoxLayout()
        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)

        titlu = QLabel("Account")
        titlu.setStyleSheet(
            "color: white; font-size: 26px; font-weight: bold; font-family: Segoe UI;"
        )

        header_layout.addWidget(btn_back)
        header_layout.addStretch()
        header_layout.addWidget(titlu)
        header_layout.addStretch()
        header_layout.addSpacing(40)
        layout.addLayout(header_layout)

        card = QWidget()
        card.setObjectName("card")
        card.setStyleSheet(
            "#card {"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 14px;"
            "}"
        )
        layoutcard = QVBoxLayout(card)
        layoutcard.setContentsMargins(16, 16, 16, 18)
        layoutcard.setSpacing(10)

        avatar_row = QHBoxLayout()
        avatar_row.setSpacing(14)

        self.lbl_avatar = QLabel()
        self.lbl_avatar.setFixedSize(84, 84)
        self.lbl_avatar.setAlignment(Qt.AlignmentFlag.AlignCenter)
        avatar_row.addWidget(self.lbl_avatar)

        avatar_actions = QVBoxLayout()
        avatar_actions.setSpacing(6)

        self.lbl_nume_header = QLabel("User")
        self.lbl_nume_header.setStyleSheet(
            "color: black; font-size: 20px; font-weight: bold; font-family: Segoe UI;"
        )
        self.lbl_nume_header.setWordWrap(True)

        self.lbl_email_header = QLabel("")
        self.lbl_email_header.setStyleSheet(
            "color: #555555; font-size: 13px; font-weight: bold; font-family: Segoe UI;"
        )
        self.lbl_email_header.setWordWrap(True)

        btn_photo = QPushButton("Choose Photo")
        btn_photo.setFixedHeight(32)
        btn_photo.setFixedWidth(130)
        btn_photo.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_photo.setStyleSheet(
            "QPushButton {"
            "color: white;"
            "background-color: black;"
            "border: none;"
            "border-radius: 16px;"
            "font-size: 13px;"
            "font-weight: bold;"
            "font-family: Segoe UI;"
            "}"
            "QPushButton:hover {"
            "background-color: #2B2B2B;"
            "}"
        )
        btn_photo.clicked.connect(self.alege_poza)

        avatar_actions.addWidget(self.lbl_nume_header)
        avatar_actions.addWidget(self.lbl_email_header)
        avatar_actions.addWidget(btn_photo)
        avatar_row.addLayout(avatar_actions)
        layoutcard.addLayout(avatar_row)

        lbl_bio = QLabel("Description:")
        lbl_bio.setStyleSheet(
            "color: black; font-size: 17px; font-weight: bold; font-family: Segoe UI;"
        )
        layoutcard.addWidget(lbl_bio)

        self.bio_text = QTextEdit()
        self.bio_text.setPlaceholderText("Write something about yourself...")
        self.bio_text.setFixedHeight(75)
        self.bio_text.setStyleSheet(
            "QTextEdit {"
            "color: black;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 12px;"
            "padding: 8px 12px;"
            "font-size: 14px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QTextEdit:focus {"
            "border: 1px solid pink;"
            "}"
        )
        layoutcard.addWidget(self.bio_text)

        lbl_info = QLabel("Sign-in Details:")
        lbl_info.setStyleSheet(
            "color: black; font-size: 17px; font-weight: bold; font-family: Segoe UI;"
        )
        layoutcard.addWidget(lbl_info)

        info_box = QWidget()
        info_box.setObjectName("info_box")
        info_box.setStyleSheet(
            "#info_box {"
            "background-color: #F6F6F6;"
            "border: 1px solid #D5D5D5;"
            "border-radius: 12px;"
            "}"
        )
        info_layout = QGridLayout(info_box)
        info_layout.setContentsMargins(12, 10, 12, 10)
        info_layout.setVerticalSpacing(8)
        info_layout.setHorizontalSpacing(10)

        self.val_fullname = QLabel("-")
        self.val_age = QLabel("-")
        self.val_email = QLabel("-")
        self.val_height = QLabel("-")
        self.val_weight = QLabel("-")
        self.val_goal = QLabel("-")
        self.val_athlete = QLabel("-")

        campuri = [
            ("Full Name:", self.val_fullname),
            ("Age:", self.val_age),
            ("Email:", self.val_email),
            ("Height:", self.val_height),
            ("Weight:", self.val_weight),
            ("Goal:", self.val_goal),
            ("Athlete:", self.val_athlete),
        ]

        stil_cheie = "color: #444444; font-size: 14px; font-weight: bold; font-family: Segoe UI;"
        stil_valoare = "color: black; font-size: 14px; font-weight: bold; font-family: Segoe UI;"

        for idx, (eticheta, widget_val) in enumerate(campuri):
            lbl_cheie = QLabel(eticheta)
            lbl_cheie.setStyleSheet(stil_cheie)
            widget_val.setStyleSheet(stil_valoare)
            widget_val.setWordWrap(True)
            info_layout.addWidget(lbl_cheie, idx, 0, alignment=Qt.AlignmentFlag.AlignTop)
            info_layout.addWidget(widget_val, idx, 1, alignment=Qt.AlignmentFlag.AlignTop)

        layoutcard.addWidget(info_box)

        btn_save = QPushButton("Save Profile")
        btn_save.setFixedHeight(40)
        btn_save.setFixedWidth(165)
        btn_save.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_save.setStyleSheet(
            "QPushButton {"
            "color: white;"
            "background-color: black;"
            "border: none;"
            "border-radius: 20px;"
            "font-size: 16px;"
            "font-weight: bold;"
            "font-family: Segoe UI;"
            "}"
            "QPushButton:hover {"
            "background-color: #2B2B2B;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        btn_save.setGraphicsEffect(shadow)
        btn_save.clicked.connect(self.salveaza_profil)

        layoutcard.addSpacing(6)
        layoutcard.addWidget(btn_save, alignment=Qt.AlignmentFlag.AlignHCenter)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(card)
        scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background: transparent;
            }
            QScrollBar:vertical {
                border: none;
                background: rgba(0, 0, 0, 0.05);
                width: 4px;
                margin: 0px;
                border-radius: 2px;
            }
            QScrollBar::handle:vertical {
                background: rgba(0, 0, 0, 0.35);
                min-height: 30px;
                border-radius: 2px;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        layout.addWidget(scroll)
        self.setCentralWidget(widgetprincipal)

        self.incarca_date_utilizator()

    def incarca_date_utilizator(self):
        conn = sqlite3.connect("fitlog.db")
        cursor = conn.cursor()

        if self.current_user_email:
            cursor.execute('''
                SELECT id, fullname, age, email, height, weight, goal, is_athlete, avatar_path, bio
                FROM users WHERE email = ?
            ''', (self.current_user_email,))
        else:
            cursor.execute('''
                SELECT id, fullname, age, email, height, weight, goal, is_athlete, avatar_path, bio
                FROM users ORDER BY id DESC LIMIT 1
            ''')

        row = cursor.fetchone()
        conn.close()

        if row:
            (
                self.user_id,
                fullname,
                age,
                email,
                height,
                weight,
                goal,
                is_athlete,
                avatar_path,
                bio,
            ) = row
            self.current_user_email = email
            self.selected_avatar_path = avatar_path

            self.lbl_nume_header.setText(fullname or "User")
            self.lbl_email_header.setText(email or "")
            self.bio_text.setPlainText(bio or "")

            self.val_fullname.setText(fullname or "-")
            self.val_age.setText(f"{age} years" if age is not None else "-")
            self.val_email.setText(email or "-")
            self.val_height.setText(f"{height} cm" if height is not None else "-")
            self.val_weight.setText(f"{weight} kg" if weight is not None else "-")
            self.val_goal.setText(goal or "-")
            self.val_athlete.setText(is_athlete or "-")
        else:
            self.lbl_nume_header.setText("No account found")
            self.lbl_email_header.setText("Sign in or log in first")

        self.afiseaza_avatar(self.selected_avatar_path)

    def afiseaza_avatar(self, cale_poza):
        dimensiune = 84
        canvas = QPixmap(dimensiune, dimensiune)
        canvas.fill(Qt.GlobalColor.transparent)

        painter = QPainter(canvas)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        path = QPainterPath()
        path.addEllipse(2, 2, dimensiune - 4, dimensiune - 4)
        painter.setClipPath(path)

        if cale_poza and os.path.exists(cale_poza):
            sursa = QPixmap(cale_poza)
            if not sursa.isNull():
                scalata = sursa.scaled(
                    dimensiune,
                    dimensiune,
                    Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                    Qt.TransformationMode.SmoothTransformation
                )
                x = (dimensiune - scalata.width()) // 2
                y = (dimensiune - scalata.height()) // 2
                painter.drawPixmap(x, y, scalata)
        else:
            painter.fillRect(0, 0, dimensiune, dimensiune, QColor("#E6E6E6"))
            painter.setClipping(False)
            painter.setPen(QColor("#333333"))
            painter.setFont(QFont("Segoe UI Emoji", 28))
            painter.drawText(canvas.rect(), Qt.AlignmentFlag.AlignCenter, "👤")

        if cale_poza and os.path.exists(cale_poza):
            painter.setClipping(False)

        pen = QPen(QColor("black"))
        pen.setWidth(2)
        painter.setPen(pen)
        painter.drawEllipse(2, 2, dimensiune - 4, dimensiune - 4)
        painter.end()

        self.lbl_avatar.setPixmap(canvas)

    def alege_poza(self):
        cale_fisier, _ = QFileDialog.getOpenFileName(
            self,
            "Choose profile photo",
            BASE_DIR,
            "Images (*.png *.jpg *.jpeg *.bmp *.webp)"
        )
        if not cale_fisier:
            return

        os.makedirs(AVATARS_DIR, exist_ok=True)
        ext = os.path.splitext(cale_fisier)[1].lower() or ".png"
        nume_unic = f"user_{self.user_id if self.user_id else 'default'}{ext}"
        destinatie = os.path.join(AVATARS_DIR, nume_unic)

        sursa = QPixmap(cale_fisier)
        if sursa.isNull():
            QMessageBox.warning(self, "Error", "Could not load selected image!")
            return

        sursa.save(destinatie)
        self.selected_avatar_path = destinatie
        self.afiseaza_avatar(self.selected_avatar_path)

    def salveaza_profil(self):
        if not self.user_id:
            QMessageBox.warning(self, "Error", "No active user profile found to update!")
            return

        descriere = self.bio_text.toPlainText().strip()
        conn = sqlite3.connect("fitlog.db")
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE users SET avatar_path = ?, bio = ? WHERE id = ?",
            (self.selected_avatar_path, descriere, self.user_id)
        )
        conn.commit()
        conn.close()

        QMessageBox.information(self, "Saved", "Your profile photo and description have been saved!")

    def go_back(self):
        if self.fereastra_inapoi:
            self.fereastra_inapoi.show()
            self.close()


class paginadestart(QMainWindow):
    def __init__(self, fereastra_alege=None, current_user_email=None):
        super().__init__()
        self.fereastra_alege = fereastra_alege
        self.current_user_email = current_user_email
        self.setWindowTitle('Fitlog - Food/Sport')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)

        self.selected_date = QDate.currentDate()
        self.week_offset = 0
        self.zile_date = [QDate.currentDate() for _ in range(7)]

        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(35, 40, 35, 60)
        layout = QVBoxLayout(widgetprincipal)
        layout.addSpacing(25)

        pixmap_meniu = QPixmap(18, 18)
        pixmap_meniu.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pixmap_meniu)
        pen = QPen(QColor("#444444"))
        pen.setWidth(2)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        painter.setPen(pen)
        painter.drawLine(3, 4, 15, 4)
        painter.drawLine(3, 9, 15, 9)
        painter.drawLine(3, 14, 15, 14)
        painter.end()

        self.btn_meniu = QPushButton(widgetprincipal)
        self.btn_meniu.setIcon(QIcon(pixmap_meniu))
        self.btn_meniu.setIconSize(QSize(18, 18))
        self.btn_meniu.setGeometry(338, 12, 30, 30)
        self.btn_meniu.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_meniu.setStyleSheet(
            "QPushButton {"
            "    background-color: #F2F2F2;"
            "    border: 1px solid #CCCCCC;"
            "    border-radius: 9px;"
            "}"
            "QPushButton:hover {"
            "    background-color: #E0E0E0;"
            "}"
        )
        self.btn_meniu.clicked.connect(self.deschide_meniu)

        calendar_card = QWidget()
        calendar_card.setObjectName("calendar_card")
        calendar_card.setStyleSheet(
            "#calendar_card {"
            "background-color: #EDEDED;"
            "border-radius: 15px;"
            "}"
        )
        layout_cal = QVBoxLayout(calendar_card)
        layout_cal.setContentsMargins(10, 10, 10, 12)
        layout_cal.setSpacing(8)

        header_cal = QHBoxLayout()
        btn_prev_week = QPushButton("←")
        btn_prev_week.setFixedSize(30, 26)
        btn_prev_week.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_prev_week.setStyleSheet(
            "QPushButton { color: #555555; font-size: 18px; font-weight: bold; background: transparent; border: none; }"
            "QPushButton:hover { color: black; }"
        )
        btn_prev_week.clicked.connect(self.saptamana_anterioara)

        self.lbl_saptamana = QLabel("This week")
        self.lbl_saptamana.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_saptamana.setStyleSheet(
            "color: #555555; font-size: 17px; font-weight: bold; font-family: Segoe UI;"
        )

        btn_next_week = QPushButton("→")
        btn_next_week.setFixedSize(30, 26)
        btn_next_week.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_next_week.setStyleSheet(
            "QPushButton { color: #555555; font-size: 18px; font-weight: bold; background: transparent; border: none; }"
            "QPushButton:hover { color: black; }"
        )
        btn_next_week.clicked.connect(self.saptamana_urmatoare)

        header_cal.addStretch()
        header_cal.addWidget(btn_prev_week)
        header_cal.addSpacing(15)
        header_cal.addWidget(self.lbl_saptamana)
        header_cal.addSpacing(15)
        header_cal.addWidget(btn_next_week)
        header_cal.addStretch()

        layout_cal.addLayout(header_cal)

        grid_zile = QGridLayout()
        grid_zile.setHorizontalSpacing(4)
        grid_zile.setVerticalSpacing(4)

        nume_zile = ["Mon", "Tues", "Wed", "Thr", "Fri", "Sat", "Sun"]
        self.butoane_zile = []

        for i in range(7):
            lbl_zi = QLabel(nume_zile[i])
            lbl_zi.setAlignment(Qt.AlignmentFlag.AlignCenter)
            lbl_zi.setStyleSheet(
                "color: #555555; font-size: 11px; font-weight: bold; font-family: Segoe UI;"
            )
            grid_zile.addWidget(lbl_zi, 0, i, alignment=Qt.AlignmentFlag.AlignCenter)

            btn_zi = QPushButton("01")
            btn_zi.setFixedSize(34, 34)
            btn_zi.setCursor(Qt.CursorShape.PointingHandCursor)
            btn_zi.clicked.connect(self.selecteaza_data)
            grid_zile.addWidget(btn_zi, 1, i, alignment=Qt.AlignmentFlag.AlignCenter)
            self.butoane_zile.append(btn_zi)

        layout_cal.addLayout(grid_zile)
        self.actualizeaza_calendar()

        layout.addWidget(calendar_card)
        layout.addSpacing(20)

        textwelcome = QLabel("Welcome to your fitness journal!")
        textwelcome.setStyleSheet("color: white; font-size: 35px; font-weight: bold; font-family: Segoe UI;")
        textwelcome.setAlignment(Qt.AlignmentFlag.AlignCenter)
        textwelcome.setWordWrap(True)
        layout.addWidget(textwelcome)
        layout.addSpacing(25)
        textinterest = QLabel("Choose your interest")
        textinterest.setStyleSheet("color: white; font-size: 25px; font-weight: bold; font-family: Segoe UI;")
        layout.addWidget(textinterest, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addSpacing(20)
        Sport = creeaza_buton_meniu_roz("Sport")
        layout.addWidget(Sport, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(15)

        Food = creeaza_buton_meniu_roz("Food")
        layout.addWidget(Food, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addStretch()
        Sport.clicked.connect(self.meniusport)
        Food.clicked.connect(self.meniumancare)

        self.overlay = QPushButton(widgetprincipal)
        self.overlay.setGeometry(0, 0, 380, 720)
        self.overlay.setStyleSheet("background-color: rgba(0, 0, 0, 110); border: none;")
        self.overlay.clicked.connect(self.inchide_meniu)
        self.overlay.hide()

        self.sidebar = QWidget(widgetprincipal)
        self.sidebar.setObjectName("sidebar")
        self.sidebar.setGeometry(140, 0, 240, 720)
        self.sidebar.setStyleSheet(
            "#sidebar {"
            "    background-color: #F5F5F5;"
            "    border-top-left-radius: 22px;"
            "    border-bottom-left-radius: 22px;"
            "    border-left: 1px solid #CCCCCC;"
            "}"
        )
        sidebar_layout = QVBoxLayout(self.sidebar)
        sidebar_layout.setContentsMargins(20, 20, 20, 40)
        sidebar_layout.setSpacing(15)

        sidebar_header = QHBoxLayout()
        lbl_meniu = QLabel("Menu")
        lbl_meniu.setStyleSheet("color: #222222; font-size: 24px; font-weight: bold; font-family: Segoe UI;")
        sidebar_header.addWidget(lbl_meniu)
        sidebar_header.addStretch()

        btn_inchide = QPushButton("✕")
        btn_inchide.setFixedSize(36, 36)
        btn_inchide.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_inchide.setStyleSheet(
            "QPushButton {"
            "    color: #444444;"
            "    font-size: 18px;"
            "    font-weight: bold;"
            "    background-color: #E6E6E6;"
            "    border: none;"
            "    border-radius: 10px;"
            "}"
            "QPushButton:hover {"
            "    background-color: #D4D4D4;"
            "    color: black;"
            "}"
        )
        btn_inchide.clicked.connect(self.inchide_meniu)
        sidebar_header.addWidget(btn_inchide)

        sidebar_layout.addLayout(sidebar_header)
        sidebar_layout.addSpacing(15)

        stil_optiune_meniu = (
            "QPushButton {"
            "    background-color: white;"
            "    color: #222222;"
            "    border: 1px solid #DCDCDC;"
            "    border-radius: 14px;"
            "    padding: 12px 16px;"
            "    font-size: 17px;"
            "    font-weight: bold;"
            "    font-family: Segoe UI;"
            "    text-align: left;"
            "}"
            "QPushButton:hover {"
            "    background-color: pink;"
            "    color: white;"
            "    border: 1px solid black;"
            "}"
        )

        btn_opt_calendar = QPushButton("Calendar")
        btn_opt_calendar.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_opt_calendar.setStyleSheet(stil_optiune_meniu)
        btn_opt_calendar.clicked.connect(self.deschide_calendar)
        sidebar_layout.addWidget(btn_opt_calendar)

        btn_opt_progres = QPushButton("Progress")
        btn_opt_progres.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_opt_progres.setStyleSheet(stil_optiune_meniu)
        btn_opt_progres.clicked.connect(self.deschide_progres)
        sidebar_layout.addWidget(btn_opt_progres)

        btn_opt_politica = QPushButton("Help")
        btn_opt_politica.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_opt_politica.setStyleSheet(stil_optiune_meniu)
        btn_opt_politica.clicked.connect(self.deschide_politica)
        sidebar_layout.addWidget(btn_opt_politica)

        btn_opt_cont = QPushButton("Account")
        btn_opt_cont.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_opt_cont.setStyleSheet(stil_optiune_meniu)
        btn_opt_cont.clicked.connect(self.deschide_cont)
        sidebar_layout.addWidget(btn_opt_cont)

        sidebar_layout.addStretch()
        self.sidebar.hide()

        self.btn_meniu.raise_()
        self.setCentralWidget(widgetprincipal)

    def deschide_meniu(self):
        self.overlay.show()
        self.overlay.raise_()
        self.sidebar.show()
        self.sidebar.raise_()

    def inchide_meniu(self):
        self.sidebar.hide()
        self.overlay.hide()

    def deschide_calendar(self):
        self.inchide_meniu()
        self.fereastranoua = PaginaCalendar(fereastra_inapoi=self, current_user_email=self.current_user_email)
        self.fereastranoua.show()
        self.hide()

    def deschide_progres(self):
        self.inchide_meniu()
        self.fereastranoua = PaginaProgres(fereastra_inapoi=self, current_user_email=self.current_user_email)
        self.fereastranoua.show()
        self.hide()

    def deschide_politica(self):
        self.inchide_meniu()
        self.fereastranoua = PaginaPoliticaAjutor(fereastra_inapoi=self, current_user_email=self.current_user_email)
        self.fereastranoua.show()
        self.hide()

    def deschide_cont(self):
        self.inchide_meniu()
        self.fereastranoua = PaginaCont(fereastra_inapoi=self, current_user_email=self.current_user_email)
        self.fereastranoua.show()
        self.hide()

    def actualizeaza_calendar(self):
        azi = QDate.currentDate()
        luni_curenta = azi.addDays(-(azi.dayOfWeek() - 1))
        luni_afisata = luni_curenta.addDays(self.week_offset * 7)
        duminica_afisata = luni_afisata.addDays(6)

        if self.week_offset == 0:
            self.lbl_saptamana.setText("This week")
        else:
            self.lbl_saptamana.setText(f"{luni_afisata.toString('dd MMM')} - {duminica_afisata.toString('dd MMM')}")

        for i in range(7):
            data_zi = luni_afisata.addDays(i)
            self.zile_date[i] = data_zi
            btn = self.butoane_zile[i]
            btn.setText(data_zi.toString("dd"))

            if data_zi == self.selected_date:
                btn.setStyleSheet(
                    "QPushButton {"
                    "background-color: #F26B6B;"
                    "color: white;"
                    "border: none;"
                    "border-radius: 8px;"
                    "font-size: 16px;"
                    "font-weight: bold;"
                    "font-family: Segoe UI;"
                    "}"
                )
            elif data_zi == azi:
                btn.setStyleSheet(
                    "QPushButton {"
                    "background-color: transparent;"
                    "color: #F26B6B;"
                    "border: 1px solid #F26B6B;"
                    "border-radius: 8px;"
                    "font-size: 16px;"
                    "font-weight: bold;"
                    "font-family: Segoe UI;"
                    "}"
                )
            else:
                btn.setStyleSheet(
                    "QPushButton {"
                    "background-color: transparent;"
                    "color: #777777;"
                    "border: none;"
                    "border-radius: 8px;"
                    "font-size: 16px;"
                    "font-weight: bold;"
                    "font-family: Segoe UI;"
                    "}"
                    "QPushButton:hover {"
                    "background-color: #DFDFDF;"
                    "}"
                )

    def saptamana_anterioara(self):
        self.week_offset -= 1
        self.actualizeaza_calendar()

    def saptamana_urmatoare(self):
        self.week_offset += 1
        self.actualizeaza_calendar()

    def selecteaza_data(self):
        buton_apasat = self.sender()
        if buton_apasat in self.butoane_zile:
            idx = self.butoane_zile.index(buton_apasat)
            self.selected_date = self.zile_date[idx]
            self.actualizeaza_calendar()

    def meniusport(self):
        self.fereastranoua = sport(
            fereastra_sport=self,
            current_user_email=self.current_user_email,
            target_date=self.selected_date
        )
        self.fereastranoua.show()
        self.hide()

    def meniumancare(self):
        self.fereastranoua = food(fereastra_food=self, current_user_email=self.current_user_email)
        self.fereastranoua.show()
        self.hide()


class inregistrare2(QMainWindow):
    def __init__(self, user_data=None, fereastra_sign2=None):
        super().__init__()
        self.user_data = user_data or {}
        self.fereastra_sign2 = fereastra_sign2
        self.setWindowTitle('Fitlog - Sign in')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)
        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 5, 40, 70)
        layout = QVBoxLayout(widgetprincipal)
        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)

        header_layout.addStretch()
        textsignin = QLabel("Sign in")
        textsignin.setStyleSheet("color: white; font-size: 25px; font-weight: bold; font-family: Segoe UI;")
        header_layout.addWidget(textsignin)

        layout.addLayout(header_layout)

        layout.addSpacing(60)
        textpagina = QLabel("2/2")
        textpagina.setStyleSheet("color: white; font-size: 15px; font-weight: bold; font-family: Segoe UI;")
        layout.addWidget(textpagina, 0, alignment=Qt.AlignmentFlag.AlignRight)
        card = QWidget()
        card.setObjectName('card')
        card.setStyleSheet(
            "#card{"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 10px;"
            "}"
        )
        layoutcard = QVBoxLayout(card)
        Height = QLabel("Height:")
        Height.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )
        self.Heighttext = QLineEdit()
        self.Heighttext.setValidator(QIntValidator(1, 300, self))
        self.Heighttext.setPlaceholderText("Write...")
        self.Heighttext.setFixedHeight(40)
        self.Heighttext.setStyleSheet(
            "QLineEdit{"
            "color:gray;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 20px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QLineEdit::focus{"
            "border : 1px solid pink;"
            "}"
        )

        Weight = QLabel("Weight:")
        Weight.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )
        self.Weighttext = QLineEdit("")
        self.Weighttext.setValidator(QIntValidator(1, 300, self))
        self.Weighttext.setFixedHeight(40)
        self.Weighttext.setPlaceholderText("Write....")
        self.Weighttext.setStyleSheet(
            "QLineEdit{"
            "color:gray;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 20px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QLineEdit:focus{"
            "border : 1px solid pink;"
            "}"
        )
        Goal = QLabel("Goal:")
        Goal.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )
        self.sagetica1 = QComboBox()
        self.sagetica1.addItem("Get toned")
        self.sagetica1.addItem("Gain muscle and weight")
        self.sagetica1.addItem("Gain muscle and lose weight")
        self.sagetica1.setPlaceholderText("Choose")
        self.sagetica1.setFixedHeight(40)
        self.sagetica1.setStyleSheet(
            "QComboBox {"
            "    background-color: white;"
            "    color: black;"
            "    border: 1px solid black;"
            "    border-radius: 20px;"
            "    padding: 10px 15px;"
            "    font-size: 15px;"
            "    font-weight: bold;"
            "    font-family:Segoe UI;"
            "}"
            "QComboBox:hover {"
            "    border: 1px solid pink;"
            "}"
            "QComboBox::drop-down {"
            "    subcontrol-origin: padding;"
            "    subcontrol-position: top right;"
            "    width: 35px;"
            "    border-left: 1px solid white;"
            "}"
            "QComboBox QAbstractItemView {"
            "    background-color: pink;"
            "    color: black;"
            "    font-family: Segoe UI;"
            "    border: 1px solid white;"
            "    selection-background-color: pink;"
            "    selection-color: white;"
            "    outline: none;"
            "}"
        )
        question = QLabel("Are you an athlete?")
        question.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )

        self.sagetica2 = QComboBox()
        self.sagetica2.addItem("Yes")
        self.sagetica2.addItem("No")
        self.sagetica2.setPlaceholderText("Choose")
        self.sagetica2.setFixedHeight(40)
        self.sagetica2.setStyleSheet(
            "QComboBox {"
            "    background-color: white;"
            "    color: black;"
            "    border: 1px solid black;"
            "    border-radius: 20px;"
            "    padding: 10px 15px;"
            "    font-size: 15px;"
            "    font-weight: bold;"
            "    font-family:Segoe UI;"
            "}"
            "QComboBox:hover {"
            "    border: 1px solid pink;"
            "}"
            "QComboBox::drop-down {"
            "    subcontrol-origin: padding;"
            "    subcontrol-position: top right;"
            "    width: 35px;"
            "    border-left: 1px solid white;"
            "}"
            "QComboBox QAbstractItemView {"
            "    background-color: pink;"
            "    color: black;"
            "    font-family: Segoe UI;"
            "    border: 1px solid white;"
            "    selection-background-color: pink;"
            "    selection-color: white;"
            "    outline: none;"
            "}"
        )

        Createaccount = QPushButton("Create account")
        Createaccount.setFixedHeight(30)
        Createaccount.setFixedWidth(160)
        Createaccount.setStyleSheet(
            "QPushButton{"
            "color: white;"
            "background-color: black;"
            "border: none;"
            "border-radius: 15px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        Createaccount.setGraphicsEffect(shadow)

        layout.addWidget(card)
        layoutcard.addSpacing(5)
        layoutcard.addWidget(Height)
        layoutcard.addWidget(self.Heighttext)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(Weight)
        layoutcard.addWidget(self.Weighttext)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(Goal)
        layoutcard.addWidget(self.sagetica1)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(question)
        layoutcard.addWidget(self.sagetica2)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(Createaccount, alignment=Qt.AlignmentFlag.AlignHCenter)
        layoutcard.addSpacing(10)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(card)
        scroll.setStyleSheet("""
                            QScrollArea {
                                border: none;
                                background: transparent;
                            }
                            QScrollBar:vertical {
                                border: none;
                                background: rgba(0, 0, 0, 0.05);
                                width: 4px;                      
                                margin: 0px;
                                border-radius: 2px;
                            }

                            QScrollBar::handle:vertical {
                                background: rgba(0, 0, 0, 0.35);
                                min-height: 30px;
                                border-radius: 2px;
                            }

                            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                                height: 0px;
                            }
                        """)
        layout.addWidget(scroll)
        layout.addStretch()
        Createaccount.clicked.connect(self.paginadestart)
        self.setCentralWidget(widgetprincipal)

    def paginadestart(self):
        if self.Heighttext.text().strip() == "" or self.Weighttext.text().strip() == "" or self.sagetica1.currentIndex() == -1 or self.sagetica2.currentIndex() == -1:
            QMessageBox.warning(self, "Error", "Please fill in all fields!")
            return

        email_utilizator = self.user_data.get('email')

        try:
            conn = sqlite3.connect("fitlog.db")
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO users (fullname, age, email, password, height, weight, goal, is_athlete, avatar_path, bio)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, '', '')
            ''', (
                self.user_data.get('fullname'),
                int(self.user_data.get('age', 0)),
                email_utilizator,
                hash_password(self.user_data.get('password', '')),
                int(self.Heighttext.text()),
                int(self.Weighttext.text()),
                self.sagetica1.currentText(),
                self.sagetica2.currentText()
            ))
            conn.commit()
            conn.close()

            QMessageBox.information(self, "Success", "Account created successfully!")
            self.fereastranoua = paginadestart(fereastra_alege=self, current_user_email=email_utilizator)
            self.fereastranoua.show()
            self.hide()
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "Error", "An account with this email already exists!")

    def go_back(self):
        if self.fereastra_sign2:
            self.fereastra_sign2.show()
            self.close()


class inregistrare(QMainWindow):
    def __init__(self, fereastra_sign=None):
        super().__init__()
        self.fereastra_sign = fereastra_sign
        self.setWindowTitle('Fitlog - Sign in')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)
        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 4, 40, 70)
        layout = QVBoxLayout(widgetprincipal)
        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)

        header_layout.addStretch()

        textsignin = QLabel("Sign in")
        textsignin.setStyleSheet("color: white; font-size: 25px; font-weight: bold; font-family: Segoe UI;")
        header_layout.addWidget(textsignin)

        layout.addLayout(header_layout)
        layout.addSpacing(80)
        textpagina = QLabel("1/2")
        textpagina.setStyleSheet("color: white; font-size: 15px; font-weight: bold; font-family: Segoe UI;")
        layout.addWidget(textpagina, 0, alignment=Qt.AlignmentFlag.AlignRight)
        layout.addSpacing(0)
        card = QWidget()
        card.setObjectName('card')
        card.setStyleSheet(
            "#card{"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 10px;"
            "}"
        )
        layoutcard = QVBoxLayout(card)
        fullname = QLabel("Full Name:")
        fullname.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )
        self.fullnametext = QLineEdit()
        self.fullnametext.setPlaceholderText("Write...")
        self.fullnametext.setFixedHeight(40)
        self.fullnametext.setStyleSheet(
            "QLineEdit{"
            "color:gray;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 20px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QLineEdit::focus{"
            "border : 1px solid pink;"
            "}"
        )

        age = QLabel("Age:")
        age.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )
        self.agetext = QLineEdit("")
        self.agetext.setValidator(QIntValidator(1, 120, self))
        self.agetext.setFixedHeight(40)
        self.agetext.setPlaceholderText("Write....")
        self.agetext.setStyleSheet(
            "QLineEdit{"
            "color:gray;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 20px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QLineEdit:focus{"
            "border : 1px solid pink;"
            "}"
        )
        email = QLabel("Email:")
        email.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )
        self.emailtext = QLineEdit()
        self.emailtext.setPlaceholderText("Write...")
        self.emailtext.setFixedHeight(40)
        self.emailtext.setStyleSheet(
            "QLineEdit{"
            "color:gray;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 20px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QLineEdit::focus{"
            "border : 1px solid pink;"
            "}"
        )

        password = QLabel("Password:")
        password.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )

        self.passwordtext = QLineEdit("")
        self.passwordtext.setFixedHeight(40)
        self.passwordtext.setPlaceholderText("Write....")
        self.passwordtext.setStyleSheet(
            "QLineEdit{"
            "color:gray;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 20px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QLineEdit:focus{"
            "border : 1px solid pink;"
            "}"
        )
        self.passwordtext.setEchoMode(QLineEdit.EchoMode.Password)

        pixmap = QPixmap(24, 24)
        pixmap.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pixmap)
        painter.setFont(QFont("Segoe UI Emoji", 12))
        painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, "👁")
        painter.end()

        self.eye_logare = QAction(QIcon(pixmap), "", self.passwordtext)
        self.eye_logare.setCheckable(True)
        self.eye_logare.triggered.connect(self.arata_parola_logare)
        self.passwordtext.addAction(self.eye_logare, QLineEdit.ActionPosition.TrailingPosition)

        Next = QPushButton("Next")
        Next.setFixedHeight(30)
        Next.setFixedWidth(160)
        Next.setStyleSheet(
            "QPushButton{"
            "color: white;"
            "background-color: black;"
            "border: none;"
            "border-radius: 15px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        Next.setGraphicsEffect(shadow)

        layout.addWidget(card)
        layoutcard.addSpacing(5)
        layoutcard.addWidget(fullname)
        layoutcard.addWidget(self.fullnametext)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(age)
        layoutcard.addWidget(self.agetext)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(email)
        layoutcard.addWidget(self.emailtext)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(password)
        layoutcard.addWidget(self.passwordtext)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(Next, alignment=Qt.AlignmentFlag.AlignHCenter)
        layoutcard.addSpacing(10)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(card)
        scroll.setStyleSheet("""
                    QScrollArea {
                        border: none;
                        background: transparent;
                    }
                    QScrollBar:vertical {
                        border: none;
                        background: rgba(0, 0, 0, 0.05);
                        width: 4px;                      
                        margin: 0px;
                        border-radius: 2px;
                    }

                    QScrollBar::handle:vertical {
                        background: rgba(0, 0, 0, 0.35);
                        min-height: 30px;
                        border-radius: 2px;
                    }

                    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                        height: 0px;
                    }
                """)
        layout.addWidget(scroll)
        layout.addStretch()
        Next.clicked.connect(self.intrareinregistrare2)
        self.setCentralWidget(widgetprincipal)

    def arata_parola_logare(self, checked):
        if checked:
            self.passwordtext.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.passwordtext.setEchoMode(QLineEdit.EchoMode.Password)

    def intrareinregistrare2(self):
        fullname = self.fullnametext.text().strip()
        age = self.agetext.text().strip()
        email_curat = self.emailtext.text().strip()
        password = self.passwordtext.text().strip()

        if self.fullnametext.text().strip() == "" or self.agetext.text().strip() == "" or self.emailtext.text().strip() == "" or self.passwordtext.text().strip() == "":
            QMessageBox.warning(self, "Error", "Please fill in all fields!")
            return

        if not is_valid_email(email_curat):
            QMessageBox.warning(self, "Error", "Please enter a valid email address!")
            return

        conn = sqlite3.connect("fitlog.db")
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM users WHERE email = ?", (email_curat,))
        user_exist = cursor.fetchone()
        conn.close()

        if user_exist:
            QMessageBox.warning(self, "Error", "An account with this email already exists!")
            return

        user_data = {
            "fullname": fullname,
            "age": age,
            "email": email_curat,
            "password": password
        }
        self.fereastranoua = inregistrare2(user_data=user_data, fereastra_sign2=self)
        self.fereastranoua.show()
        self.hide()

    def go_back(self):
        if self.fereastra_sign:
            self.fereastra_sign.show()
            self.close()


class Parolanoua(QMainWindow):
    def __init__(self, user_email=None, fereastra_parola=None):
        super().__init__()
        self.user_email = user_email
        self.fereastra_parola = fereastra_parola
        self.setWindowTitle('Fitlog - Forgot your password')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)
        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 5, 40, 70)

        layout = QVBoxLayout(widgetprincipal)
        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)
        header_layout.addStretch()

        textlogin = QLabel("Code")
        textlogin.setStyleSheet("color: white; font-size: 25px; font-weight: bold; font-family: Segoe UI;")
        header_layout.addWidget(textlogin)

        layout.addLayout(header_layout)
        layout.addSpacing(150)
        card = QWidget()
        card.setObjectName('card')
        card.setStyleSheet(
            "#card{"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 10px;"
            "}"
        )
        layoutcard = QVBoxLayout(card)

        password1 = QLabel("New password:")
        password1.setStyleSheet(
            "color: black; font-size: 23px; font-weight: bold; font-family: Segoe UI;"
        )
        self.passwordtext1 = QLineEdit("")
        self.passwordtext1.setFixedHeight(40)
        self.passwordtext1.setPlaceholderText("Write....")
        self.passwordtext1.setStyleSheet(
            "QLineEdit{color:gray; background-color: white; border: 1px solid black; border-radius: 20px; font-size: 15px; font-family: Segoe UI; font-weight: bold;}"
            "QLineEdit:focus{border : 1px solid pink;}"
        )
        self.passwordtext1.setEchoMode(QLineEdit.EchoMode.Password)

        password2 = QLabel("Confirm new password:")
        password2.setStyleSheet(
            "color: black; font-size: 23px; font-weight: bold; font-family: Segoe UI;"
        )
        self.passwordtext2 = QLineEdit("")
        self.passwordtext2.setFixedHeight(40)
        self.passwordtext2.setPlaceholderText("Write....")
        self.passwordtext2.setStyleSheet(
            "QLineEdit{color:gray; background-color: white; border: 1px solid black; border-radius: 20px; font-size: 15px; font-family: Segoe UI; font-weight: bold;}"
            "QLineEdit:focus{border : 1px solid pink;}"
        )
        self.passwordtext2.setEchoMode(QLineEdit.EchoMode.Password)

        pixmap = QPixmap(24, 24)
        pixmap.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pixmap)
        painter.setFont(QFont("Segoe UI Emoji", 12))
        painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, "👁")
        painter.end()
        icon = QIcon(pixmap)

        self.eye_logare1 = QAction(icon, "", self.passwordtext1)
        self.eye_logare1.setCheckable(True)
        self.eye_logare1.triggered.connect(self.arata_parola_1)
        self.passwordtext1.addAction(self.eye_logare1, QLineEdit.ActionPosition.TrailingPosition)

        self.eye_logare2 = QAction(icon, "", self.passwordtext2)
        self.eye_logare2.setCheckable(True)
        self.eye_logare2.triggered.connect(self.arata_parola_2)
        self.passwordtext2.addAction(self.eye_logare2, QLineEdit.ActionPosition.TrailingPosition)

        Reset = QPushButton("Reset")
        Reset.setFixedHeight(40)
        Reset.setFixedWidth(150)
        Reset.setStyleSheet(
            "QPushButton{color: white; background-color: black; border: none; border-radius: 20px; font-size: 20px; font-family: Segoe UI; font-weight: bold;}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        Reset.setGraphicsEffect(shadow)

        layoutcard.addWidget(password1)
        layoutcard.addWidget(self.passwordtext1)
        layoutcard.addSpacing(20)
        layoutcard.addWidget(password2)
        layoutcard.addWidget(self.passwordtext2)
        layoutcard.addSpacing(20)
        layoutcard.addWidget(Reset, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addWidget(card)
        layout.addStretch()

        Reset.clicked.connect(self.reseteaza)
        self.setCentralWidget(widgetprincipal)

    def arata_parola_1(self, checked):
        if checked:
            self.passwordtext1.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.passwordtext1.setEchoMode(QLineEdit.EchoMode.Password)

    def arata_parola_2(self, checked):
        if checked:
            self.passwordtext2.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.passwordtext2.setEchoMode(QLineEdit.EchoMode.Password)

    def reseteaza(self):
        if self.passwordtext1.text().strip() == "" or self.passwordtext2.text().strip() == "":
            QMessageBox.warning(self, "Error", "Please fill in both password fields!")
            return
        if self.passwordtext1.text() != self.passwordtext2.text():
            QMessageBox.warning(self, "Error", "Passwords do not match!")
            return

        conn = sqlite3.connect("fitlog.db")
        cursor = conn.cursor()
        cursor.execute("UPDATE users SET password = ? WHERE email = ?", (hash_password(self.passwordtext1.text().strip()), self.user_email))
        conn.commit()
        conn.close()

        QMessageBox.information(self, "Success", "Password reset successfully!")
        self.fereastra_logare = logare(fereastra_anterioara=self)
        self.fereastra_logare.show()
        self.hide()

    def go_back(self):
        if self.fereastra_parola:
            self.fereastra_parola.show()
            self.close()


class Code(QMainWindow):
    def __init__(self, user_email=None, fereastra_send=None):
        super().__init__()
        self.user_email = user_email
        self.fereastra_send = fereastra_send
        self.setWindowTitle('Fitlog - Forgot your password')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)
        self.timp_ramas = 120
        self.timer = QTimer(self)
        self.timer.setInterval(1000)
        self.timer.timeout.connect(self.actualizeaza_cronometru)
        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 5, 40, 70)

        layout = QVBoxLayout(widgetprincipal)

        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)
        header_layout.addStretch()

        textlogin = QLabel("Code")
        textlogin.setStyleSheet("color: white; font-size: 25px; font-weight: bold; font-family: Segoe UI;")
        header_layout.addWidget(textlogin)

        layout.addLayout(header_layout)
        layout.addSpacing(120)
        card = QWidget()
        card.setObjectName('card')
        card.setStyleSheet(
            "#card{"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 10px;"
            "}"
        )
        layoutcard = QVBoxLayout(card)
        cod = QLabel("Enter your code:")
        cod.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )

        layoutcard.addWidget(cod)
        layoutcard.addSpacing(10)
        layout_code_boxes = QHBoxLayout()
        stil_liniuta = "QLineEdit { border: none; border-bottom: 3px solid black; font-size: 22px; font-weight: bold; background: transparent; } QLineEdit:focus { border-bottom: 3px solid pink; }"

        self.inputs = []
        for i in range(4):
            box = QLineEdit()
            box.setValidator(QIntValidator(0, 9, self))
            box.setFixedWidth(35)
            box.setFixedHeight(45)
            box.setMaxLength(1)
            box.setAlignment(Qt.AlignmentFlag.AlignCenter)
            box.setStyleSheet(stil_liniuta)
            box.installEventFilter(self)
            layout_code_boxes.addWidget(box)
            self.inputs.append(box)

        self.inputs[0].textChanged.connect(lambda t: self.inputs[1].setFocus() if t else None)
        self.inputs[1].textChanged.connect(lambda t: self.inputs[2].setFocus() if t else None)
        self.inputs[2].textChanged.connect(lambda t: self.inputs[3].setFocus() if t else None)

        layoutcard.addLayout(layout_code_boxes)
        layoutcard.addSpacing(15)
        self.label_timer = QLabel("02:00")
        self.label_timer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_timer.setStyleSheet(
            "color: #D32F2F;"
            "font-size: 20px;"
            "font-weight: bold;"
            "font-family: Segoe UI;"
        )
        layoutcard.addWidget(self.label_timer)
        intrebare = QPushButton("Resend code")
        intrebare.setCursor(Qt.CursorShape.PointingHandCursor)
        intrebare.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 16px; "
            "    font-family: 'Segoe UI'; "
            "    background: transparent; "
            "    border: none; "
            "    text-align: left; "
            "}"
            "QPushButton:hover {"
            "    color: blue; "
            "    text-decoration: underline; "
            "}"
        )
        intrebare.clicked.connect(self.resend_code)

        self.Verify = QPushButton("Verify")
        self.Verify.setFixedHeight(40)
        self.Verify.setFixedWidth(160)
        self.Verify.setStyleSheet(
            "QPushButton{color: white; background-color: black; border-radius: 15px; font-size: 15px; font-weight: bold; font-family: Segoe UI;}")

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        self.Verify.setGraphicsEffect(shadow)
        layoutcard.addWidget(intrebare, alignment=Qt.AlignmentFlag.AlignRight)
        layoutcard.addSpacing(20)
        layoutcard.addWidget(self.Verify, alignment=Qt.AlignmentFlag.AlignHCenter)
        layoutcard.addSpacing(10)
        layout.addWidget(card)
        layout.addStretch()
        self.Verify.clicked.connect(self.facemparolanoua)
        self.setCentralWidget(widgetprincipal)
        self.timer.start()

    def actualizeaza_cronometru(self):
        if self.timp_ramas > 0:
            self.timp_ramas -= 1
            minute = self.timp_ramas // 60
            secunde = self.timp_ramas % 60
            self.label_timer.setText(f"{minute:02d}:{secunde:02d}")
        else:
            self.timer.stop()
            self.label_timer.setText("Code expired!")
            self.Verify.setEnabled(False)

    def resend_code(self):
        self.timp_ramas = 120
        self.label_timer.setText("02:00")
        self.Verify.setEnabled(True)
        self.timer.start()

        for input_box in self.inputs:
            input_box.clear()
        self.inputs[0].setFocus()

    def eventFilter(self, source, event):
        if event.type() == QEvent.Type.KeyPress and event.key() == Qt.Key.Key_Backspace:
            if source in self.inputs:
                idx = self.inputs.index(source)
                if source.text() == "" and idx > 0:
                    self.inputs[idx - 1].setFocus()
                    self.inputs[idx - 1].clear()
                    return True
        return super().eventFilter(source, event)

    def facemparolanoua(self):
        if any(box.text().strip() == "" for box in self.inputs):
            QMessageBox.warning(self, "Error", "Please enter the full code!")
            return
        self.fereastranoua = Parolanoua(user_email=self.user_email, fereastra_parola=self)
        self.fereastranoua.show()
        self.hide()

    def go_back(self):
        if self.fereastra_send:
            self.fereastra_send.show()
            self.close()


class Uitareparola(QMainWindow):
    def __init__(self, fereastra_uitare=None):
        super().__init__()
        self.fereastra_uitare = fereastra_uitare
        self.setWindowTitle('Fitlog - Forgot your password')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)
        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 5, 40, 70)

        layout = QVBoxLayout(widgetprincipal)
        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)
        header_layout.addStretch()

        textlogin = QLabel("Code")
        textlogin.setStyleSheet("color: white; font-size: 25px; font-weight: bold; font-family: Segoe UI;")
        header_layout.addWidget(textlogin)

        layout.addLayout(header_layout)
        layout.addSpacing(140)
        card = QWidget()
        card.setObjectName('card')
        card.setStyleSheet(
            "#card{"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 10px;"
            "}"
        )
        layoutcard = QVBoxLayout(card)
        email = QLabel("Write your email to \nreceive a code:")
        email.setStyleSheet(
            "color: black;"
            " font-size: 20px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )
        self.emailtext = QLineEdit()
        self.emailtext.setPlaceholderText("Write...")
        self.emailtext.setFixedHeight(40)
        self.emailtext.setStyleSheet(
            "QLineEdit{"
            "color:gray;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 20px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QLineEdit::focus{"
            "border : 1px solid pink;"
            "}"
        )
        sendcode = QPushButton("Send Code")
        sendcode.setFixedHeight(40)
        sendcode.setFixedWidth(150)
        sendcode.setStyleSheet(
            "QPushButton{"
            "color: white;"
            "background-color: black;"
            "border: none;"
            "border-radius: 20px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        sendcode.setGraphicsEffect(shadow)
        layoutcard.addWidget(email)
        layoutcard.addWidget(self.emailtext)
        layoutcard.addSpacing(20)
        layoutcard.addWidget(sendcode, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addWidget(card)
        layout.addStretch()
        sendcode.clicked.connect(self.primirecod)
        self.setCentralWidget(widgetprincipal)

    def primirecod(self):
        email_curat = self.emailtext.text().strip()
        if email_curat == "":
            QMessageBox.warning(self, "Error", "Please enter your email address!")
            return

        conn = sqlite3.connect("fitlog.db")
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM users WHERE email = ?", (email_curat,))
        user_exist = cursor.fetchone()
        conn.close()

        if not user_exist:
            QMessageBox.warning(self, "Error", "No account found with this email!")
            return

        self.fereastranoua = Code(user_email=email_curat, fereastra_send=self)
        self.fereastranoua.show()
        self.hide()

    def go_back(self):
        if self.fereastra_uitare:
            self.fereastra_uitare.show()
            self.close()


class logare(QMainWindow):
    def __init__(self, fereastra_anterioara=None):
        super().__init__()
        self.fereastra_anterioara = fereastra_anterioara
        self.setWindowTitle('Fitlog - Log In')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)
        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 5, 40, 70)

        layout = QVBoxLayout(widgetprincipal)
        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)

        header_layout.addStretch()

        textlogin = QLabel("Log in")
        textlogin.setStyleSheet("color: white; font-size: 25px; font-weight: bold; font-family: Segoe UI;")
        header_layout.addWidget(textlogin)

        layout.addLayout(header_layout)
        layout.addSpacing(140)
        card = QWidget()
        card.setObjectName('card')
        card.setStyleSheet(
            "#card{"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 10px;"
            "}"
        )
        layoutcard = QVBoxLayout(card)
        email = QLabel("Email:")
        email.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )
        self.emailtext = QLineEdit()
        self.emailtext.setPlaceholderText("Write...")
        self.emailtext.setFixedHeight(40)
        self.emailtext.setStyleSheet(
            "QLineEdit{"
            "color:gray;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 20px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QLineEdit::focus{"
            "border : 1px solid pink;"
            "}"
        )

        password = QLabel("Password:")
        password.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )
        self.passwordtext = QLineEdit("")
        self.passwordtext.setFixedHeight(40)
        self.passwordtext.setPlaceholderText("Write....")
        self.passwordtext.setStyleSheet(
            "QLineEdit{"
            "color:gray;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 20px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QLineEdit:focus{"
            "border : 1px solid pink;"
            "}"
        )
        self.passwordtext.setEchoMode(QLineEdit.EchoMode.Password)

        pixmap = QPixmap(24, 24)
        pixmap.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pixmap)
        painter.setFont(QFont("Segoe UI Emoji", 12))
        painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, "👁")
        painter.end()

        self.eye_logare = QAction(QIcon(pixmap), "", self.passwordtext)
        self.eye_logare.setCheckable(True)
        self.eye_logare.triggered.connect(self.arata_parola_logare)
        self.passwordtext.addAction(self.eye_logare, QLineEdit.ActionPosition.TrailingPosition)

        intrebare = QPushButton("Forgot your password?")
        intrebare.setCursor(Qt.CursorShape.PointingHandCursor)
        intrebare.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 12px; "
            "    font-family: 'Segoe UI'; "
            "    background: transparent; "
            "    border: none; "
            "    text-align: left; "
            "}"
            "QPushButton:hover {"
            "    color: blue; "
            "    text-decoration: underline; "
            "}"
        )
        intrebare.clicked.connect(self.uitareparola)
        Getin = QPushButton("Get in")
        Getin.setFixedHeight(40)
        Getin.setFixedWidth(150)
        Getin.setStyleSheet(
            "QPushButton{"
            "color: white;"
            "background-color: black;"
            "border: none;"
            "border-radius: 20px;"
            "font-size: 20px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        Getin.setGraphicsEffect(shadow)

        layoutcard.addWidget(email)
        layoutcard.addWidget(self.emailtext)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(password)
        layoutcard.addWidget(self.passwordtext)
        layoutcard.addWidget(intrebare)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(Getin, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addWidget(card)
        layout.addStretch()
        Getin.clicked.connect(self.intrarecont)
        self.setCentralWidget(widgetprincipal)

    def arata_parola_logare(self, checked):
        if checked:
            self.passwordtext.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.passwordtext.setEchoMode(QLineEdit.EchoMode.Password)

    def intrarecont(self):
        email_curat = self.emailtext.text().strip()
        parola_introdusa = self.passwordtext.text().strip()

        if email_curat == "" or parola_introdusa == "":
            QMessageBox.warning(self, "Error", "Please enter your email and password!")
            return

        conn = sqlite3.connect("fitlog.db")
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM users WHERE email = ? AND password = ?", (email_curat, hash_password(parola_introdusa)))
        user = cursor.fetchone()
        conn.close()

        if user:
            self.fereastra_start = paginadestart(fereastra_alege=self, current_user_email=email_curat)
            self.fereastra_start.show()
            self.hide()
        else:
            QMessageBox.warning(self, "Error", "Invalid email or password!")

    def uitareparola(self):
        self.fereastra_uitare_parola = Uitareparola(fereastra_uitare=self)
        self.fereastra_uitare_parola.show()
        self.hide()

    def go_back(self):
        if self.fereastra_anterioara:
            self.fereastra_anterioara.show()
            self.close()


class primaclasa(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Fitlog')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)

        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 70, 40, 70)

        layout = QVBoxLayout(widgetprincipal)

        titlu = QLabel("Hello!")
        titlu.setStyleSheet("color: white; font-size: 50px; font-weight: bold; font-family: Segoe UI;")
        layout.addWidget(titlu, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addSpacing(30)

        signin = creeaza_buton_meniu_roz("Sign in")
        layout.addWidget(signin, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(15)

        login = creeaza_buton_meniu_roz("Log in")
        layout.addWidget(login, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(30)

        urare = QLabel("Be prepared to change your life!")
        urare.setStyleSheet("color: white; font-size: 35px; font-weight: bold; font-family: Segoe UI;")

        urare.setAlignment(Qt.AlignmentFlag.AlignCenter)
        urare.setWordWrap(True)

        layout.addWidget(urare)

        layout.addStretch()
        login.clicked.connect(self.intrarelogare)
        signin.clicked.connect(self.intrareinregistrare)
        self.setCentralWidget(widgetprincipal)

    def intrarelogare(self):
        self.fereastra_logare = logare(fereastra_anterioara=self)
        self.fereastra_logare.show()
        self.hide()

    def intrareinregistrare(self):
        self.fereastra_inregistrare = inregistrare(fereastra_sign=self)
        self.fereastra_inregistrare.show()
        self.hide()


if __name__ == "__main__":
    init_db()
    app = QApplication(sys.argv)
    app_principal = primaclasa()

    def arata_aplicatia():
        app_principal.show()

    splash = SplashScreen(on_finished=arata_aplicatia)
    splash.show()

    sys.exit(app.exec())