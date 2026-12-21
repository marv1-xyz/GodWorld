import os
import pygame
import random
import json

# --- 1. ЗАГРУЗКА И СОЗДАНИЕ ВНЕШНИХ ФАЙЛОВ gameGod.json И itemsGod.json ---
STARTER_RESOURCES = [
    {"id": "pine_wood",   "name": "Сосна",          "type": "wood",  "hp": 4,  "chance": 30, "req_tier": 0, "color": [165, 115, 65]},
    {"id": "oak_wood",    "name": "Дуб",            "type": "wood",  "hp": 7,  "chance": 20, "req_tier": 0, "color": [110, 68, 32]},
    {"id": "red_wood",    "name": "Красное дерево", "type": "wood",  "hp": 12, "chance": 10, "req_tier": 0, "color": [155, 45, 45]},
    {"id": "limestone",   "name": "Известняк",      "type": "stone", "hp": 8,  "chance": 20, "req_tier": 1, "color": [185, 185, 175]},
    {"id": "granite",     "name": "Гранит",         "type": "stone", "hp": 14, "chance": 14, "req_tier": 1, "color": [130, 125, 135]},
    {"id": "basalt",      "name": "Базальт",        "type": "stone", "hp": 20, "chance": 8,  "req_tier": 1, "color": [65, 68, 78]},
    {"id": "coal_ore",    "name": "Уголь",          "type": "ore",   "hp": 12, "chance": 10, "req_tier": 1, "color": [40, 42, 48]},
    {"id": "tin_ore",     "name": "Олово",          "type": "ore",   "hp": 18, "chance": 8,  "req_tier": 2, "color": [175, 195, 205]},
    {"id": "iron_ore",    "name": "Железо",         "type": "ore",   "hp": 24, "chance": 6,  "req_tier": 2, "color": [215, 155, 120]},
    {"id": "gold_ore",    "name": "Золото",         "type": "ore",   "hp": 36, "chance": 4,  "req_tier": 3, "color": [245, 205, 55]}
]

STARTER_ITEMS_DATA = {
    "crafted_items": [
        {"id": "wood_plank",   "name": "Доски",            "type": "plank",     "color": [195, 145, 85]},
        {"id": "stone_brick",  "name": "Тёсаный камень",   "type": "brick",     "color": [150, 155, 165]},
        {"id": "tin_ingot",    "name": "Оловянный слиток", "type": "ingot",     "color": [185, 205, 215]},
        {"id": "iron_ingot",   "name": "Железный слиток",  "type": "ingot",     "color": [220, 225, 235]},
        {"id": "gold_ingot",   "name": "Золотой слиток",   "type": "ingot",     "color": [250, 215, 60]},
        {
            "id": "tin_ring",
            "name": "Оловянное кольцо",
            "type": "accessory",
            "color": [185, 205, 215],
            "desc": "+2 Кирка | -1 Топор",
            "mods": {"pickaxe": 2, "axe": -1, "sword": 0}
        },
        {
            "id": "iron_amulet",
            "name": "Железный амулет",
            "type": "accessory",
            "color": [220, 225, 235],
            "desc": "+3 Топор | -1 Кирка",
            "mods": {"pickaxe": -1, "axe": 3, "sword": 0}
        },
        {
            "id": "gold_signet",
            "name": "Золотая печатка",
            "type": "accessory",
            "color": [250, 215, 60],
            "desc": "+5 Меч | -2 Кирка, -2 Топор",
            "mods": {"pickaxe": -2, "axe": -2, "sword": 5}
        }
    ],
    "smelt_recipes": [
        {"ore_id": "tin_ore",  "ingot_id": "tin_ingot",  "time": 2.5},
        {"ore_id": "iron_ore", "ingot_id": "iron_ingot", "time": 3.5},
        {"ore_id": "gold_ore", "ingot_id": "gold_ingot", "time": 4.5}
    ],
    "craft_recipes": {
        "pickaxe": [
            {"id": "wood_pickaxe",  "name": "Деревянная кирка", "tier": 1, "power": 2,  "cost": {"any_wood": 4}},
            {"id": "stone_pickaxe", "name": "Каменная кирка",   "tier": 2, "power": 4,  "cost": {"wood_plank": 2, "any_stone": 5}},
            {"id": "iron_pickaxe",  "name": "Железная кирка",   "tier": 3, "power": 7,  "cost": {"wood_plank": 2, "iron_ingot": 3, "tin_ingot": 1}},
            {"id": "gold_pickaxe",  "name": "Золотая кирка",    "tier": 4, "power": 12, "cost": {"wood_plank": 3, "gold_ingot": 3}}
        ],
        "axe": [
            {"id": "wood_axe",  "name": "Деревянный топор", "tier": 1, "power": 3,  "cost": {"any_wood": 3}},
            {"id": "stone_axe", "name": "Каменный топор",   "tier": 2, "power": 6,  "cost": {"wood_plank": 2, "any_stone": 4}},
            {"id": "iron_axe",  "name": "Железный топор",   "tier": 3, "power": 10, "cost": {"wood_plank": 2, "iron_ingot": 2, "tin_ingot": 1}},
            {"id": "gold_axe",  "name": "Золотой топор",    "tier": 4, "power": 16, "cost": {"wood_plank": 3, "gold_ingot": 2}}
        ],
        "sword": [
            {"id": "wood_sword",  "name": "Деревянный меч", "tier": 1, "power": 3,  "cost": {"any_wood": 3, "wood_plank": 1}},
            {"id": "stone_sword", "name": "Каменный меч",   "tier": 2, "power": 7,  "cost": {"wood_plank": 1, "stone_brick": 3}},
            {"id": "iron_sword",  "name": "Железный меч",   "tier": 3, "power": 14, "cost": {"wood_plank": 1, "iron_ingot": 3}},
            {"id": "gold_sword",  "name": "Золотой меч",    "tier": 4, "power": 24, "cost": {"wood_plank": 2, "gold_ingot": 3}}
        ],
        "mat": [
            {"result_id": "wood_plank",  "amount": 2, "desc": "Из 1 любого бревна -> 2 доски", "cost": {"any_wood": 1}},
            {"result_id": "stone_brick", "amount": 2, "desc": "Из 2 любого камня -> 2 блока",  "cost": {"any_stone": 2}}
        ],
        "acc": [
            {"result_id": "tin_ring",    "amount": 1, "desc": "+2 Кирка, -1 Топор (Оловянный слиток: 2)",     "cost": {"tin_ingot": 2}},
            {"result_id": "iron_amulet", "amount": 1, "desc": "+3 Топор, -1 Кирка (Железный слиток: 2)",      "cost": {"iron_ingot": 2}},
            {"result_id": "gold_signet", "amount": 1, "desc": "+5 Меч, -2 Кирка/Топор (Золотой слиток: 2)", "cost": {"gold_ingot": 2}}
        ]
    }
}

