#ERIC
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
MENU_FILE = DATA_DIR / "menu.json"
ORDERS_FILE = DATA_DIR / "orders.json"

APP_NAME = "SynCāfé"
WINDOW_BACKGROUND = "#f4f1ec"
CARD_BACKGROUND = "#ffffff"
ACCENT_COLOR = "#79583f"
TEXT_COLOR = "#302a26"
MUTED_COLOR = "#766d65"

# Design tokens (tampilan saja)
FONT_FAMILY = "Segoe UI"
ACCENT_HOVER = "#62442f"
ACCENT_SOFT = "#f1e8de"
BORDER_COLOR = "#e7e0d7"
SIDEBAR_BACKGROUND = "#ffffff"
SUCCESS_COLOR = "#2f7d4f"
SUCCESS_SOFT = "#e6f3ea"
DANGER_COLOR = "#b3261e"
ROW_ALT_BACKGROUND = "#faf8f5"
COMBO_DEALS = (
    ("Bolognese Combo", "spaghetti-bolognese", "americano"),
    ("Rice Bowl Combo", "rice-bowl", "orange-juice"),
    ("Katsu Combo", "chicken-katsu", "cafe-latte"),
    ("Steak Combo", "steak", "matcha-latte"),
)