base_dir = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.getcwd()
res_json_path = os.path.join(base_dir, "gameGod.json")
items_json_path = os.path.join(base_dir, "itemsGod.json")
file_status = f"Базы: gameGod.json + itemsGod.json"

try:
    if not os.path.exists(res_json_path):
        with open(res_json_path, "w", encoding="utf-8") as file:
            json.dump(STARTER_RESOURCES, file, ensure_ascii=False, indent=4)

    with open(res_json_path, "r", encoding="utf-8-sig") as file:
        RESOURCES = json.load(file)

    if not RESOURCES or "id" not in RESOURCES[0]:
        RESOURCES = STARTER_RESOURCES
        with open(res_json_path, "w", encoding="utf-8") as file:
            json.dump(STARTER_RESOURCES, file, ensure_ascii=False, indent=4)
except Exception as err:
    RESOURCES = STARTER_RESOURCES
    file_status = f"Ошибка gameGod.json ({err}) — резерв"

try:
    if not os.path.exists(items_json_path):
        with open(items_json_path, "w", encoding="utf-8") as file:
            json.dump(STARTER_ITEMS_DATA, file, ensure_ascii=False, indent=4)

    with open(items_json_path, "r", encoding="utf-8-sig") as file:
        ITEMS_DB = json.load(file)
except Exception as err:
    ITEMS_DB = STARTER_ITEMS_DATA
    file_status = f"Ошибка itemsGod.json ({err}) — резерв"

CRAFTED_ITEMS = ITEMS_DB.get("crafted_items", STARTER_ITEMS_DATA["crafted_items"])
SMELT_RECIPES = ITEMS_DB.get("smelt_recipes", STARTER_ITEMS_DATA["smelt_recipes"])
CRAFT_RECIPES = ITEMS_DB.get("craft_recipes", STARTER_ITEMS_DATA["craft_recipes"])

# Быстрые словари по ID
ALL_ITEMS = RESOURCES + CRAFTED_ITEMS
ITEM_BY_ID = {item["id"]: item for item in ALL_ITEMS}
ITEM_NAMES = {item["id"]: item["name"] for item in ALL_ITEMS}
ITEM_TYPES = {item["id"]: item["type"] for item in ALL_ITEMS}
ACCESSORIES = {item["id"]: item for item in CRAFTED_ITEMS if item.get("type") == "accessory"}

# --- 2. ЗАПУСК ОКНА PYGAME ---
pygame.init()
WIDTH, HEIGHT = 1280, 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Кликер: Добыча, Печка и Верстак")
clock = pygame.time.Clock()

font_xs = pygame.font.Font(None, 21)
font_sm = pygame.font.Font(None, 24)
font_md = pygame.font.Font(None, 31)
font_lg = pygame.font.Font(None, 44)

BG_DAY = (30, 33, 42)
BG_NIGHT = (20, 22, 32)
PANEL_COLOR = (45, 49, 62)
SLOT_COLOR = (55, 60, 76)
BORDER_COLOR = (90, 96, 118)
WHITE = (255, 255, 255)
GOLD = (240, 200, 60)
ORANGE = (235, 120, 45)
RED = (210, 60, 60)
GREEN = (65, 185, 85)
BLUE = (65, 120, 190)
PURPLE = (145, 85, 200)

def shift_color(rgb, delta):
    return tuple(max(0, min(255, c + delta)) for c in rgb)

# --- 3. ГЕНЕРАТОР ИКОНОК ---
def create_icon(res_type, color, size=160):
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    s = size / 160.0
    c_main = tuple(color)
    c_dark = shift_color(c_main, -40)
    c_light = shift_color(c_main, 45)

    if res_type == "wood":
        pygame.draw.rect(surf, c_main, (int(25 * s), int(45 * s), int(95 * s), int(70 * s)), border_radius=int(12 * s))
        pygame.draw.rect(surf, c_dark, (int(25 * s), int(45 * s), int(95 * s), int(70 * s)), width=max(1, int(3 * s)), border_radius=int(12 * s))
        pygame.draw.line(surf, c_dark, (int(40 * s), int(65 * s)), (int(95 * s), int(65 * s)), max(1, int(3 * s)))
        pygame.draw.line(surf, c_dark, (int(35 * s), int(90 * s)), (int(85 * s), int(90 * s)), max(1, int(3 * s)))
        pygame.draw.ellipse(surf, c_light, (int(95 * s), int(45 * s), int(40 * s), int(70 * s)))
        pygame.draw.ellipse(surf, c_dark, (int(95 * s), int(45 * s), int(40 * s), int(70 * s)), max(1, int(3 * s)))
        pygame.draw.ellipse(surf, c_main, (int(105 * s), int(58 * s), int(20 * s), int(44 * s)), max(1, int(2 * s)))

    elif res_type == "stone":
        pts_main = [(35*s, 125*s), (20*s, 85*s), (45*s, 40*s), (95*s, 30*s), (135*s, 65*s), (130*s, 120*s)]
        pts_light = [(45*s, 40*s), (95*s, 30*s), (110*s, 65*s), (65*s, 75*s), (20*s, 85*s)]
        pts_dark = [(65*s, 75*s), (135*s, 65*s), (130*s, 120*s), (35*s, 125*s)]
        pygame.draw.polygon(surf, c_main, pts_main)
        pygame.draw.polygon(surf, c_light, pts_light)
        pygame.draw.polygon(surf, c_dark, pts_dark)
        pygame.draw.polygon(surf, shift_color(c_dark, -25), pts_main, max(1, int(3 * s)))

    elif res_type == "plank":
        for y_off in (42, 86):
            r = pygame.Rect(int(24*s), int(y_off*s), int(112*s), int(34*s))
            pygame.draw.rect(surf, c_main, r, border_radius=int(5*s))
            pygame.draw.rect(surf, c_dark, r, width=max(1, int(3*s)), border_radius=int(5*s))
            pygame.draw.circle(surf, c_dark, (int(34*s), int((y_off + 17)*s)), max(1, int(3*s)))
            pygame.draw.circle(surf, c_dark, (int(126*s), int((y_off + 17)*s)), max(1, int(3*s)))

    elif res_type == "brick":
        r = pygame.Rect(int(28*s), int(42*s), int(104*s), int(76*s))
        pygame.draw.rect(surf, c_main, r, border_radius=int(8*s))
        pygame.draw.rect(surf, c_light, (int(34*s), int(48*s), int(92*s), int(16*s)), border_radius=int(4*s))
        pygame.draw.rect(surf, c_dark, r, width=max(1, int(3*s)), border_radius=int(8*s))
        pygame.draw.line(surf, c_dark, (int(80*s), int(42*s)), (int(80*s), int(80*s)), max(1, int(2*s)))
        pygame.draw.line(surf, c_dark, (int(28*s), int(80*s)), (int(132*s), int(80*s)), max(1, int(2*s)))

    elif res_type == "ingot":
        pts_base = [(25*s, 110*s), (45*s, 65*s), (115*s, 65*s), (135*s, 110*s)]
        pts_top = [(45*s, 65*s), (60*s, 48*s), (100*s, 48*s), (115*s, 65*s)]
        pygame.draw.polygon(surf, c_main, pts_base)
        pygame.draw.polygon(surf, c_light, pts_top)
        pygame.draw.polygon(surf, c_dark, pts_base, max(1, int(3 * s)))
        pygame.draw.polygon(surf, c_dark, pts_top, max(1, int(2 * s)))

    elif res_type == "accessory":
        pygame.draw.circle(surf, c_main, (int(80*s), int(88*s)), int(40*s), max(2, int(11*s)))
        pygame.draw.circle(surf, c_dark, (int(80*s), int(88*s)), int(40*s), max(1, int(3*s)))
        gem_pts = [(80*s, 26*s), (98*s, 44*s), (80*s, 62*s), (62*s, 44*s)]
        pygame.draw.polygon(surf, c_light, gem_pts)
        pygame.draw.polygon(surf, c_dark, gem_pts, max(1, int(3*s)))

    else:
        pts = [(35*s, 125*s), (25*s, 75*s), (55*s, 35*s), (110*s, 35*s), (135*s, 80*s), (120*s, 125*s)]
        pygame.draw.polygon(surf, (85, 88, 96), pts)
        pygame.draw.polygon(surf, (45, 48, 55), pts, max(1, int(3 * s)))
        nuggets = [(52*s, 52*s, 28*s, 22*s), (88*s, 62*s, 30*s, 25*s), (58*s, 88*s, 36*s, 24*s)]
        for nx, ny, nw, nh in nuggets:
            pygame.draw.rect(surf, c_main, (int(nx), int(ny), int(nw), int(nh)), border_radius=int(6 * s))
            pygame.draw.rect(surf, c_light, (int(nx + 3*s), int(ny + 3*s), int(nw * 0.5), int(nh * 0.4)), border_radius=int(3 * s))

    return surf

BIG_ICONS = {r["id"]: create_icon(r["type"], r["color"], 160) for r in ALL_ITEMS}
SMALL_ICONS = {r["id"]: create_icon(r["type"], r["color"], 42) for r in ALL_ITEMS}

# --- 4. СОСТОЯНИЕ ИГРЫ И ЭКИПИРОВКИ ---
current_tab = "mining"
inventory_open = False
accessories_open = False
MAX_SLOTS = 15
inventory = []             # Список словарей {"id": "pine_wood", "count": 3}
equipped_accessories = []  # Список ID надетых украшений ["tin_ring", ...]
selected_slot = None
alert_text = ""
alert_timer = 0.0

gear = {
    "pickaxe": {"id": "hands", "name": "Руки", "tier": 0, "power": 1},
    "axe":     {"id": "none",  "name": "Нет",  "tier": 0, "power": 1},
    "sword":   {"id": "none",  "name": "Нет",  "tier": 0, "power": 1}
}
craft_category = "pickaxe"

furnace_fuel = 0.0
furnace_max_fuel = 45.0
smelting_item_id = None
smelting_result_id = None
smelt_timer = 0.0
smelt_duration = 3.0

current_res = None
res_hp = 0
respawn_timer = 0.0
hit_timer = 0.0

obj_rect = pygame.Rect(0, 0, 160, 160)
obj_rect.center = (WIDTH // 2, HEIGHT // 2)

particles = []
floating_texts = []

day_number = 1
is_night = False
DAY_TIME = 60.0
NIGHT_TIME = 35.0
time_left = DAY_TIME

# Интерфейсные кнопки
tab_btn_rect = pygame.Rect(WIDTH - 240, 18, 220, 42)
inv_btn_rect = pygame.Rect(WIDTH - 250, HEIGHT - 62, 230, 44)
acc_btn_rect = pygame.Rect(WIDTH - 430, HEIGHT - 62, 170, 44)

modal_rect = pygame.Rect(WIDTH // 2 - 480, HEIGHT // 2 - 235, 960, 470)
acc_modal_rect = pygame.Rect(WIDTH // 2 - 360, HEIGHT // 2 - 210, 720, 420)

trash_all_btn = pygame.Rect(modal_rect.left + 24, modal_rect.bottom - 52, 185, 36)
trash_one_btn = pygame.Rect(modal_rect.left + 219, modal_rect.bottom - 52, 175, 36)

SLOT_RECTS = []
slot_size = 66
gap = 10
start_x = modal_rect.left + 24
start_y = modal_rect.top + 65
for idx in range(MAX_SLOTS):
    row = idx // 5
    col = idx % 5
    SLOT_RECTS.append(pygame.Rect(start_x + col * (slot_size + gap), start_y + row * (slot_size + gap), slot_size, slot_size))

# Печка
fuel_wood_btn = pygame.Rect(modal_rect.left + 440, modal_rect.top + 82, 230, 34)
fuel_coal_btn = pygame.Rect(modal_rect.left + 685, modal_rect.top + 82, 245, 34)

smelt_btns = [
    pygame.Rect(modal_rect.left + 440, modal_rect.top + 152, 155, 38),
    pygame.Rect(modal_rect.left + 607, modal_rect.top + 152, 155, 38),
    pygame.Rect(modal_rect.left + 775, modal_rect.top + 152, 155, 38),
]

# Вкладки выбора в Верстаке
CRAFT_TABS = [
    ("pickaxe", "Кирки"),
    ("axe",     "Топоры"),
    ("sword",   "Мечи"),
    ("mat",     "Ресурсы"),
    ("acc",     "Украшения")
]
craft_tab_rects = []
for i in range(5):
    craft_tab_rects.append(pygame.Rect(modal_rect.left + 440 + i * 99, modal_rect.top + 265, 94, 32))

craft_action_rects = [
    pygame.Rect(modal_rect.left + 440, modal_rect.top + 312, 490, 42),
    pygame.Rect(modal_rect.left + 440, modal_rect.top + 362, 490, 42),
    pygame.Rect(modal_rect.left + 440, modal_rect.top + 412, 490, 42)
]

# --- 5. ФУНКЦИИ (РАБОТАЮТ ПО ID) ---
def show_alert(msg):
    global alert_text, alert_timer
    alert_text = msg
    alert_timer = 2.5

def fix_selection():
    global selected_slot
    if selected_slot is not None and selected_slot >= len(inventory):
        selected_slot = len(inventory) - 1 if len(inventory) > 0 else None

def get_acc_bonus(stat_key):
    total = 0
    for acc_id in equipped_accessories:
        data = ACCESSORIES.get(acc_id)
        if data:
            total += data.get("mods", {}).get(stat_key, 0)
    return total

def get_total_power(stat_key):
    return max(1, gear[stat_key]["power"] + get_acc_bonus(stat_key))

def get_acc_slot_rects():
    total_cells = len(equipped_accessories) + 1
    rects = []
    cols = 8
    c_size = 66
    c_gap = 12
    sx = acc_modal_rect.left + 30
    sy = acc_modal_rect.top + 70
    for i in range(total_cells):
        r = i // cols
        c = i % cols
        rects.append(pygame.Rect(sx + c * (c_size + c_gap), sy + r * (c_size + c_gap), c_size, c_size))
    return rects

def spawn_resource():
    global current_res, res_hp
    pick_tier = gear["pickaxe"]["tier"]
    available = [r for r in RESOURCES if r.get("req_tier", 0) <= pick_tier]
    if not available:
        available = RESOURCES
    weights = [r["chance"] for r in available]
    current_res = random.choices(available, weights=weights, k=1)[0]
    res_hp = current_res["hp"]

def get_active_damage(res_type):
    if res_type == "wood":
        return get_total_power("axe")
    return get_total_power("pickaxe")

def add_to_inventory(item_id, amount=1):
    for item in inventory:
        if item["id"] == item_id:
            item["count"] += amount
            return True
    if len(inventory) < MAX_SLOTS:
        inventory.append({"id": item_id, "count": amount})
        return True
    show_alert("Инвентарь полон! Выберите слот и выбросите лишнее.")
    return False

def count_by_id(item_id):
    return sum(i["count"] for i in inventory if i["id"] == item_id)

def count_by_type(rtype):
    return sum(i["count"] for i in inventory if ITEM_TYPES.get(i["id"]) == rtype)

def consume_by_id(item_id, amount):
    for item in inventory[:]:
        if item["id"] == item_id:
            take = min(item["count"], amount)
            item["count"] -= take
            amount -= take
            if item["count"] <= 0:
                inventory.remove(item)
            if amount == 0:
                fix_selection()
                return True
    return False

def consume_by_type(rtype, amount):
    for item in inventory[:]:
        if ITEM_TYPES.get(item["id"]) == rtype:
            take = min(item["count"], amount)
            item["count"] -= take
            amount -= take
            if item["count"] <= 0:
                inventory.remove(item)
            if amount == 0:
                fix_selection()
                return True
    return False

def get_next_gear(cat):
    cur_tier = gear[cat]["tier"]
    for rec in CRAFT_RECIPES[cat]:
        if rec["tier"] == cur_tier + 1:
            return rec
    return None

def can_craft(recipe):
    for req_key, req_amt in recipe["cost"].items():
        if req_key == "any_wood":
            if count_by_type("wood") < req_amt:
                return False
        elif req_key == "any_stone":
            if count_by_type("stone") < req_amt:
                return False
        else:
            if count_by_id(req_key) < req_amt:
                return False
    return True

def pay_cost(recipe):
    for req_key, req_amt in recipe["cost"].items():
        if req_key == "any_wood":
            consume_by_type("wood", req_amt)
        elif req_key == "any_stone":
            consume_by_type("stone", req_amt)
        else:
            consume_by_id(req_key, req_amt)

def format_cost(cost_dict):
    parts = []
    for k, v in cost_dict.items():
        if k == "any_wood":
            parts.append(f"Дерево: {count_by_type('wood')}/{v}")
        elif k == "any_stone":
            parts.append(f"Камень: {count_by_type('stone')}/{v}")
        else:
            disp_name = ITEM_NAMES.get(k, k)
            parts.append(f"{disp_name}: {count_by_id(k)}/{v}")
    return " | ".join(parts)

spawn_resource()

# --- 6. ГЛАВНЫЙ ЦИКЛ ---
running = True
while running:
    dt = clock.tick(60) / 1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_i:
                inventory_open = not inventory_open
                if inventory_open:
                    accessories_open = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            pos = event.pos

            if tab_btn_rect.collidepoint(pos):
                current_tab = "world" if current_tab == "mining" else "mining"
                inventory_open = False
                accessories_open = False

            elif inv_btn_rect.collidepoint(pos):
                inventory_open = not inventory_open
                if inventory_open:
                    accessories_open = False

            elif acc_btn_rect.collidepoint(pos):
                accessories_open = not accessories_open
                if accessories_open:
                    inventory_open = False

            elif accessories_open:
                acc_rects = get_acc_slot_rects()
                clicked_acc = None
                for idx, arect in enumerate(acc_rects):
                    if arect.collidepoint(pos):
                        clicked_acc = idx
                        break

                if clicked_acc is not None:
                    if clicked_acc < len(equipped_accessories):
                        removed_id = equipped_accessories[clicked_acc]
                        if add_to_inventory(removed_id, 1):
                            equipped_accessories.pop(clicked_acc)
                            show_alert(f"Снято: {ITEM_NAMES.get(removed_id, removed_id)}")
                    else:
                        inv_acc = [i for i in inventory if ITEM_TYPES.get(i["id"]) == "accessory"]
                        if inv_acc:
                            chosen_id = inv_acc[0]["id"]
                            consume_by_id(chosen_id, 1)
                            equipped_accessories.append(chosen_id)
                            show_alert(f"Надето: {ITEM_NAMES.get(chosen_id, chosen_id)}! Открыта новая ячейка.")
                        else:
                            show_alert("В сумке нет украшений! Скрафтите их в верстаке.")

                elif not acc_modal_rect.collidepoint(pos):
                    accessories_open = False

            elif inventory_open:
                # 1. Выбор слота инвентаря
                clicked_slot = None
                for idx, srect in enumerate(SLOT_RECTS):
                    if srect.collidepoint(pos):
                        clicked_slot = idx
                        break

                if clicked_slot is not None:
                    if clicked_slot < len(inventory):
                        selected_slot = None if selected_slot == clicked_slot else clicked_slot
                    else:
                        selected_slot = None

                # 2. Мусорка
                elif trash_all_btn.collidepoint(pos):
                    if selected_slot is not None and selected_slot < len(inventory):
                        removed = inventory.pop(selected_slot)
                        rem_name = ITEM_NAMES.get(removed['id'], removed['id'])
                        show_alert(f"Выброшено: {rem_name} (x{removed['count']})")
                        fix_selection()
                    else:
                        show_alert("Сначала кликните по слоту в инвентаре!")

                elif trash_one_btn.collidepoint(pos):
                    if selected_slot is not None and selected_slot < len(inventory):
                        item = inventory[selected_slot]
                        item["count"] -= 1
                        if item["count"] <= 0:
                            inventory.pop(selected_slot)
                            fix_selection()
                    else:
                        show_alert("Сначала кликните по слоту в инвентаре!")

                # 3. Топливо печки
                elif fuel_wood_btn.collidepoint(pos):
                    if consume_by_type("wood", 1):
                        furnace_fuel = min(furnace_max_fuel, furnace_fuel + 15.0)
                    else:
                        show_alert("Нет брёвен для растопки!")

                elif fuel_coal_btn.collidepoint(pos):
                    if consume_by_id("coal_ore", 1):
                        furnace_fuel = min(furnace_max_fuel, furnace_fuel + 45.0)
                    else:
                        show_alert("Нет угля для растопки!")

                # 4. Плавка руды
                elif any(b.collidepoint(pos) for b in smelt_btns):
                    for idx, btn in enumerate(smelt_btns):
                        if btn.collidepoint(pos):
                            rec = SMELT_RECIPES[idx]
                            ore_id = rec["ore_id"]
                            if smelting_item_id is not None:
                                show_alert("Печка уже занята плавкой!")
                            elif furnace_fuel <= 0:
                                show_alert("Сначала разожгите печь деревом или углём!")
                            elif count_by_id(ore_id) <= 0:
                                show_alert(f"Нет руды: {ITEM_NAMES.get(ore_id, ore_id)}!")
                            else:
                                consume_by_id(ore_id, 1)
                                smelting_item_id = ore_id
                                smelting_result_id = rec["ingot_id"]
                                smelt_duration = rec["time"]
                                smelt_timer = rec["time"]

                # 5. Переключение категорий верстака
                elif any(t.collidepoint(pos) for t in craft_tab_rects):
                    for idx, trect in enumerate(craft_tab_rects):
                        if trect.collidepoint(pos):
                            craft_category = CRAFT_TABS[idx][0]

                # 6. Кнопки создания предмета в верстаке
                elif any(b.collidepoint(pos) for b in craft_action_rects):
                    if craft_category in ("pickaxe", "axe", "sword"):
                        if craft_action_rects[1].collidepoint(pos):
                            nxt = get_next_gear(craft_category)
                            if nxt:
                                if can_craft(nxt):
                                    pay_cost(nxt)
                                    gear[craft_category] = {
                                        "id": nxt["id"],
                                        "name": nxt["name"],
                                        "tier": nxt["tier"],
                                        "power": nxt["power"]
                                    }
                                    show_alert(f"Скрафчено: {nxt['name']}!")
                                else:
                                    show_alert("Не хватает материалов!")
                    elif craft_category == "mat":
                        for idx in range(len(CRAFT_RECIPES["mat"])):
                            if craft_action_rects[idx].collidepoint(pos):
                                mat_rec = CRAFT_RECIPES["mat"][idx]
                                res_id = mat_rec["result_id"]
                                if can_craft(mat_rec):
                                    if count_by_id(res_id) == 0 and len(inventory) >= MAX_SLOTS:
                                        show_alert("Освободите 1 слот в инвентаре!")
                                    else:
                                        pay_cost(mat_rec)
                                        add_to_inventory(res_id, mat_rec["amount"])
                                else:
                                    show_alert("Не хватает сырья!")
                    elif craft_category == "acc":
                        for idx in range(len(CRAFT_RECIPES["acc"])):
                            if craft_action_rects[idx].collidepoint(pos):
                                acc_rec = CRAFT_RECIPES["acc"][idx]
                                res_id = acc_rec["result_id"]
                                if can_craft(acc_rec):
                                    if count_by_id(res_id) == 0 and len(inventory) >= MAX_SLOTS:
                                        show_alert("Освободите 1 слот в инвентаре!")
                                    else:
                                        pay_cost(acc_rec)
                                        add_to_inventory(res_id, acc_rec["amount"])
                                        show_alert(f"Скрафчено украшение: {ITEM_NAMES.get(res_id, res_id)}!")
                                else:
                                    show_alert("Не хватает слитков для украшения!")

                elif not modal_rect.collidepoint(pos):
                    inventory_open = False

            elif current_tab == "mining" and current_res is not None:
                if obj_rect.collidepoint(pos):
                    dmg = get_active_damage(current_res["type"])
                    res_hp -= dmg
                    hit_timer = 0.1

                    floating_texts.append([
                        pos[0] + random.randint(-15, 15),
                        pos[1] - 10,
                        f"-{dmg}",
                        0.6
                    ])

                    for _ in range(7):
                        particles.append([
                            pos[0],
                            pos[1],
                            random.uniform(-220, 220),
                            random.uniform(-280, -60),
                            0.45,
                            tuple(current_res["color"])
                        ])

                    if res_hp <= 0:
                        add_to_inventory(current_res["id"])
                        current_res = None
                        respawn_timer = 0.3

    # --- ОБНОВЛЕНИЕ ТАЙМЕРОВ ---
    if hit_timer > 0:
        hit_timer -= dt
    if alert_timer > 0:
        alert_timer -= dt

    if current_res is None:
        respawn_timer -= dt
        if respawn_timer <= 0:
            spawn_resource()

    if furnace_fuel > 0:
        furnace_fuel = max(0.0, furnace_fuel - dt)
        if smelting_item_id is not None:
            smelt_timer -= dt
            if smelt_timer <= 0:
                add_to_inventory(smelting_result_id, 1)
                show_alert(f"Выплавлено: {ITEM_NAMES.get(smelting_result_id, smelting_result_id)}!")
                smelting_item_id = None
                smelting_result_id = None

    time_left -= dt
    if time_left <= 0:
        if not is_night:
            is_night = True
            time_left = NIGHT_TIME
        else:
            is_night = False
            time_left = DAY_TIME
            day_number += 1

    for p in particles[:]:
        p[0] += p[2] * dt
        p[1] += p[3] * dt
        p[3] += 750 * dt
        p[4] -= dt
        if p[4] <= 0:
            particles.remove(p)

    for ft in floating_texts[:]:
        ft[1] -= 55 * dt
        ft[3] -= dt
        if ft[3] <= 0:
            floating_texts.remove(ft)

    # --- ОТРИСОВКА ---
    screen.fill(BG_NIGHT if is_night else BG_DAY)

    # Верхняя панель
    max_time = NIGHT_TIME if is_night else DAY_TIME
    bar_color = RED if is_night else GOLD
    status_text = f"День {day_number} — Ночь (Опасность!)" if is_night else f"День {day_number} — День"

    time_bg = pygame.Rect(20, 20, 420, 32)
    pygame.draw.rect(screen, PANEL_COLOR, time_bg, border_radius=8)
    time_width = int(420 * max(0, time_left / max_time))
    pygame.draw.rect(screen, bar_color, (20, 20, time_width, 32), border_radius=8)
    pygame.draw.rect(screen, BORDER_COLOR, time_bg, width=2, border_radius=8)

    time_img = font_md.render(status_text, True, WHITE)
    screen.blit(time_img, (455, 24))

    pygame.draw.rect(screen, BLUE, tab_btn_rect, border_radius=8)
    pygame.draw.rect(screen, WHITE, tab_btn_rect, width=2, border_radius=8)
    tab_label = "В Поле / Шахту" if current_tab == "mining" else "Назад к Добыче"
    tab_img = font_md.render(tab_label, True, WHITE)
    screen.blit(tab_img, tab_img.get_rect(center=tab_btn_rect.center))

    # Центр экрана
    if current_tab == "mining":
        if current_res is not None:
            draw_rect = obj_rect.copy()
            if hit_timer > 0:
                draw_rect = draw_rect.inflate(-22, -22)

            icon = pygame.transform.scale(BIG_ICONS[current_res["id"]], draw_rect.size)
            screen.blit(icon, draw_rect)

            name_img = font_lg.render(current_res["name"], True, WHITE)
            screen.blit(name_img, name_img.get_rect(center=(WIDTH // 2, obj_rect.top - 60)))

            hp_bg = pygame.Rect(0, 0, 220, 26)
            hp_bg.center = (WIDTH // 2, obj_rect.top - 25)
            pygame.draw.rect(screen, PANEL_COLOR, hp_bg, border_radius=6)

            hp_w = int(220 * max(0, res_hp / current_res["hp"]))
            pygame.draw.rect(screen, GREEN, (hp_bg.left, hp_bg.top, hp_w, 26), border_radius=6)
            pygame.draw.rect(screen, BORDER_COLOR, hp_bg, width=2, border_radius=6)

            hp_img = font_sm.render(f"{res_hp} / {current_res['hp']}", True, WHITE)
            screen.blit(hp_img, hp_img.get_rect(center=hp_bg.center))

        for p in particles:
            pygame.draw.rect(screen, p[5], (int(p[0]), int(p[1]), 8, 8), border_radius=2)

        for ft in floating_texts:
            dmg_img = font_md.render(ft[2], True, GOLD)
            screen.blit(dmg_img, (int(ft[0]), int(ft[1])))

    else:
        box = pygame.Rect(0, 0, 560, 220)
        box.center = (WIDTH // 2, HEIGHT // 2)
        pygame.draw.rect(screen, PANEL_COLOR, box, border_radius=14)
        pygame.draw.rect(screen, BORDER_COLOR, box, width=2, border_radius=14)

        t1 = font_lg.render("Поле / Шахта и База", True, GOLD)
        t2 = font_md.render("Здесь будут авто-шахтеры и оборона от монстров.", True, WHITE)
        screen.blit(t1, t1.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 25)))
        screen.blit(t2, t2.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 25)))

    # Нижняя панель (Экипировка слева + Украшения и Сумка справа)
    gear_bg = pygame.Rect(20, HEIGHT - 62, 790, 44)
    pygame.draw.rect(screen, PANEL_COLOR, gear_bg, border_radius=8)
    pygame.draw.rect(screen, BORDER_COLOR, gear_bg, width=2, border_radius=8)

    p_b = get_acc_bonus("pickaxe")
    a_b = get_acc_bonus("axe")
    s_b = get_acc_bonus("sword")
    p_str = f"{gear['pickaxe']['power']}{p_b:+d}" if p_b != 0 else f"{gear['pickaxe']['power']}"
    a_str = f"{gear['axe']['power']}{a_b:+d}" if a_b != 0 else f"{gear['axe']['power']}"
    s_str = f"{gear['sword']['power']}{s_b:+d}" if s_b != 0 else f"{gear['sword']['power']}"

    gear_str = (
        f"Кирка: {gear['pickaxe']['name']} ({p_str})  |  "
        f"Топор: {gear['axe']['name']} ({a_str})  |  "
        f"Меч: {gear['sword']['name']} ({s_str})"
    )
    gear_img = font_xs.render(gear_str, True, WHITE)
    screen.blit(gear_img, gear_img.get_rect(center=gear_bg.center))

    status_img = font_xs.render(file_status, True, (135, 140, 160))
    screen.blit(status_img, (22, HEIGHT - 16))

    # Кнопка Украшения
    pygame.draw.rect(screen, PANEL_COLOR, acc_btn_rect, border_radius=8)
    pygame.draw.rect(screen, PURPLE if accessories_open else BORDER_COLOR, acc_btn_rect, width=2, border_radius=8)
    acc_btn_text = font_sm.render(f"Украшения ({len(equipped_accessories)})", True, WHITE)
    screen.blit(acc_btn_text, acc_btn_text.get_rect(center=acc_btn_rect.center))

    # Кнопка Сумка / Верстак
    pygame.draw.rect(screen, PANEL_COLOR, inv_btn_rect, border_radius=8)
    pygame.draw.rect(screen, GOLD if inventory_open else BORDER_COLOR, inv_btn_rect, width=2, border_radius=8)
    inv_label = f"Сумка / Верстак (I) {len(inventory)}/{MAX_SLOTS}"
    if smelting_item_id:
        inv_label = f"Печка плавит... {len(inventory)}/{MAX_SLOTS}"
    inv_btn_text = font_sm.render(inv_label, True, WHITE)
    screen.blit(inv_btn_text, inv_btn_text.get_rect(center=inv_btn_rect.center))

    if alert_timer > 0:
        al_img = font_md.render(alert_text, True, GOLD)
        screen.blit(al_img, al_img.get_rect(center=(WIDTH // 2, HEIGHT - 95)))

    # --- ОКНО УКРАШЕНИЙ (БЕСКОНЕЧНЫЕ ЯЧЕЙКИ) ---
    if accessories_open:
        pygame.draw.rect(screen, (34, 38, 50), acc_modal_rect, border_radius=14)
        pygame.draw.rect(screen, PURPLE, acc_modal_rect, width=2, border_radius=14)

        screen.blit(font_md.render("Ячейки украшений (новая открывается при заполнении)", True, WHITE), (acc_modal_rect.left + 30, acc_modal_rect.top + 20))

        acc_rects = get_acc_slot_rects()
        for idx, arect in enumerate(acc_rects):
            is_filled = idx < len(equipped_accessories)
            pygame.draw.rect(screen, (60, 48, 75) if is_filled else SLOT_COLOR, arect, border_radius=8)
            pygame.draw.rect(screen, PURPLE if is_filled else BORDER_COLOR, arect, width=2, border_radius=8)

            if is_filled:
                acc_id = equipped_accessories[idx]
                icon_sm = SMALL_ICONS[acc_id]
                screen.blit(icon_sm, icon_sm.get_rect(center=arect.center))
            else:
                plus_img = font_lg.render("+", True, (150, 155, 175))
                screen.blit(plus_img, plus_img.get_rect(center=arect.center))

        summary_y = acc_modal_rect.bottom - 95
        pygame.draw.line(screen, BORDER_COLOR, (acc_modal_rect.left + 30, summary_y - 10), (acc_modal_rect.right - 30, summary_y - 10), 2)
        mod_text = f"Итого от украшений:  Кирка {p_b:+d}  |  Топор {a_b:+d}  |  Меч {s_b:+d}"
        screen.blit(font_sm.render(mod_text, True, GOLD), (acc_modal_rect.left + 30, summary_y))
        hint_text = "Клик по пустой ячейке (+) — надеть из сумки. Клик по надетому — снять."
        screen.blit(font_xs.render(hint_text, True, (175, 180, 195)), (acc_modal_rect.left + 30, summary_y + 32))

    # --- БОЛЬШОЕ ОКНО: ИНВЕНТАРЬ + ПЕЧКА + ВЕРСТАК ---
    if inventory_open:
        pygame.draw.rect(screen, (34, 38, 50), modal_rect, border_radius=14)
        pygame.draw.rect(screen, GOLD, modal_rect, width=2, border_radius=14)
        pygame.draw.line(screen, BORDER_COLOR, (modal_rect.left + 415, modal_rect.top + 15), (modal_rect.left + 415, modal_rect.bottom - 15), 2)

        # ЛЕВАЯ ЧАСТЬ: Инвентарь
        if selected_slot is not None and selected_slot < len(inventory):
            sel_id = inventory[selected_slot]['id']
            sel_name = ITEM_NAMES.get(sel_id, sel_id)
            extra_desc = f" ({ACCESSORIES[sel_id]['desc']})" if sel_id in ACCESSORIES else ""
            inv_title = f"Выбрано: {sel_name}{extra_desc}"
        else:
            inv_title = "Инвентарь (кликните по слоту)"
        screen.blit(font_sm.render(inv_title, True, WHITE), (modal_rect.left + 24, modal_rect.top + 22))

        for idx, slot_rect in enumerate(SLOT_RECTS):
            is_selected = (idx == selected_slot and idx < len(inventory))
            pygame.draw.rect(screen, (70, 50, 58) if is_selected else SLOT_COLOR, slot_rect, border_radius=8)
            pygame.draw.rect(screen, RED if is_selected else BORDER_COLOR, slot_rect, width=3 if is_selected else 2, border_radius=8)

            if idx < len(inventory):
                item = inventory[idx]
                icon_sm = SMALL_ICONS[item["id"]]
                screen.blit(icon_sm, icon_sm.get_rect(center=(slot_rect.centerx, slot_rect.centery - 7)))

                cnt_img = font_xs.render(f"x{item['count']}", True, WHITE)
                screen.blit(cnt_img, (slot_rect.right - cnt_img.get_width() - 5, slot_rect.bottom - 19))

        has_sel = (selected_slot is not None and selected_slot < len(inventory))

        pygame.draw.rect(screen, RED if has_sel else SLOT_COLOR, trash_all_btn, border_radius=8)
        pygame.draw.rect(screen, WHITE if has_sel else BORDER_COLOR, trash_all_btn, width=1, border_radius=8)
        t_all = font_xs.render("Выбросить всё", True, WHITE if has_sel else (140, 145, 160))
        screen.blit(t_all, t_all.get_rect(center=trash_all_btn.center))

        pygame.draw.rect(screen, (170, 75, 55) if has_sel else SLOT_COLOR, trash_one_btn, border_radius=8)
        pygame.draw.rect(screen, WHITE if has_sel else BORDER_COLOR, trash_one_btn, width=1, border_radius=8)
        t_one = font_xs.render("Выбросить 1 шт.", True, WHITE if has_sel else (140, 145, 160))
        screen.blit(t_one, t_one.get_rect(center=trash_one_btn.center))

        # ПРАВАЯ ВЕРХНЯЯ ЧАСТЬ: Печка
        screen.blit(font_md.render("Печка (Топливо и Плавка)", True, ORANGE), (modal_rect.left + 440, modal_rect.top + 18))

        fuel_bg = pygame.Rect(modal_rect.left + 440, modal_rect.top + 50, 490, 20)
        pygame.draw.rect(screen, SLOT_COLOR, fuel_bg, border_radius=6)
        fuel_w = int(490 * min(1.0, furnace_fuel / furnace_max_fuel))
        pygame.draw.rect(screen, ORANGE, (fuel_bg.left, fuel_bg.top, fuel_w, 20), border_radius=6)
        fuel_txt = font_xs.render(f"Жар печи: {int(furnace_fuel)} сек", True, WHITE)
        screen.blit(fuel_txt, fuel_txt.get_rect(center=fuel_bg.center))

        pygame.draw.rect(screen, SLOT_COLOR, fuel_wood_btn, border_radius=8)
        pygame.draw.rect(screen, ORANGE, fuel_wood_btn, width=1, border_radius=8)
        t_w = font_xs.render(f"+1 Бревно (+15с) [{count_by_type('wood')}]", True, WHITE)
        screen.blit(t_w, t_w.get_rect(center=fuel_wood_btn.center))

        pygame.draw.rect(screen, SLOT_COLOR, fuel_coal_btn, border_radius=8)
        pygame.draw.rect(screen, ORANGE, fuel_coal_btn, width=1, border_radius=8)
        t_c = font_xs.render(f"+1 Уголь (+45с) [{count_by_id('coal_ore')}]", True, WHITE)
        screen.blit(t_c, t_c.get_rect(center=fuel_coal_btn.center))

        screen.blit(font_xs.render("Переплавить 1 руду в слиток:", True, WHITE), (modal_rect.left + 440, modal_rect.top + 128))
        for idx, btn in enumerate(smelt_btns):
            rec = SMELT_RECIPES[idx]
            ore_id = rec["ore_id"]
            has_ore = count_by_id(ore_id)
            pygame.draw.rect(screen, SLOT_COLOR, btn, border_radius=8)
            pygame.draw.rect(screen, GOLD if has_ore > 0 else BORDER_COLOR, btn, width=2, border_radius=8)
            lbl = font_xs.render(f"{ITEM_NAMES.get(ore_id, ore_id)} ({has_ore})", True, WHITE)
            screen.blit(lbl, lbl.get_rect(center=btn.center))

        smelt_bg = pygame.Rect(modal_rect.left + 440, modal_rect.top + 198, 490, 22)
        pygame.draw.rect(screen, SLOT_COLOR, smelt_bg, border_radius=6)
        if smelting_item_id:
            prog = 1.0 - (smelt_timer / smelt_duration)
            pygame.draw.rect(screen, GREEN, (smelt_bg.left, smelt_bg.top, int(490 * prog), 22), border_radius=6)
            s_from = ITEM_NAMES.get(smelting_item_id, smelting_item_id)
            s_to = ITEM_NAMES.get(smelting_result_id, smelting_result_id)
            st_lbl = f"Плавится: {s_from} -> {s_to} ({smelt_timer:.1f}с)"
        else:
            st_lbl = "Печка простаивает"
        st_img = font_xs.render(st_lbl, True, WHITE)
        screen.blit(st_img, st_img.get_rect(center=smelt_bg.center))

        # ПРАВАЯ НИЖНЯЯ ЧАСТЬ: Верстак с выбором категории
        pygame.draw.line(screen, BORDER_COLOR, (modal_rect.left + 440, modal_rect.top + 230), (modal_rect.right - 25, modal_rect.top + 230), 2)
        screen.blit(font_md.render("Верстак (выберите раздел):", True, GOLD), (modal_rect.left + 440, modal_rect.top + 238))

        for idx, trect in enumerate(craft_tab_rects):
            cat_key, cat_label = CRAFT_TABS[idx]
            active = (craft_category == cat_key)
            pygame.draw.rect(screen, BLUE if active else SLOT_COLOR, trect, border_radius=6)
            pygame.draw.rect(screen, WHITE if active else BORDER_COLOR, trect, width=2 if active else 1, border_radius=6)
            t_lbl = font_xs.render(cat_label, True, WHITE)
            screen.blit(t_lbl, t_lbl.get_rect(center=trect.center))

        if craft_category in ("pickaxe", "axe", "sword"):
            nxt = get_next_gear(craft_category)
            stat_label = "Боевая сила" if craft_category == "sword" else "Урон добычи"
            if nxt:
                cost_str = format_cost(nxt["cost"])
                screen.blit(font_xs.render(f"Нужно: {cost_str}", True, WHITE), (modal_rect.left + 440, modal_rect.top + 305))

                ready = can_craft(nxt)
                btn = craft_action_rects[1]
                pygame.draw.rect(screen, GREEN if ready else SLOT_COLOR, btn, border_radius=10)
                pygame.draw.rect(screen, WHITE if ready else BORDER_COLOR, btn, width=2, border_radius=10)
                c_txt = font_sm.render(f"Скрафтить: {nxt['name']} ({stat_label}: {nxt['power']})", True, WHITE)
                screen.blit(c_txt, c_txt.get_rect(center=btn.center))
            else:
                btn = craft_action_rects[1]
                pygame.draw.rect(screen, SLOT_COLOR, btn, border_radius=10)
                c_txt = font_sm.render("Максимальный уровень в этом разделе!", True, GOLD)
                screen.blit(c_txt, c_txt.get_rect(center=btn.center))
        elif craft_category == "mat":
            for idx, mat_rec in enumerate(CRAFT_RECIPES["mat"]):
                btn = craft_action_rects[idx]
                ready = can_craft(mat_rec)
                res_name = ITEM_NAMES.get(mat_rec["result_id"], mat_rec["result_id"])
                pygame.draw.rect(screen, GREEN if ready else SLOT_COLOR, btn, border_radius=8)
                pygame.draw.rect(screen, WHITE if ready else BORDER_COLOR, btn, width=2 if ready else 1, border_radius=8)
                lbl = font_xs.render(f"{res_name} (+{mat_rec['amount']})  |  {mat_rec['desc']}", True, WHITE)
                screen.blit(lbl, lbl.get_rect(center=btn.center))
        elif craft_category == "acc":
            for idx, acc_rec in enumerate(CRAFT_RECIPES["acc"]):
                btn = craft_action_rects[idx]
                ready = can_craft(acc_rec)
                res_name = ITEM_NAMES.get(acc_rec["result_id"], acc_rec["result_id"])
                pygame.draw.rect(screen, GREEN if ready else SLOT_COLOR, btn, border_radius=8)
                pygame.draw.rect(screen, WHITE if ready else BORDER_COLOR, btn, width=2 if ready else 1, border_radius=8)
                lbl = font_xs.render(f"{res_name}  |  {acc_rec['desc']}", True, WHITE)
                screen.blit(lbl, lbl.get_rect(center=btn.center))

    pygame.display.flip()

pygame.quit()
