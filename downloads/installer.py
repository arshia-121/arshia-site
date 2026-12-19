"""Shape Studio Installer v2 - Fixed."""
import os
import shutil
import subprocess
import sys

PROJECT = "shape_studio"

FILES = {}

FILES["requirements.txt"] = """customtkinter
requests
"""

FILES["config.py"] = '''"""Global settings, themes, translations, UI helpers."""
import json
import os
import tkinter as tk
import tkinter.font as tkfont

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SETTINGS_FILE = os.path.join(BASE_DIR, "studio_settings.json")
SESSION_FILE = os.path.join(BASE_DIR, "session.json")
REVIEWS_FILE = os.path.join(BASE_DIR, "reviews.json")

S = 1.0
FONT_FAMILY = "Arial"
_FONTS_INSTALLED = []

SETTINGS = {"theme": "light", "scale": 1.0, "family": None, "en_family": None, "lang": "fa"}

THEMES = {
    "light": {"BG":"#f3f3f3","WORKSPACE":"#e8e8e8","CARD":"#ffffff","BORDER":"#e0e0e0","TEXT":"#1b1b1b","SUBTLE":"#605e5c","ACCENT":"#0067c0","ACCENT_H":"#1975c5","ACCENT_P":"#3585cb","BTN":"#fdfdfd","BTN_H":"#f6f6f6","BTN_P":"#ececec","BTN_B":"#d1d1d1","HOVER":"#eaf3fb"},
    "purple": {"BG":"#0f172a","WORKSPACE":"#1e293b","CARD":"#1e293b","BORDER":"#334155","TEXT":"#f1f5f9","SUBTLE":"#94a3b8","ACCENT":"#8b5cf6","ACCENT_H":"#a78bfa","ACCENT_P":"#7c3aed","BTN":"#334155","BTN_H":"#475569","BTN_P":"#1e293b","BTN_B":"#64748b","HOVER":"#334155"},
    "ocean": {"BG":"#0a1929","WORKSPACE":"#0d2136","CARD":"#0d2136","BORDER":"#1e3a5f","TEXT":"#e0f2fe","SUBTLE":"#7dd3fc","ACCENT":"#0ea5e9","ACCENT_H":"#38bdf8","ACCENT_P":"#0284c7","BTN":"#1e3a5f","BTN_H":"#2e4a6f","BTN_P":"#0d2136","BTN_B":"#3b82f6","HOVER":"#1e3a5f"},
    "forest": {"BG":"#0a1a0f","WORKSPACE":"#132a1a","CARD":"#132a1a","BORDER":"#1f3d2a","TEXT":"#dcfce7","SUBTLE":"#86efac","ACCENT":"#16a34a","ACCENT_H":"#22c55e","ACCENT_P":"#15803d","BTN":"#1f3d2a","BTN_H":"#2f4d3a","BTN_P":"#132a1a","BTN_B":"#22c55e","HOVER":"#1f3d2a"},
    "sunset": {"BG":"#1c0f14","WORKSPACE":"#2d1a22","CARD":"#2d1a22","BORDER":"#4c2a37","TEXT":"#fef3c7","SUBTLE":"#fda4af","ACCENT":"#f97316","ACCENT_H":"#fb923c","ACCENT_P":"#ea580c","BTN":"#4c2a37","BTN_H":"#5c3a47","BTN_P":"#2d1a22","BTN_B":"#f97316","HOVER":"#4c2a37"},
}

BG = "#f3f3f3"; WORKSPACE = "#e8e8e8"; CARD = "#ffffff"; BORDER = "#e0e0e0"
TEXT = "#1b1b1b"; SUBTLE = "#605e5c"; ACCENT = "#0067c0"; ACCENT_HOVER = "#1975c5"
ACCENT_PRESS = "#3585cb"; BTN = "#fdfdfd"; BTN_HOVER = "#f6f6f6"; BTN_PRESS = "#ececec"
BTN_BORDER = "#d1d1d1"; HOVER_TINT = "#eaf3fb"

TEXTS = {
    "fa": {"title": "استودیو شکل‌ها", "insert": "درج ▾", "select": "انتخاب / جابجایی", "open": "باز کردن", "save": "ذخیره", "run": "▶ اجرا", "stop": "■ توقف", "export": "خروجی کد", "account": "حساب", "reviews": "نظرات", "settings": "تنظیمات", "props": "ویژگی‌ها", "text": "متن", "fill": "رنگ", "fg": "رنگ متن", "nofill": "بدون رنگ", "dup": "کپی", "del": "حذف", "page": "صفحه", "rename": "تغییر نام", "delpage": "حذف صفحه", "pagesize": "اندازه صفحه", "nothing": "چیزی انتخاب نشده", "status": "یک شکل از منوی درج انتخاب کنید و روی صفحه بکشید.", "theme": "رنگ‌بندی", "font_fa": "فونت فارسی", "font_en": "فونت انگلیسی", "lang": "زبان", "reset": "بازنشانی", "login": "ورود", "register": "ثبت‌نام", "logout": "خروج", "user": "نام کاربری", "pass": "رمز عبور", "welcome": "خوش آمدی", "role": "نقش", "admin": "مدیر", "normaluser": "کاربر عادی", "submit_rev": "ثبت نظر", "page_num": "شماره صفحه", "no_rev": "هنوز نظری ثبت نشده.", "rev_success": "نظر ثبت شد.", "err": "خطا", "success": "موفق", "save_success": "ذخیره شد", "open_fail": "باز کردن فایل ممکن نشد.", "new_page": "+ صفحه جدید", "action": "وقتی کلیک شد"},
    "en": {"title": "Shape Studio", "insert": "Insert ▾", "select": "Select / Move", "open": "Open", "save": "Save", "run": "▶ Run", "stop": "■ Stop", "export": "Export code", "account": "Account", "reviews": "Reviews", "settings": "Settings", "props": "Properties", "text": "Text", "fill": "Fill", "fg": "Text color", "nofill": "No fill", "dup": "Duplicate", "del": "Delete", "page": "Page", "rename": "Rename", "delpage": "Delete page", "pagesize": "Page size", "nothing": "Nothing selected", "status": "Pick something from Insert, then drag on the page.", "theme": "Theme", "font_fa": "Persian Font", "font_en": "English Font", "lang": "Language", "reset": "Reset", "login": "Log In", "register": "Register", "logout": "Log Out", "user": "Username", "pass": "Password", "welcome": "Welcome", "role": "Role", "admin": "Administrator", "normaluser": "Regular User", "submit_rev": "Submit Review", "page_num": "Page #", "no_rev": "No reviews yet.", "rev_success": "Review submitted.", "err": "Error", "success": "Success", "save_success": "Saved", "open_fail": "Could not open file.", "new_page": "+ New page", "action": "When clicked"},
}

PERSIAN_FONTS = ["B Nazanin", "B Titr", "B Yekan", "Vazirmatn", "Tahoma"]
ENGLISH_FONTS = ["Segoe UI", "Arial", "Calibri", "Consolas"]

def init_fonts(root=None):
    global _FONTS_INSTALLED
    if root is not None:
        _FONTS_INSTALLED = list(tkfont.families(root))
        return
    if _FONTS_INSTALLED:
        return
    temp = tk.Tk()
    temp.withdraw()
    _FONTS_INSTALLED = list(tkfont.families())
    temp.destroy()

def get_available_fa():
    if not _FONTS_INSTALLED: init_fonts()
    result = [f for f in PERSIAN_FONTS if f in _FONTS_INSTALLED]
    return result or ["Tahoma"]

def get_available_en():
    if not _FONTS_INSTALLED: init_fonts()
    result = [f for f in ENGLISH_FONTS if f in _FONTS_INSTALLED]
    return result or ["Arial"]

def tr(key):
    return TEXTS.get(SETTINGS["lang"], TEXTS["en"]).get(key, key)

def sz(b):
    return max(8, int(b * SETTINGS["scale"]))

def u(n):
    return int(round(n * S))

def pick_fa():
    avail = get_available_fa()
    return SETTINGS.get("family") if SETTINGS.get("family") in avail else avail[0]

def pick_en():
    avail = get_available_en()
    return SETTINGS.get("en_family") if SETTINGS.get("en_family") in avail else avail[0]

def get_font(bold=False, size=10):
    fam = pick_fa() if SETTINGS["lang"] == "fa" else pick_en()
    return (fam, sz(size), "bold" if bold else "normal")

def load_theme():
    global BG, WORKSPACE, CARD, BORDER, TEXT, SUBTLE
    global ACCENT, ACCENT_HOVER, ACCENT_PRESS, BTN, BTN_HOVER
    global BTN_PRESS, BTN_BORDER, HOVER_TINT
    t = THEMES.get(SETTINGS["theme"], THEMES["light"])
    BG = t["BG"]; WORKSPACE = t["WORKSPACE"]; CARD = t["CARD"]; BORDER = t["BORDER"]
    TEXT = t["TEXT"]; SUBTLE = t["SUBTLE"]; ACCENT = t["ACCENT"]
    ACCENT_HOVER = t["ACCENT_H"]; ACCENT_PRESS = t["ACCENT_P"]
    BTN = t["BTN"]; BTN_HOVER = t["BTN_H"]; BTN_PRESS = t["BTN_P"]
    BTN_BORDER = t["BTN_B"]; HOVER_TINT = t["HOVER"]

def load_settings():
    try:
        if os.path.exists(SETTINGS_FILE):
            with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                SETTINGS.update(json.load(f))
    except Exception:
        pass

def save_settings():
    try:
        with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
            json.dump(SETTINGS, f, ensure_ascii=False, indent=2)
    except Exception:
        pass

def round_rect(c, x1, y1, x2, y2, r, **kw):
    r = max(0, min(r, (x2 - x1) / 2, (y2 - y1) / 2))
    pts = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y2 - r, x2, y2,
           x2 - r, y2, x1 + r, y2, x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
    return c.create_polygon(pts, smooth=True, **kw)

def make_entry(parent, var):
    return tk.Entry(parent, textvariable=var, font=get_font(), relief="flat",
                    bg=BG, fg=TEXT, highlightthickness=1,
                    highlightbackground=BTN_BORDER, highlightcolor=ACCENT)

def make_textbox(parent, width=44, height=3):
    return tk.Text(parent, width=width, height=height, wrap="word", font=get_font(),
                   relief="flat", bg=BG, fg=TEXT, highlightthickness=1,
                   highlightbackground=BTN_BORDER, highlightcolor=ACCENT)

class FButton(tk.Canvas):
    def __init__(self, parent, text, command, accent=False, width=None, height=34):
        self._label = text
        self._cmd = command
        self._accent = accent
        self._hover = False
        self._down = False
        try:
            font = tkfont.Font(family=(pick_fa() if SETTINGS["lang"]=="fa" else pick_en()), size=sz(10))
            self._wd = width if width else font.measure(text) + u(32)
        except Exception:
            self._wd = width or u(100)
        self._ht = u(height)
        super().__init__(parent, width=self._wd, height=self._ht, bg=parent.cget("bg"),
                         highlightthickness=0, bd=0, cursor="hand2")
        self.bind("<Enter>", lambda e: self._update(hover=True))
        self.bind("<Leave>", lambda e: self._update(hover=False, down=False))
        self.bind("<ButtonPress-1>", lambda e: self._update(down=True))
        self.bind("<ButtonRelease-1>", self._release)
        self._draw()

    def _update(self, hover=None, down=None):
        if hover is not None: self._hover = hover
        if down is not None: self._down = down
        self._draw()

    def _release(self, e):
        was_down = self._down
        self._update(down=False)
        if was_down and 0 <= e.x <= self._wd and 0 <= e.y <= self._ht and self._cmd:
            try:
                from audio import play
                play("click")
            except Exception:
                pass
            self._cmd()

    def _draw(self):
        self.delete("all")
        if self._accent:
            fill = ACCENT_PRESS if self._down else ACCENT_HOVER if self._hover else ACCENT
            outline, fg = fill, "#ffffff"
        else:
            fill = BTN_PRESS if self._down else BTN_HOVER if self._hover else BTN
            outline, fg = BTN_BORDER, TEXT
        round_rect(self, 1, 1, self._wd - 1, self._ht - 1, u(6), fill=fill, outline=outline)
        self.create_text(self._wd / 2, self._ht / 2, text=self._label, fill=fg, font=get_font(size=10))

    def set_accent(self, accent):
        if accent != self._accent:
            self._accent = accent
            self._draw()

    def set_label(self, text):
        if text != self._label:
            self._label = text
            self._draw()

def button_grid(parent, specs, total_width):
    half = (total_width - u(6)) // 2
    row = None
    for i, (label, cmd) in enumerate(specs):
        if i % 2 == 0:
            row = tk.Frame(parent, bg=parent.cget("bg"))
            row.pack(fill="x", pady=(u(6), 0))
        FButton(row, label, cmd, width=half, height=30).pack(
            side="left", padx=(0, u(6)) if i % 2 == 0 else 0)
'''

FILES["audio.py"] = '''"""Sound effects."""
import threading

try:
    import winsound
    HAS_WINSOUND = True
except ImportError:
    HAS_WINSOUND = False

def play(kind):
    def _run():
        if not HAS_WINSOUND:
            return
        try:
            if kind == "click":
                winsound.Beep(2200, 12)
            elif kind == "success":
                winsound.Beep(1600, 70); winsound.Beep(2100, 90)
            elif kind == "error":
                winsound.Beep(400, 180)
        except Exception:
            pass
    threading.Thread(target=_run, daemon=True).start()
'''

FILES["fikaro_api.py"] = '''"""Fikaro API."""
import json
import os
import time

try:
    import requests
except ImportError:
    requests = None

from config import SESSION_FILE, REVIEWS_FILE

FIKARO_URL = "https://api.fikaro.ir/learnpython/v1"
FIKARO_KEY = "apck_prod_6113606fd035d938e8081827965a19a06238d86ddac0d5b8677044a480457cd2"

SESSION = {"user": None, "token": None, "is_admin": False}

def _u2e(u):
    return f"{u}@learnpython.local"

def _e2u(e):
    if e and "@learnpython.local" in e:
        return e.replace("@learnpython.local", "")
    return e

def save_session():
    try:
        with open(SESSION_FILE, "w", encoding="utf-8") as f:
            json.dump({"user": SESSION["user"], "is_admin": SESSION["is_admin"], "token": SESSION["token"]}, f, ensure_ascii=False)
    except Exception:
        pass

def load_session():
    try:
        if os.path.exists(SESSION_FILE):
            with open(SESSION_FILE, "r", encoding="utf-8") as f:
                d = json.load(f)
            if d.get("user"):
                SESSION["user"] = d.get("user")
                SESSION["is_admin"] = bool(d.get("is_admin"))
                SESSION["token"] = d.get("token")
    except Exception:
        pass

def login(username, password):
    if not requests:
        return False, None, "requests not installed"
    try:
        r = requests.post(f"{FIKARO_URL}/auth/login",
                          json={"email": _u2e(username), "password": password}, timeout=10)
        if r.status_code == 200:
            data = r.json()
            SESSION["user"] = username
            SESSION["token"] = data.get("access_token")
            SESSION["is_admin"] = (username == "admin" or data.get("user", {}).get("role") == "admin")
            save_session()
            return True, data, None
        return False, None, "Invalid credentials"
    except Exception as e:
        return False, None, str(e)

def signup(username, password):
    if not requests:
        return False, None, "requests not installed"
    try:
        r = requests.post(f"{FIKARO_URL}/auth/signup",
                          json={"email": _u2e(username), "password": password}, timeout=10)
        if r.status_code == 201:
            return True, r.json(), None
        return False, None, "Username already taken"
    except Exception as e:
        return False, None, str(e)

def list_users():
    if not requests:
        return []
    try:
        r = requests.get(f"{FIKARO_URL}/user?limit=50",
                         headers={"Authorization": f"Bearer {FIKARO_KEY}"}, timeout=10)
        return r.json().get("data", []) if r.status_code == 200 else []
    except Exception:
        return []

def get_reviews():
    if not requests:
        return []
    try:
        r = requests.get(f"{FIKARO_URL}/reviews?limit=50&sort=-createdAt",
                         headers={"Authorization": f"Bearer {FIKARO_KEY}"}, timeout=10)
        if r.status_code == 200:
            srv = r.json().get("data", [])
            if srv:
                return srv
    except Exception:
        pass
    try:
        if os.path.exists(REVIEWS_FILE):
            with open(REVIEWS_FILE, "r", encoding="utf-8") as f:
                d = json.load(f)
                if isinstance(d, list):
                    return list(reversed(d))
    except Exception:
        pass
    return []

def submit_review(username, page_number, text, token):
    if not requests:
        return False, "requests not installed"
    try:
        r = requests.post(f"{FIKARO_URL}/reviews",
                          headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
                          json={"username": username, "ssadda": int(page_number), "review_text": text}, timeout=10)
        if r.status_code in (200, 201):
            return True, None
    except Exception:
        pass
    try:
        data = []
        if os.path.exists(REVIEWS_FILE):
            with open(REVIEWS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
        data.append({"username": username, "ssadda": str(page_number), "review_text": text, "createdAt": time.strftime("%Y-%m-%d %H:%M")})
        with open(REVIEWS_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True, "local"
    except Exception:
        return False, "Error"
'''

FILES["shapes.py"] = '''"""Shape definitions and drawing."""
import copy
import math

def _r(pts):
    return [(round(x, 4), round(y, 4)) for x, y in pts]

def _star(n=5, inner=0.4):
    pts = []
    for i in range(n * 2):
        rad = 0.5 if i % 2 == 0 else 0.5 * inner
        a = -math.pi / 2 + i * math.pi / n
        pts.append((0.5 + rad * math.cos(a), 0.5 + rad * math.sin(a)))
    return _r(pts)

_RIGHT = [(0, .3), (.6, .3), (.6, 0), (1, .5), (.6, 1), (.6, .7), (0, .7)]

def _poly(cat, label, pts):
    return {"cat": cat, "label": label, "kind": "poly", "pts": _r(pts)}

def _widget(label, w, h, **defaults):
    return {"cat": "Widgets", "label": label, "kind": "widget", "size": (w, h), "defaults": defaults}

SHAPES = {
    "w_label": _widget("Label", 140, 32, text="Label", fill="", fg="#1b1b1b", size=14, bold=False, align="left"),
    "w_button": _widget("Button", 140, 40, text="Button", fill="", fg="", size=14, bold=False, action="handler", arg=""),
    "w_entry": _widget("Entry", 220, 36, placeholder="Type here", password=False, fill="", fg="", size=14),
    "w_textbox": _widget("Text box", 300, 160, text="", readonly=False, mono=False, fill="", fg="", size=14),
    "w_dropdown": _widget("Dropdown", 180, 36, values="Option 1, Option 2", default="", fill="", fg="", size=14),
    "w_slider": _widget("Slider", 200, 24, vmin=0, vmax=100, value=50, fill="", fg=""),
    "w_checkbox": _widget("Check box", 160, 28, text="Check box", checked=False, fill="", fg="", size=14),
    "w_card": _widget("Card", 300, 200, fill="#ebebeb", radius=12),
    "w_scroll": _widget("Scroll area", 300, 200, fill="#ebebeb", radius=12),
    "line": {"cat": "Lines", "label": "Line", "kind": "line"},
    "arrow_line": {"cat": "Lines", "label": "Arrow", "kind": "line", "arrow": "last"},
    "line_double": {"cat": "Lines", "label": "Double Arrow", "kind": "line", "arrow": "both"},
    "rect": _poly("Rectangles", "Rectangle", [(0, 0), (1, 0), (1, 1), (0, 1)]),
    "rounded": {"cat": "Rectangles", "label": "Rounded Rectangle", "kind": "rrect"},
    "snip": _poly("Rectangles", "Snip Rectangle", [(0, 0), (.8, 0), (1, .2), (1, 1), (0, 1)]),
    "ellipse": {"cat": "Basic Shapes", "label": "Oval", "kind": "oval"},
    "triangle": _poly("Basic Shapes", "Triangle", [(.5, 0), (1, 1), (0, 1)]),
    "right_triangle": _poly("Basic Shapes", "Right Triangle", [(0, 0), (1, 1), (0, 1)]),
    "diamond": _poly("Basic Shapes", "Diamond", [(.5, 0), (1, .5), (.5, 1), (0, .5)]),
    "pentagon": _poly("Basic Shapes", "Pentagon", [(.5, 0), (1, .38), (.81, 1), (.19, 1), (0, .38)]),
    "hexagon": _poly("Basic Shapes", "Hexagon", [(.25, 0), (.75, 0), (1, .5), (.75, 1), (.25, 1), (0, .5)]),
    "star": _poly("Basic Shapes", "Star", _star()),
    "plus": _poly("Basic Shapes", "Cross", [(.35, 0), (.65, 0), (.65, .35), (1, .35), (1, .65), (.65, .65), (.65, 1), (.35, 1), (.35, .65), (0, .65), (0, .35), (.35, .35)]),
    "arrow_right": _poly("Block Arrows", "Right Arrow", _RIGHT),
    "arrow_left": _poly("Block Arrows", "Left Arrow", [(1 - x, y) for x, y in _RIGHT]),
    "arrow_up": _poly("Block Arrows", "Up Arrow", [(y, 1 - x) for x, y in _RIGHT]),
    "arrow_down": _poly("Block Arrows", "Down Arrow", [(y, x) for x, y in _RIGHT]),
}

BASE_NAME = {"w_label": "label", "w_button": "button", "w_entry": "entry",
             "w_textbox": "textbox", "w_dropdown": "dropdown", "w_slider": "slider",
             "w_checkbox": "checkbox", "w_card": "card", "w_scroll": "scroll"}
QUICK_WIDGETS = {"w_card", "w_scroll"}
CATEGORIES = ["Widgets", "Lines", "Rectangles", "Basic Shapes", "Block Arrows"]

def widget_kind(shape):
    return SHAPES[shape]["kind"] == "widget"

def is_button(it):
    return it["shape"] == "w_button" or it.get("role") == "button"

def new_item(shape, x, y, name):
    s = SHAPES[shape]
    it = {"shape": shape, "name": name, "x1": x, "y1": y, "x2": x, "y2": y,
          "role": "none", "text": "", "fill": "#dbeafe", "action": "", "arg": ""}
    if s["kind"] == "line":
        it["fill"] = "#333333"
    elif s["kind"] == "widget":
        it.update(copy.deepcopy(s["defaults"]))
    return it

def z_key(it):
    if not widget_kind(it["shape"]):
        return 0
    return 1 if it["shape"] in ("w_card", "w_scroll") else 2

def z_order(items):
    return sorted(items, key=z_key)

def _rrect(c, x1, y1, x2, y2, r, **kw):
    r = max(0, min(r, (x2 - x1) / 2, (y2 - y1) / 2))
    pts = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y2 - r, x2, y2,
           x2 - r, y2, x1 + r, y2, x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
    return c.create_polygon(pts, smooth=True, **kw)

def draw_shape(canvas, it, scale=1.0, font_helper=None):
    s = SHAPES[it["shape"]]
    x1, y1, x2, y2 = (it[k] * scale for k in ("x1", "y1", "x2", "y2"))
    fill = it["fill"]
    if s["kind"] == "line":
        return [canvas.create_line(x1, y1, x2, y2, width=max(1, round(3 * scale)),
                                   fill=fill or "#333333", arrow=s.get("arrow", "none"),
                                   capstyle="round")]
    l, r = min(x1, x2), max(x1, x2)
    t, b = min(y1, y2), max(y1, y2)
    w, h = r - l, b - t
    style = dict(fill=fill, outline="#444444", width=max(1, round(2 * scale)))
    if s["kind"] == "oval":
        ids = [canvas.create_oval(l, t, r, b, **style)]
    elif s["kind"] == "rrect":
        k = min(w, h) * 0.25
        ids = [_rrect(canvas, l, t, r, b, k, **style)]
    else:
        pts = [c for px, py in s["pts"] for c in (l + px * w, t + py * h)]
        ids = [canvas.create_polygon(pts, **style)]
    if it["role"] in ("button", "text") and it["text"]:
        fnt = font_helper(size=14) if font_helper else ("Arial", 14)
        ids.append(canvas.create_text((l + r) / 2, (t + b) / 2, text=it["text"],
                                      fill=it.get("fg") or "#111111", font=fnt,
                                      width=max(w - 12 * scale, 10)))
    return ids

def draw_widget(canvas, it, scale=1.0, font_helper=None):
    t = it["shape"]
    x1, x2 = sorted((it["x1"] * scale, it["x2"] * scale))
    y1, y2 = sorted((it["y1"] * scale, it["y2"] * scale))
    w, h = x2 - x1, y2 - y1
    cy = (y1 + y2) / 2
    fill = it.get("fill") or ""
    fg = it.get("fg") or ""
    fnt = font_helper(size=int(it.get("size", 14)), bold=it.get("bold")) if font_helper else ("Arial", 14)
    r = max(2, round(8 * scale))
    ids = []

    if t == "w_label":
        if fill:
            ids.append(_rrect(canvas, x1, y1, x2, y2, r, fill=fill, outline=fill))
        else:
            ids.append(canvas.create_rectangle(x1, y1, x2, y2, outline="#c9d3df", dash=(2, 3)))
        tx, anchor = {"left": (x1 + 6 * scale, "w"), "center": ((x1 + x2) / 2, "center"),
                      "right": (x2 - 6 * scale, "e")}.get(it.get("align", "left"), (x1 + 6 * scale, "w"))
        ids.append(canvas.create_text(tx, cy, text=it.get("text", ""), anchor=anchor,
                                      fill=fg or "#1b1b1b", font=fnt, width=max(w - 12 * scale, 10)))
    elif t == "w_button":
        ids.append(_rrect(canvas, x1, y1, x2, y2, r, fill=fill or "#3b8ed0", outline=fill or "#3b8ed0"))
        ids.append(canvas.create_text((x1 + x2) / 2, cy, text=it.get("text", ""),
                                      fill=fg or "#ffffff", font=fnt, width=max(w - 12 * scale, 10)))
    elif t == "w_entry":
        ids.append(_rrect(canvas, x1, y1, x2, y2, r, fill=fill or "#f9f9fa", outline="#979da2"))
        txt = ("\\u25cf" * 8) if it.get("password") else (it.get("placeholder") or "")
        col = (fg or "#1b1b1b") if it.get("password") else "#8a8f94"
        ids.append(canvas.create_text(x1 + 10 * scale, cy, text=txt, anchor="w", fill=col, font=fnt))
    elif t == "w_textbox":
        ids.append(_rrect(canvas, x1, y1, x2, y2, max(2, round(6 * scale)), fill=fill or "#f9f9fa", outline="#979da2"))
        body = it.get("text") or "Text box"
        ids.append(canvas.create_text(x1 + 10 * scale, y1 + 8 * scale, text=body, anchor="nw",
                                      fill=(fg or "#1b1b1b") if it.get("text") else "#8a8f94",
                                      font=fnt, width=max(w - 20 * scale, 10)))
    elif t == "w_dropdown":
        ids.append(_rrect(canvas, x1, y1, x2, y2, r, fill=fill or "#3b8ed0", outline=fill or "#3b8ed0"))
        vals = [v.strip() for v in str(it.get("values", "")).split(",") if v.strip()]
        shown = it.get("default") or (vals[0] if vals else "")
        ids.append(canvas.create_text(x1 + 12 * scale, cy, text=shown, anchor="w", fill=fg or "#ffffff", font=fnt))
        ids.append(canvas.create_text(x2 - 12 * scale, cy, text="\\u25be", anchor="e", fill=fg or "#ffffff", font=fnt))
    elif t == "w_slider":
        lo, hi = it.get("vmin", 0), it.get("vmax", 100)
        frac = 0.5 if hi == lo else min(1.0, max(0.0, (it.get("value", 0) - lo) / (hi - lo)))
        a, b = x1 + 9 * scale, x2 - 9 * scale
        kx = a + (b - a) * frac
        tw = max(3, round(6 * scale))
        ids.append(canvas.create_line(a, cy, b, cy, width=tw, fill="#aab0b5", capstyle="round"))
        ids.append(canvas.create_line(a, cy, kx, cy, width=tw, fill=fill or "#3b8ed0", capstyle="round"))
        kr = min(h / 2, 9 * scale)
        ids.append(canvas.create_oval(kx - kr, cy - kr, kx + kr, cy + kr, fill=fill or "#3b8ed0", outline=""))
    elif t == "w_checkbox":
        bs = min(h, 22 * scale)
        ids.append(_rrect(canvas, x1, cy - bs / 2, x1 + bs, cy + bs / 2, max(2, round(4 * scale)),
                          fill="#3b8ed0" if it.get("checked") else "#ffffff", outline="#3b8ed0"))
        if it.get("checked"):
            ids.append(canvas.create_text(x1 + bs / 2, cy, text="\\u2713", fill="#ffffff", font=("Arial", 10, "bold")))
        ids.append(canvas.create_text(x1 + bs + 8 * scale, cy, text=it.get("text", ""), anchor="w", fill=fg or "#1b1b1b", font=fnt))
    else:
        rad = max(2, round(int(it.get("radius", 12) or 0) * scale))
        ids.append(_rrect(canvas, x1, y1, x2, y2, rad, fill=fill or "#ebebeb", outline="#d0d0d0"))
    return ids

def draw_item(canvas, it, scale=1.0, font_helper=None):
    if widget_kind(it["shape"]):
        return draw_widget(canvas, it, scale, font_helper)
    return draw_shape(canvas, it, scale, font_helper)
'''

FILES["editor_actions.py"] = '''"""Action runner for buttons."""
import io
import os
import subprocess
import sys
import webbrowser
from contextlib import redirect_stdout
from tkinter import messagebox


def run_action(it, root, goto=None, back=None):
    action, arg = it.get("action"), it.get("arg", "")
    try:
        if action == "message":
            messagebox.showinfo("Message", arg or "Hello!")
        elif action == "page":
            if goto:
                goto(arg)
        elif action == "back":
            if back:
                back()
        elif action == "web":
            webbrowser.open(arg if "://" in arg else "https://" + arg)
        elif action == "open":
            if sys.platform.startswith("win"):
                os.startfile(arg)
            elif sys.platform == "darwin":
                subprocess.Popen(["open", arg])
            else:
                subprocess.Popen(["xdg-open", arg])
        elif action == "code":
            import tkinter as tk
            safe_globals = {"root": root, "tk": tk, "messagebox": messagebox}
            buf = io.StringIO()
            with redirect_stdout(buf):
                exec(arg, safe_globals)
            out = buf.getvalue().strip()
            if out:
                messagebox.showinfo("Output", out)
            else:
                messagebox.showinfo("Done", "Code executed (no output).")
        elif action == "quit":
            root.destroy()
    except Exception as exc:
        messagebox.showerror("Error", f"{type(exc).__name__}: {exc}")
'''

FILES["exporter.py"] = '''"""Generate runnable CustomTkinter code."""
import inspect
import pprint
from shapes import SHAPES, widget_kind, is_button, z_order

CTK_HEAD = """# Generated by Shape Studio
import os
import subprocess
import sys
import tkinter as tk
import webbrowser
from tkinter import messagebox
import customtkinter as ctk

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")
"""

CTK_APP = """class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("My App")
        self.geometry("__W__x__H__")
        self.resizable(False, False)
        self.pages = {}
        self.history = []
        self.current = None
__BUILD_CALLS__
        self.show_page("__FIRST__", remember=False)

    def show_page(self, pid, remember=True):
        if pid not in self.pages:
            messagebox.showerror("Error", "This page no longer exists.")
            return
        if remember and self.current:
            self.history.append(self.current)
        if self.current:
            self.pages[self.current].place_forget()
        self.current = pid
        self.pages[pid].place(x=0, y=0)

    def go_back(self):
        if self.history:
            self.show_page(self.history.pop(), remember=False)

    def do(self, action, arg=""):
        run_action({"action": action, "arg": arg}, self, self.show_page, self.go_back)

    def draw_shapes(self, page, pid):
        canvas = tk.Canvas(page, width=__W__, height=__H__, bg="white", highlightthickness=0)
        canvas.place(x=0, y=0)
        for it in SHAPE_ITEMS[pid]:
            ids = draw_shape(canvas, it, 1.0)
            if it["role"] == "button":
                for i in ids:
                    canvas.tag_bind(i, "<Button-1>", lambda e, it=it: self.on_shape_click(it))
                    canvas.tag_bind(i, "<Enter>", lambda e: canvas.config(cursor="hand2"))
                    canvas.tag_bind(i, "<Leave>", lambda e: canvas.config(cursor=""))

    def on_shape_click(self, it):
        if it["action"] == "handler":
            getattr(self, "on_%s_click" % it["name"])()
        else:
            self.do(it["action"], it["arg"])

"""

RUN_ACTION_SRC = """def run_action(it, root, goto=None, back=None):
    action, arg = it.get("action"), it.get("arg", "")
    try:
        if action == "message":
            messagebox.showinfo("Message", arg or "Hello!")
        elif action == "page":
            if goto:
                goto(arg)
        elif action == "back":
            if back:
                back()
        elif action == "web":
            webbrowser.open(arg if "://" in arg else "https://" + arg)
        elif action == "open":
            if sys.platform.startswith("win"):
                os.startfile(arg)
            elif sys.platform == "darwin":
                subprocess.Popen(["open", arg])
            else:
                subprocess.Popen(["xdg-open", arg])
        elif action == "code":
            exec(arg, {"root": root})
        elif action == "quit":
            root.destroy()
    except Exception as exc:
        messagebox.showerror("Error", str(exc))
"""

def _norm(it):
    d = dict(it)
    if SHAPES[d["shape"]]["kind"] != "line":
        d["x1"], d["x2"] = sorted((d["x1"], d["x2"]))
        d["y1"], d["y2"] = sorted((d["y1"], d["y2"]))
    for k in ("x1", "y1", "x2", "y2"):
        d[k] = int(round(d[k]))
    return d

def gen_widget(it):
    t, n = it["shape"], it["name"]
    w, h = max(1, it["x2"] - it["x1"]), max(1, it["y2"] - it["y1"])
    size = [f"width={w}", f"height={h}"]
    def col(key, arg):
        return [f"{arg}={it[key]!r}"] if it.get(key) else []
    post = []
    if t == "w_label":
        anchor = {"left": "w", "center": "center", "right": "e"}.get(it.get("align"), "w")
        cls = "CTkLabel"
        kw = [f"text={it.get('text', '')!r}"] + size + [f"font=ctk.CTkFont(size={it.get('size', 14)})", f"anchor={anchor!r}"] + col("fg", "text_color") + col("fill", "fg_color")
    elif t == "w_button":
        cls = "CTkButton"
        if it.get("action") == "handler":
            cmd = [f"command=self.on_{n}_click"]
        elif it.get("action"):
            cmd = [f"command=lambda: self.do({it['action']!r}, {it.get('arg', '')!r})"]
        else:
            cmd = []
        kw = [f"text={it.get('text', '')!r}"] + size + [f"font=ctk.CTkFont(size={it.get('size', 14)})"] + cmd + col("fill", "fg_color") + col("fg", "text_color")
    elif t == "w_entry":
        cls = "CTkEntry"
        kw = size + [f"font=ctk.CTkFont(size={it.get('size', 14)})"]
        if it.get("placeholder"):
            kw.append(f"placeholder_text={it['placeholder']!r}")
        if it.get("password"):
            kw.append("show='\\u25cf'")
        kw += col("fg", "text_color") + col("fill", "fg_color")
    elif t == "w_textbox":
        cls = "CTkTextbox"
        kw = size + [f"font=ctk.CTkFont(size={it.get('size', 14)})", "wrap='word'"] + col("fg", "text_color") + col("fill", "fg_color")
        if it.get("text"):
            post.append(f'self.{n}.insert("1.0", {it["text"]!r})')
        if it.get("readonly"):
            post.append(f'self.{n}.configure(state="disabled")')
    elif t == "w_dropdown":
        cls = "CTkOptionMenu"
        vals = [v.strip() for v in str(it.get("values", "")).split(",") if v.strip()] or [""]
        kw = [f"values={vals!r}"] + size + [f"font=ctk.CTkFont(size={it.get('size', 14)})"] + col("fg", "text_color") + col("fill", "fg_color")
        default = it.get("default") if it.get("default") in vals else vals[0]
        post.append(f"self.{n}.set({default!r})")
    elif t == "w_slider":
        cls = "CTkSlider"
        lo, hi = int(it.get("vmin", 0)), int(it.get("vmax", 100))
        if hi <= lo:
            hi = lo + 1
        kw = [f"from_={lo}", f"to={hi}"] + size + col("fill", "progress_color")
        post.append(f"self.{n}.set({int(it.get('value', lo))})")
    elif t == "w_checkbox":
        cls = "CTkCheckBox"
        kw = [f"text={it.get('text', '')!r}"] + size + [f"font=ctk.CTkFont(size={it.get('size', 14)})"] + col("fg", "text_color")
        if it.get("checked"):
            post.append(f"self.{n}.select()")
    else:
        cls = "CTkFrame" if t == "w_card" else "CTkScrollableFrame"
        kw = size + [f"corner_radius={int(it.get('radius', 12) or 0)}"] + col("fill", "fg_color")
    lines = [f"        self.{n} = ctk.{cls}(page, " + ", ".join(kw) + ")",
             f"        self.{n}.place(x={it['x1']}, y={it['y1']})"]
    lines += ["        " + p for p in post]
    return lines

def build_export_ctk(pages, width, height):
    from shapes import draw_shape as ds
    shape_items = {}
    used = set()
    builds = []
    handlers = []
    widget_notes = []
    seen_handlers = set()
    for p in pages:
        items = [_norm(i) for i in p["items"]]
        shapes = [d for d in items if not widget_kind(d["shape"])]
        widgets = [d for d in z_order(items) if widget_kind(d["shape"])]
        shape_items[p["id"]] = shapes
        used.update(d["shape"] for d in shapes)
        lines = [f"    def build_{p['id']}(self):",
                 f"        page = ctk.CTkFrame(self, width={width}, height={height}, corner_radius=0, fg_color='white')",
                 f"        self.pages[{p['id']!r}] = page"]
        if shapes:
            lines.append(f"        self.draw_shapes(page, {p['id']!r})")
        for wd in widgets:
            lines += gen_widget(wd)
            if wd["shape"] not in ("w_card", "w_scroll"):
                widget_notes.append(f"    #   self.{wd['name']}   {SHAPES[wd['shape']]['label']}")
        builds.append("\\n".join(lines))
        for d in items:
            if is_button(d) and d.get("action") == "handler" and d["name"] not in seen_handlers:
                seen_handlers.add(d["name"])
                handlers.append(d["name"])
    parts = [
        CTK_HEAD,
        "SHAPES = " + pprint.pformat({k: SHAPES[k] for k in sorted(used)}, width=100),
        "SHAPE_ITEMS = " + pprint.pformat(shape_items, width=100),
        inspect.getsource(ds),
        RUN_ACTION_SRC,
    ]
    calls = "\\n".join(f"        self.build_{p['id']}()" for p in pages)
    top = (CTK_APP.replace("__BUILD_CALLS__", calls)
           .replace("__FIRST__", pages[0]["id"])
           .replace("__W__", str(width))
           .replace("__H__", str(height)))
    your = ["", "    # =====================  YOUR CODE  =====================",
            "    # Widgets you can use inside your functions:"]
    your += widget_notes or ["    #   (no widgets on your pages yet)"]
    for name in handlers:
        your += ["", f"    def on_{name}_click(self):",
                 "        # TODO: write what this button should do.", "        pass"]
    parts.append(top + "\\n\\n".join(builds) + "\\n" + "\\n".join(your) + "\\n")
    parts.append('if __name__ == "__main__":\\n    App().mainloop()\\n')
    return "\\n\\n\\n".join(parts)
'''

FILES["dialogs.py"] = '''"""All popup dialogs."""
import threading
import tkinter as tk
from tkinter import ttk, messagebox

import config
from config import (tr, get_font, sz, u, FButton, make_entry, make_textbox,
                    BG, CARD, BORDER, TEXT, SUBTLE, ACCENT, BTN_BORDER, HOVER_TINT)
from shapes import SHAPES, CATEGORIES, draw_item, new_item, QUICK_WIDGETS
from fikaro_api import SESSION, login, signup, list_users, get_reviews, submit_review, save_session
import audio

ACTIONS = [
    ("Call my own function (I write the code)", "handler"),
    ("Show a message", "message"),
    ("Open a page", "page"),
    ("Go back to the previous page", "back"),
    ("Open a web page", "web"),
    ("Open a file / program", "open"),
    ("Run Python code", "code"),
    ("Close the app", "quit"),
]
CODE_TO_LABEL = {code: label for label, code in ACTIONS}
LABEL_TO_CODE = {label: code for label, code in ACTIONS}
ARG_HINT = {"message": "Message text", "web": "Web address (URL)",
            "open": "File or program path", "code": "Python code (runs on click)"}


class ActionPicker(tk.Frame):
    def __init__(self, parent, it, pages, current_id, bg=None):
        super().__init__(parent, bg=bg or BG)
        self.page_ids = [pid for pid, _ in pages]
        current_code = it.get("action") or "handler"
        self.action = tk.StringVar(value=CODE_TO_LABEL.get(current_code, ACTIONS[0][0]))
        target = it.get("arg") if current_code == "page" else None
        if target not in self.page_ids:
            others = [p for p in self.page_ids if p != current_id]
            target = others[0] if others else (self.page_ids[0] if self.page_ids else None)
        self.page_var = tk.StringVar(value=dict(pages).get(target, ""))

        tk.Label(self, text=tr("action"), font=get_font(size=9), fg=SUBTLE, bg=bg or BG).grid(row=0, column=0, sticky="w")
        self.combo = ttk.Combobox(self, textvariable=self.action, state="readonly",
                                  values=[label for label, _ in ACTIONS], width=40, font=get_font())
        self.combo.grid(row=1, column=0, sticky="we", pady=(u(4), 0))
        self.combo.bind("<<ComboboxSelected>>", lambda e: self._update_visibility())

        self.arg_label = tk.Label(self, text="", font=get_font(size=9), fg=SUBTLE, bg=bg or BG)
        self.arg_label.grid(row=2, column=0, sticky="w", pady=(u(10), 0))
        self.arg_text = make_textbox(self)
        self.arg_text.grid(row=3, column=0, sticky="we", pady=(u(4), 0))
        if current_code != "page":
            self.arg_text.insert("1.0", it.get("arg", ""))

        self.page_combo = ttk.Combobox(self, textvariable=self.page_var, state="readonly",
                                       values=[n for _, n in pages], width=40, font=get_font())
        self.page_combo.grid(row=3, column=0, sticky="we", pady=(u(4), 0))

        self._update_visibility()

    def _current_code(self):
        return LABEL_TO_CODE.get(self.action.get(), "handler")

    def _update_visibility(self):
        self.arg_label.grid_remove()
        self.arg_text.grid_remove()
        self.page_combo.grid_remove()
        act = self._current_code()
        if act == "page":
            self.arg_label.config(text="Which page should it open?")
            self.arg_label.grid()
            self.page_combo.grid()
            if self.page_combo.current() < 0 and self.page_ids:
                self.page_combo.current(0)
                self.page_var.set(self.page_combo.get())
        elif act in ARG_HINT:
            self.arg_label.config(text=ARG_HINT[act])
            self.arg_label.grid()
            self.arg_text.grid()

    def get(self):
        act = self._current_code()
        arg = ""
        if act == "page":
            idx = self.page_combo.current()
            if 0 <= idx < len(self.page_ids):
                arg = self.page_ids[idx]
            elif self.page_ids:
                arg = self.page_ids[0]
        elif act in ARG_HINT:
            arg = self.arg_text.get("1.0", "end").strip()
        return {"action": act, "arg": arg}


class RoleDialog(tk.Toplevel):
    def __init__(self, parent, it, pages, current_id):
        super().__init__(parent, bg=BG)
        self.title("Shape settings")
        self.transient(parent)
        self.resizable(False, False)
        self.result = None
        self.role = tk.StringVar(value="text" if it["role"] == "text" else "button")
        self.text = tk.StringVar(value=it.get("text", ""))

        frm = tk.Frame(self, bg=BG)
        frm.pack(padx=u(22), pady=u(18))
        tk.Label(frm, text="What should this shape be?", font=get_font(bold=True, size=13),
                 bg=BG, fg=TEXT).grid(row=0, column=0, sticky="w")
        seg = tk.Frame(frm, bg=BG)
        seg.grid(row=1, column=0, sticky="w", pady=(u(10), u(12)))
        self.btn_button = FButton(seg, "Button", lambda: self._set_role("button"), width=u(120))
        self.btn_button.pack(side="left", padx=(0, u(6)))
        self.btn_text = FButton(seg, "Text", lambda: self._set_role("text"), width=u(120))
        self.btn_text.pack(side="left")

        tk.Label(frm, text="Text inside the shape", font=get_font(size=9), fg=SUBTLE, bg=BG).grid(row=2, column=0, sticky="w")
        self.entry = make_entry(frm, self.text)
        self.entry.config(width=44)
        self.entry.grid(row=3, column=0, sticky="we", ipady=u(5))
        self.entry.bind("<Return>", lambda e: self._ok())

        self.picker = ActionPicker(frm, it, pages, current_id)
        self.picker.grid(row=4, column=0, sticky="we", pady=(u(14), 0))

        btns = tk.Frame(frm, bg=BG)
        btns.grid(row=5, column=0, sticky="e", pady=(u(18), 0))
        FButton(btns, "Cancel", self._cancel, width=u(100)).pack(side="left", padx=(0, u(8)))
        FButton(btns, "OK", self._ok, accent=True, width=u(100)).pack(side="left")

        self._set_role(self.role.get())
        self.protocol("WM_DELETE_WINDOW", self._cancel)
        self.bind("<Escape>", lambda e: self._cancel())
        self.geometry(f"+{parent.winfo_rootx() + u(160)}+{parent.winfo_rooty() + u(120)}")
        self.entry.focus_set()
        try:
            self.grab_set()
        except tk.TclError:
            pass

    def _set_role(self, role):
        self.role.set(role)
        self.btn_button.set_accent(role == "button")
        self.btn_text.set_accent(role == "text")
        if role == "button":
            self.picker.grid()
        else:
            self.picker.grid_remove()

    def _ok(self):
        role = self.role.get()
        self.result = {"role": role, "text": self.text.get(), "action": "", "arg": ""}
        if role == "button":
            self.result.update(self.picker.get())
        self.destroy()

    def _cancel(self):
        self.result = None
        self.destroy()


class WidgetDialog(tk.Toplevel):
    def __init__(self, parent, it, pages, current_id, taken):
        super().__init__(parent, bg=BG)
        label = SHAPES[it["shape"]]["label"]
        self.title(f"{label} settings")
        self.transient(parent)
        self.resizable(False, False)
        self.it = it
        self.taken = taken
        self.result = None
        self.fields = {}
        self.picker = None

        frm = tk.Frame(self, bg=BG)
        frm.pack(padx=u(22), pady=u(18))
        tk.Label(frm, text=f"{label} settings", font=get_font(bold=True, size=13),
                 bg=BG, fg=TEXT).grid(row=0, column=0, sticky="w")

        specs = [("name", "Name (used in code)", "name")]
        if it["shape"] == "w_label":
            specs += [("text", "Text", "text"), ("size", "Font size", "int"),
                      ("bold", "Bold", "bool"), ("align", "Align", "choice:left,center,right")]
        elif it["shape"] == "w_button":
            specs += [("text", "Text", "text"), ("size", "Font size", "int")]
        elif it["shape"] == "w_entry":
            specs += [("placeholder", "Placeholder", "text"), ("password", "Password", "bool")]
        elif it["shape"] == "w_dropdown":
            specs += [("values", "Values (comma separated)", "text"), ("default", "Default", "text")]
        elif it["shape"] == "w_checkbox":
            specs += [("text", "Text", "text"), ("checked", "Checked", "bool")]
        elif it["shape"] == "w_slider":
            specs += [("vmin", "Min", "int"), ("vmax", "Max", "int"), ("value", "Value", "int")]

        row = 1
        first_entry = None
        for key, text_label, kind in specs:
            if kind == "bool":
                var = tk.BooleanVar(value=bool(it.get(key)))
                ttk.Checkbutton(frm, text=text_label, variable=var).grid(row=row, column=0, sticky="w", pady=(u(8), 0))
                self.fields[key] = (kind, var)
            else:
                tk.Label(frm, text=text_label, font=get_font(size=9), fg=SUBTLE, bg=BG).grid(row=row, column=0, sticky="w", pady=(u(10), 0))
                row += 1
                if kind.startswith("choice:"):
                    var = tk.StringVar(value=str(it.get(key, kind[7:].split(",")[0])))
                    ttk.Combobox(frm, textvariable=var, values=kind[7:].split(","),
                                 state="readonly", width=44).grid(row=row, column=0, sticky="we", pady=(u(3), 0))
                    self.fields[key] = (kind, var)
                else:
                    var = tk.StringVar(value=str(it.get(key, "")))
                    entry = make_entry(frm, var)
                    entry.config(width=46)
                    entry.grid(row=row, column=0, sticky="we", pady=(u(3), 0), ipady=u(5))
                    if first_entry is None:
                        first_entry = entry
                    self.fields[key] = (kind, var)
            row += 1

        if it["shape"] == "w_button":
            self.picker = ActionPicker(frm, it, pages, current_id)
            self.picker.grid(row=row, column=0, sticky="we", pady=(u(14), 0))
            row += 1

        btns = tk.Frame(frm, bg=BG)
        btns.grid(row=row, column=0, sticky="e", pady=(u(18), 0))
        FButton(btns, "Cancel", self._cancel, width=u(100)).pack(side="left", padx=(0, u(8)))
        FButton(btns, "OK", self._ok, accent=True, width=u(100)).pack(side="left")

        self.protocol("WM_DELETE_WINDOW", self._cancel)
        self.bind("<Escape>", lambda e: self._cancel())
        self.geometry(f"+{parent.winfo_rootx() + u(160)}+{parent.winfo_rooty() + u(80)}")
        if first_entry is not None:
            first_entry.focus_set()
        try:
            self.grab_set()
        except tk.TclError:
            pass

    def _ok(self):
        result = {}
        for key, (kind, ref) in self.fields.items():
            if kind == "bool":
                result[key] = bool(ref.get())
            elif kind == "int":
                try:
                    result[key] = int(float(ref.get()))
                except ValueError:
                    result[key] = self.it.get(key, 0)
            elif kind == "name":
                raw = ref.get().strip() or self.it["name"]
                import re, keyword
                name = re.sub(r"\\W", "_", raw)
                if name and name[0].isdigit():
                    name = "w_" + name
                if keyword.iskeyword(name):
                    name += "_w"
                base, n = name, 2
                while name in self.taken:
                    name = f"{base}_{n}"; n += 1
                result[key] = name
            else:
                result[key] = ref.get()
        if "vmin" in result and result.get("vmax", 0) <= result["vmin"]:
            result["vmax"] = result["vmin"] + 1
        if self.picker:
            result.update(self.picker.get())
        self.result = result
        self.destroy()

    def _cancel(self):
        self.result = None
        self.destroy()


class ShapeGallery(tk.Toplevel):
    CELL = 38
    def __init__(self, app):
        super().__init__(app.root, bg=CARD)
        self.app = app
        self.title("Insert")
        self.transient(app.root)
        self.resizable(False, False)
        self.status = tk.StringVar(value="Choose something to draw")

        container = tk.Frame(self, bg=CARD)
        container.pack(fill="both", expand=True, padx=u(14), pady=u(12))
        canvas = tk.Canvas(container, bg=CARD, highlightthickness=0, width=u(320), height=u(450))
        scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
        frm = tk.Frame(canvas, bg=CARD)
        frm.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=frm, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        canvas.bind("<Enter>", lambda e: canvas.bind_all("<MouseWheel>",
                    lambda ev: canvas.yview_scroll(int(-1 * (ev.delta / 120)), "units")))
        canvas.bind("<Leave>", lambda e: canvas.unbind_all("<MouseWheel>"))

        for cat in CATEGORIES:
            tk.Label(frm, text=cat, font=get_font(bold=True, size=10), fg=SUBTLE,
                     bg=CARD).pack(anchor="w", pady=(u(8), u(4)), padx=u(10))
            row = tk.Frame(frm, bg=CARD)
            row.pack(anchor="w", padx=u(10))
            names = [n for n, s in SHAPES.items() if s["cat"] == cat]
            for i, name in enumerate(names):
                size = u(self.CELL)
                c = tk.Canvas(row, width=size, height=size, bg=CARD,
                              highlightthickness=1, highlightbackground=CARD, cursor="hand2")
                c.grid(row=i // 8, column=i % 8, padx=u(1), pady=u(1))
                draw_item(c, self._icon_item(name), config.S, get_font)
                c.bind("<Enter>", lambda e, n=name, c=c: (
                    c.config(bg=HOVER_TINT, highlightbackground=ACCENT),
                    self.status.set(SHAPES[n]["label"])))
                c.bind("<Leave>", lambda e, c=c: c.config(bg=CARD, highlightbackground=CARD))
                c.bind("<Button-1>", lambda e, n=name: self._pick(n))

        tk.Label(self, textvariable=self.status, fg=SUBTLE, bg=CARD,
                 font=get_font(size=9)).pack(anchor="w", padx=u(14), pady=(0, u(10)))
        self.bind("<Escape>", lambda e: self.destroy())

    def _icon_item(self, name):
        s = SHAPES[name]
        it = new_item(name, 8, 8, name)
        it["x2"], it["y2"] = 30, 30
        if s["kind"] == "widget":
            it.update(size=7, x1=3, x2=35, y1=11, y2=27)
            if "text" in it:
                it["text"] = "Ab"
            if name in QUICK_WIDGETS:
                it["y1"], it["y2"] = 6, 32
            it["placeholder"] = ".."
        else:
            it["x1"], it["y1"] = 4, 4
            it["x2"], it["y2"] = 34, 34
        return it

    def _pick(self, name):
        self.destroy()
        self.app.choose_shape(name)


class SettingsWindow(tk.Toplevel):
    def __init__(self, app):
        super().__init__(app.root, bg=BG)
        self.app = app
        self.title(tr("settings"))
        self.transient(app.root)
        self.resizable(False, False)
        self.geometry(f"+{app.root.winfo_rootx() + 200}+{app.root.winfo_rooty() + 100}")

        frm = tk.Frame(self, bg=BG)
        frm.pack(padx=u(20), pady=u(20), fill="both", expand=True)
        tk.Label(frm, text=tr("settings"), font=get_font(bold=True, size=14),
                 bg=BG, fg=ACCENT).pack(anchor="w", pady=(0, 20))

        tk.Label(frm, text=tr("lang"), font=get_font(bold=True), bg=BG, fg=SUBTLE).pack(anchor="w")
        lf = tk.Frame(frm, bg=BG)
        lf.pack(fill="x", pady=(5, 15))
        FButton(lf, "فارسی", lambda: self._change("lang", "fa"),
                accent=(config.SETTINGS["lang"] == "fa"), width=u(100)).pack(side="left", padx=(0, 10))
        FButton(lf, "English", lambda: self._change("lang", "en"),
                accent=(config.SETTINGS["lang"] == "en"), width=u(100)).pack(side="left")

        tk.Label(frm, text=tr("theme"), font=get_font(bold=True), bg=BG, fg=SUBTLE).pack(anchor="w")
        tf = tk.Frame(frm, bg=BG)
        tf.pack(fill="x", pady=(5, 15))
        for key, name in [("light", "Light"), ("purple", "Purple"), ("ocean", "Ocean"),
                          ("forest", "Forest"), ("sunset", "Sunset")]:
            FButton(tf, name, lambda k=key: self._change("theme", k),
                    accent=(config.SETTINGS["theme"] == key), width=u(80)).pack(side="left", padx=(0, 5))

        tk.Label(frm, text=tr("font_fa"), font=get_font(bold=True), bg=BG, fg=SUBTLE).pack(anchor="w")
        self.fa_var = tk.StringVar(value=config.pick_fa())
        fa_cb = ttk.Combobox(frm, textvariable=self.fa_var, values=config.get_available_fa(),
                             state="readonly", font=get_font())
        fa_cb.pack(fill="x", pady=(5, 10))
        fa_cb.bind("<<ComboboxSelected>>", lambda e: self._change("family", self.fa_var.get()))

        tk.Label(frm, text=tr("font_en"), font=get_font(bold=True), bg=BG, fg=SUBTLE).pack(anchor="w")
        self.en_var = tk.StringVar(value=config.pick_en())
        en_cb = ttk.Combobox(frm, textvariable=self.en_var, values=config.get_available_en(),
                             state="readonly", font=get_font())
        en_cb.pack(fill="x", pady=(5, 10))
        en_cb.bind("<<ComboboxSelected>>", lambda e: self._change("en_family", self.en_var.get()))

        FButton(frm, tr("reset"), self._reset, accent=True, width=u(200)).pack(pady=20)

    def _change(self, key, value):
        config.SETTINGS[key] = value
        config.save_settings()
        self.destroy()
        self.app.restart_ui()

    def _reset(self):
        config.SETTINGS.update({"theme": "light", "scale": 1.0, "family": None,
                                "en_family": None, "lang": "fa"})
        config.save_settings()
        self.destroy()
        self.app.restart_ui()


class AccountWindow(tk.Toplevel):
    def __init__(self, app):
        super().__init__(app.root, bg=BG)
        self.app = app
        self.title(tr("account"))
        self.transient(app.root)
        self.resizable(False, False)
        self.geometry(f"+{app.root.winfo_rootx() + 200}+{app.root.winfo_rooty() + 150}")

        frm = tk.Frame(self, bg=BG)
        frm.pack(padx=u(24), pady=u(24))

        if SESSION["user"]:
            tk.Label(frm, text=f"Welcome, {SESSION['user']}!", font=get_font(bold=True, size=14),
                     bg=BG, fg=ACCENT).pack(pady=(0, 10))
            role = tr("admin") if SESSION["is_admin"] else tr("normaluser")
            tk.Label(frm, text=f"{tr('role')}: {role}", font=get_font(), bg=BG,
                     fg=SUBTLE).pack(pady=(0, 20))

            def do_logout():
                SESSION["user"] = None
                SESSION["token"] = None
                SESSION["is_admin"] = False
                save_session()
                self.app.update_account_btn()
                self.destroy()

            FButton(frm, tr("logout"), do_logout, width=u(200), accent=True).pack()
            return

        tk.Label(frm, text=tr("login") + " / " + tr("register"),
                 font=get_font(bold=True, size=14), bg=BG, fg=ACCENT).pack(pady=(0, 15))
        tk.Label(frm, text=tr("user"), font=get_font(size=9), bg=BG, fg=SUBTLE).pack(anchor="w")
        self.user_var = tk.StringVar()
        make_entry(frm, self.user_var).pack(fill="x", ipady=u(5), pady=(0, 10))
        tk.Label(frm, text=tr("pass"), font=get_font(size=9), bg=BG, fg=SUBTLE).pack(anchor="w")
        self.pass_var = tk.StringVar()
        pass_entry = tk.Entry(frm, textvariable=self.pass_var, show="●", font=get_font(),
                              bg=BG, fg=TEXT, highlightthickness=1, highlightbackground=BTN_BORDER)
        pass_entry.pack(fill="x", ipady=u(5), pady=(0, 10))

        self.msg = tk.Label(frm, text="", font=get_font(size=9), bg=BG, fg="#dc2626")
        self.msg.pack()

        def do_login():
            u_name = self.user_var.get().strip()
            p = self.pass_var.get()
            if not u_name or not p:
                self.msg.config(text="Fill both fields", fg="#dc2626")
                return
            ok, data, err = login(u_name, p)
            if ok:
                audio.play("success")
                self.app.update_account_btn()
                self.after(500, self.destroy)
            else:
                audio.play("error")
                self.msg.config(text=str(err), fg="#dc2626")

        def do_register():
            u_name = self.user_var.get().strip()
            p = self.pass_var.get()
            if not u_name or not p:
                self.msg.config(text="Fill both fields", fg="#dc2626")
                return
            ok, data, err = signup(u_name, p)
            if ok:
                self.msg.config(text="Registered!", fg=ACCENT)
            else:
                self.msg.config(text=str(err), fg="#dc2626")

        btns = tk.Frame(frm, bg=BG)
        btns.pack(fill="x", pady=(10, 0))
        FButton(btns, tr("login"), do_login, accent=True, width=u(95)).pack(side="left", padx=(0, 10))
        FButton(btns, tr("register"), do_register, width=u(95)).pack(side="left")


class ReviewsWindow(tk.Toplevel):
    def __init__(self, app):
        super().__init__(app.root, bg=BG)
        self.app = app
        self.title(tr("reviews"))
        self.transient(app.root)
        self.geometry(f"500x600+{app.root.winfo_rootx() + 200}+{app.root.winfo_rooty() + 100}")

        frm = tk.Frame(self, bg=BG)
        frm.pack(padx=u(20), pady=u(20), fill="both", expand=True)
        tk.Label(frm, text=tr("reviews"), font=get_font(bold=True, size=14),
                 bg=BG, fg=ACCENT).pack(anchor="w")

        if not SESSION["user"]:
            tk.Label(frm, text="Please log in first.", font=get_font(), bg=BG,
                     fg=SUBTLE).pack(pady=20)
        else:
            r1 = tk.Frame(frm, bg=BG)
            r1.pack(fill="x", pady=(10, 5))
            tk.Label(r1, text=tr("page_num"), font=get_font(size=9), bg=BG,
                     fg=SUBTLE).pack(side="left")
            self.page_var = tk.StringVar(value="1")
            ttk.Combobox(r1, textvariable=self.page_var,
                         values=[str(i + 1) for i in range(30)],
                         width=5, state="readonly").pack(side="left", padx=10)
            self.review_text = make_textbox(frm, width=50, height=4)
            self.review_text.pack(fill="x", pady=(5, 10))

            def submit():
                text = self.review_text.get("1.0", "end").strip()
                if not text:
                    return
                ok, err = submit_review(SESSION["user"], self.page_var.get(), text, SESSION["token"])
                if ok:
                    messagebox.showinfo("OK", tr("rev_success"))
                    self.review_text.delete("1.0", "end")
                    self.load_reviews()
                else:
                    messagebox.showerror(tr("err"), err)

            FButton(frm, tr("submit_rev"), submit, accent=True, width=u(150)).pack(anchor="w")

        tk.Frame(frm, bg=BORDER, height=2).pack(fill="x", pady=20)
        self.scroll = tk.Frame(frm, bg=BG)
        self.scroll.pack(fill="both", expand=True, pady=10)
        self.load_reviews()

    def load_reviews(self):
        for w in self.scroll.winfo_children():
            w.destroy()
        tk.Label(self.scroll, text="Loading...", font=get_font(), bg=BG,
                 fg=SUBTLE).pack(pady=20)

        def fetch():
            rv = get_reviews()
            self.after(0, lambda: self.render_reviews(rv))

        threading.Thread(target=fetch, daemon=True).start()

    def render_reviews(self, reviews):
        if not self.scroll.winfo_exists():
            return
        for w in self.scroll.winfo_children():
            w.destroy()
        if not reviews:
            tk.Label(self.scroll, text=tr("no_rev"), font=get_font(), bg=BG,
                     fg=SUBTLE).pack(pady=20)
            return
        for rev in reviews[:30]:
            card = tk.Frame(self.scroll, bg=CARD, highlightthickness=1, highlightbackground=BORDER)
            card.pack(fill="x", pady=4, padx=2)
            tk.Label(card, text=f"{rev.get('username','?')} | Lesson {rev.get('ssadda','?')}",
                     font=get_font(bold=True, size=9), bg=CARD,
                     fg=ACCENT).pack(anchor="w", padx=10, pady=(5, 0))
            tk.Label(card, text=rev.get("review_text", ""), font=get_font(), bg=CARD,
                     fg=TEXT, wraplength=380, justify="left").pack(anchor="w", padx=10, pady=(0, 5))
'''

FILES["editor.py"] = '''"""Main editor: pages, drag & drop, toolbar."""
import copy
import json
import math
import re
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog

import config
from config import (tr, get_font, sz, u, FButton, button_grid, make_entry,
                    BG, WORKSPACE, CARD, BORDER, TEXT, SUBTLE, ACCENT,
                    BTN_BORDER, ACCENT_HOVER, ACCENT_PRESS)
from shapes import (SHAPES, BASE_NAME, QUICK_WIDGETS, widget_kind, is_button,
                    new_item, z_order, draw_item, CATEGORIES)
import audio
import fikaro_api

DEFAULT_PAGE = (780, 480)
PANEL_W = 264
MIN_SIZE = 20


class App:
    def __init__(self, root):
        self.root = root
        self.page_w, self.page_h = DEFAULT_PAGE
        self.k = config.S
        self.pages = [{"id": "p1", "name": "Home", "items": []}]
        self.next_page = 2
        self.cur = 0
        self.edit_cur = 0
        self.history = []
        self.selected = None
        self.tool = None
        self.mode = None
        self.preview = False
        self.press = (0, 0)
        self.orig = None
        self.gallery = None
        self._updating = False
        self.text_var = tk.StringVar()
        self.build_ui()
        self.rebuild_tabs()
        self.refresh()

    def restart_ui(self):
        config.load_theme()
        for w in self.root.winfo_children():
            w.destroy()
        self.build_ui()
        self.update_account_btn()
        self.rebuild_tabs()
        self.refresh()

    def build_ui(self):
        root = self.root
        root.title(tr("title"))
        root.configure(bg=config.BG)
        pad = u(16)

        header = tk.Frame(root, bg=config.BG)
        header.pack(side="top", fill="x", padx=pad, pady=(u(12), u(6)))

        size = u(30)
        c = tk.Canvas(header, width=size, height=size, bg=config.BG, highlightthickness=0)
        config.round_rect(c, 0, 0, size - 1, size - 1, u(8),
                          fill=config.ACCENT, outline=config.ACCENT)
        c.create_polygon([15, 3, 27, 12, 27, 24, 15, 27, 3, 24, 3, 12], fill="#ffffff")
        c.pack(side="left")

        tk.Label(header, text=tr("title"), font=get_font(bold=True, size=13),
                 bg=config.BG, fg=config.TEXT).pack(side="left", padx=(u(10), u(20)))

        self.shapes_btn = FButton(header, tr("insert"), self.open_gallery, width=u(100))
        self.shapes_btn.pack(side="left", padx=(0, u(6)))
        self.select_btn = FButton(header, tr("select"), self.select_mode, width=u(116))
        self.select_btn.pack(side="left", padx=(0, u(14)))
        FButton(header, tr("open"), self.open_project, width=u(70)).pack(side="left", padx=(0, u(6)))
        FButton(header, tr("save"), self.save_project, width=u(70)).pack(side="left")

        FButton(header, tr("settings"), self.open_settings, width=u(80)).pack(side="right", padx=(0, u(6)))
        FButton(header, tr("reviews"), self.open_reviews, width=u(80)).pack(side="right", padx=(0, u(6)))
        self.account_btn = FButton(header, tr("account"), self.open_account, width=u(100))
        self.account_btn.pack(side="right", padx=(0, u(6)))

        FButton(header, tr("export"), self.export_code, accent=True, width=u(110)).pack(side="right", padx=(0, u(10)))
        self.run_btn = FButton(header, tr("run"), self.toggle_preview, width=u(90))
        self.run_btn.pack(side="right", padx=(0, u(6)))

        self.tab_strip = tk.Frame(root, bg=config.BG)
        self.tab_strip.pack(side="top", fill="x", padx=pad)

        self.status = tk.StringVar(value=tr("status"))
        tk.Label(root, textvariable=self.status, anchor="w", font=get_font(size=9),
                 fg=config.SUBTLE, bg=config.BG).pack(side="bottom", fill="x", padx=pad, pady=(0, u(8)))

        body = tk.Frame(root, bg=config.BG)
        body.pack(side="top", fill="both", expand=True, padx=pad, pady=(u(6), u(8)))

        self.workspace = tk.Frame(body, bg=config.WORKSPACE, highlightthickness=1,
                                  highlightbackground=config.BORDER, width=u(860), height=u(540))
        self.workspace.pack(side="left", fill="both", expand=True)
        self.workspace.pack_propagate(False)

        shadow = tk.Frame(self.workspace, bg="#c9c9c9", padx=1, pady=1)
        shadow.place(relx=0.5, rely=0.5, anchor="center")
        self.canvas = tk.Canvas(shadow, bg="white", width=u(self.page_w),
                                height=u(self.page_h), highlightthickness=0)
        self.canvas.pack()

        panel = tk.Frame(body, bg=config.CARD, highlightthickness=1,
                         highlightbackground=config.BORDER, width=u(PANEL_W))
        panel.pack(side="right", fill="y", padx=(u(12), 0))
        panel.pack_propagate(False)
        inner = tk.Frame(panel, bg=config.CARD)
        inner.pack(fill="both", expand=True, padx=u(16), pady=u(14))
        bw = u(PANEL_W - 36)

        tk.Label(inner, text=tr("props"), font=get_font(bold=True, size=13),
                 bg=config.CARD, fg=config.TEXT).pack(anchor="w")
        self.info = tk.Label(inner, text="", justify="left", anchor="w",
                             fg=config.SUBTLE, bg=config.CARD,
                             wraplength=u(PANEL_W - 40), font=get_font(size=9))
        self.info.pack(anchor="w", fill="x", pady=(u(6), u(10)))

        tk.Label(inner, text=tr("text"), font=get_font(size=9),
                 fg=config.SUBTLE, bg=config.CARD).pack(anchor="w")
        self.text_entry = make_entry(inner, self.text_var)
        self.text_entry.pack(fill="x", ipady=u(5), pady=(u(2), u(4)))
        self.text_var.trace_add("write", self.on_text_change)

        button_grid(inner, [
            (tr("settings"), self.edit_selected),
            (tr("fill"), lambda: self.pick_color("fill")),
            (tr("fg"), lambda: self.pick_color("fg")),
            (tr("nofill"), self.no_fill),
            (tr("dup"), self.duplicate),
            (tr("del"), self.delete_selected),
        ], bw)

        tk.Frame(inner, bg=config.BORDER, height=1).pack(fill="x", pady=(u(16), u(10)))
        tk.Label(inner, text=tr("page"), font=get_font(bold=True, size=13),
                 bg=config.CARD, fg=config.TEXT).pack(anchor="w")
        button_grid(inner, [
            (tr("rename"), self.rename_current),
            (tr("delpage"), self.delete_page),
            (tr("pagesize"), self.set_page_size),
        ], bw)

        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        self.canvas.bind("<Double-Button-1>", self.on_double)
        self.canvas.bind("<Motion>", self.on_motion)
        root.bind("<Delete>", self.on_delete_key)
        root.bind("<Control-s>", lambda e: self.save_project())
        self.workspace.bind("<Configure>", lambda e: self.fit_view())

    @property
    def items(self):
        return self.pages[self.cur]["items"]

    def open_account(self):
        from dialogs import AccountWindow
        AccountWindow(self)

    def open_reviews(self):
        from dialogs import ReviewsWindow
        ReviewsWindow(self)

    def open_settings(self):
        from dialogs import SettingsWindow
        SettingsWindow(self)

    def update_account_btn(self):
        if fikaro_api.SESSION["user"]:
            self.account_btn.set_label("👤 " + fikaro_api.SESSION["user"])
        else:
            self.account_btn.set_label(tr("account"))

    def fit_view(self):
        aw = self.workspace.winfo_width() - u(48)
        ah = self.workspace.winfo_height() - u(48)
        if aw < 50 or ah < 50:
            return
        view = min(1.0, aw / (self.page_w * config.S), ah / (self.page_h * config.S))
        self.k = config.S * view
        self.canvas.config(width=max(1, int(self.page_w * self.k)),
                           height=max(1, int(self.page_h * self.k)))
        self.redraw()

    def rebuild_tabs(self):
        for w in self.tab_strip.winfo_children():
            w.destroy()
        for i, p in enumerate(self.pages):
            active = i == self.cur
            tab = tk.Frame(self.tab_strip, bg=config.CARD if active else config.BG)
            lbl = tk.Label(tab, text=p["name"], bg=config.CARD if active else config.BG,
                           fg=config.TEXT if active else config.SUBTLE, cursor="hand2",
                           font=get_font(bold=active), padx=u(16), pady=u(6))
            lbl.pack()
            bar = tk.Frame(tab, height=u(3), bg=config.ACCENT if active else config.BG)
            bar.pack(fill="x")
            for w in (tab, lbl, bar):
                w.bind("<Button-1>", lambda e, i=i: self.switch_page(i))
                w.bind("<Double-Button-1>", lambda e, i=i: self.rename_page(i))
            tab.pack(side="left", padx=(0, u(2)))
        FButton(self.tab_strip, tr("new_page"), self.add_page,
                width=u(110), height=30).pack(side="left", padx=u(8), pady=(u(2), 0))

    def all_names(self, exclude=None):
        return {x["name"] for p in self.pages for x in p["items"]
                if x is not exclude and "name" in x}

    def auto_name(self, shape):
        base, taken, n = BASE_NAME.get(shape, shape), self.all_names(), 1
        while f"{base}_{n}" in taken:
            n += 1
        return f"{base}_{n}"

    def unique_name(self, name, skip=None):
        taken = {p["name"] for i, p in enumerate(self.pages) if i != skip}
        base, n = name, 2
        while name in taken:
            name = f"{base} ({n})"
            n += 1
        return name

    def page_list(self):
        return [(p["id"], p["name"]) for p in self.pages]

    def page_name(self, pid):
        return next((p["name"] for p in self.pages if p["id"] == pid), "(missing)")

    def add_page(self):
        if self.preview:
            return
        pid = f"p{self.next_page}"
        self.next_page += 1
        name = self.unique_name(f"Page {len(self.pages) + 1}")
        self.pages.append({"id": pid, "name": name, "items": []})
        self.switch_page(len(self.pages) - 1)

    def switch_page(self, i):
        if self.preview:
            self.goto_page(self.pages[i]["id"])
            return
        self.cur = i
        self.selected = None
        self.mode = None
        self.rebuild_tabs()
        self.refresh()

    def rename_page(self, i):
        if self.preview:
            return
        name = simpledialog.askstring(tr("rename"), "Name:",
                                      initialvalue=self.pages[i]["name"], parent=self.root)
        if name and name.strip():
            self.pages[i]["name"] = self.unique_name(name.strip(), skip=i)
            self.rebuild_tabs()
            self.refresh()

    def rename_current(self):
        self.rename_page(self.cur)

    def delete_page(self):
        if self.preview:
            return
        if len(self.pages) == 1:
            messagebox.showinfo("Delete", "At least 1 page.")
            return
        p = self.pages[self.cur]
        if not messagebox.askyesno(tr("delpage"), f"Delete {p['name']}?"):
            return
        del self.pages[self.cur]
        for page in self.pages:
            for it in page["items"]:
                if it.get("action") == "page" and it.get("arg") == p["id"]:
                    it["action"], it["arg"] = "", ""
        self.cur = max(0, self.cur - 1)
        self.selected = None
        self.rebuild_tabs()
        self.refresh()

    def set_page_size(self):
        if self.preview:
            return
        val = simpledialog.askstring(tr("pagesize"), "Width x Height:",
                                     initialvalue=f"{self.page_w}x{self.page_h}",
                                     parent=self.root)
        m = re.match(r"^\\s*(\\d{3,4})\\s*[xX\u00d7*,]\\s*(\\d{3,4})\\s*$", val or "")
        if not m:
            return
        self.page_w = min(3000, max(300, int(m.group(1))))
        self.page_h = min(3000, max(300, int(m.group(2))))
        self.fit_view()
        self.status.set(f"Size: {self.page_w}x{self.page_h}")

    def goto_page(self, pid, remember=True):
        idx = next((i for i, p in enumerate(self.pages) if p["id"] == pid), None)
        if idx is None:
            messagebox.showerror("Error", f"Page '{pid}' not found.")
            return
        if remember:
            self.history.append(self.cur)
        self.cur = idx
        self.selected = None
        self.rebuild_tabs()
        self.refresh()
        self.status.set(f"Navigated to {self.page_name(pid)}")

    def go_back(self):
        if self.history:
            self.cur = self.history.pop()
            self.rebuild_tabs()
            self.refresh()

    def open_gallery(self):
        from dialogs import ShapeGallery
        if self.gallery is not None and self.gallery.winfo_exists():
            self.gallery.lift()
            return
        self.gallery = ShapeGallery(self)
        self.gallery.geometry(f"+{self.shapes_btn.winfo_rootx()}+{self.shapes_btn.winfo_rooty() + self.shapes_btn.winfo_height() + u(4)}")

    def choose_shape(self, name):
        if self.preview:
            self.toggle_preview()
        self.tool = name
        self.selected = None
        self.status.set(f"{SHAPES[name]['label']} - Drag.")
        self.refresh()

    def select_mode(self):
        if self.preview:
            self.toggle_preview()
        self.tool = None
        self.status.set(tr("status"))
        self.refresh()

    def toggle_preview(self):
        self.preview = not self.preview
        if self.preview:
            self.edit_cur = self.cur
            self.cur = 0
            self.history = []
            self.status.set("Run mode")
        else:
            self.cur = min(self.edit_cur, len(self.pages) - 1)
            self.status.set(tr("status"))
        self.selected = None
        self.tool = None
        self.rebuild_tabs()
        self.refresh()

    def pos(self, e):
        return e.x / self.k, e.y / self.k

    def hit(self, it, x, y):
        pad = 6 if SHAPES[it["shape"]]["kind"] == "line" else 0
        l, r = sorted((it["x1"], it["x2"]))
        t, b = sorted((it["y1"], it["y2"]))
        return l - pad <= x <= r + pad and t - pad <= y <= b + pad

    def fix_size(self, it):
        if SHAPES[it["shape"]]["kind"] == "line":
            if math.hypot(it["x2"] - it["x1"], it["y2"] - it["y1"]) < MIN_SIZE:
                it["x2"], it["y2"] = it["x1"] + 100, it["y1"]
            return
        l, r = sorted((it["x1"], it["x2"]))
        t, b = sorted((it["y1"], it["y2"]))
        if r - l < MIN_SIZE or b - t < MIN_SIZE:
            dw, dh = SHAPES[it["shape"]].get("size", (120, 60))
            r, b = l + dw, t + dh
        it.update(x1=l, y1=t, x2=r, y2=b)

    def edit_role(self, it):
        from dialogs import RoleDialog
        dlg = RoleDialog(self.root, it, self.page_list(), self.pages[self.cur]["id"])
        self.root.wait_window(dlg)
        if dlg.result is None:
            return False
        it.update(dlg.result)
        return True

    def edit_widget(self, it):
        from dialogs import WidgetDialog
        dlg = WidgetDialog(self.root, it, self.page_list(), self.pages[self.cur]["id"],
                           self.all_names(exclude=it))
        self.root.wait_window(dlg)
        if dlg.result is None:
            return False
        it.update(dlg.result)
        return True

    def press_button(self, it):
        from editor_actions import run_action
        if it.get("action") == "handler":
            messagebox.showinfo("Handler", f"on_{it['name']}_click()")
        else:
            run_action(it, self.root, self.goto_page, self.go_back)

    def on_press(self, e):
        x, y = self.pos(e)
        if self.preview:
            for it in reversed(z_order(self.items)):
                if is_button(it) and self.hit(it, x, y):
                    self.press_button(it)
                    break
            return
        if self.tool:
            it = new_item(self.tool, x, y, self.auto_name(self.tool))
            self.items.append(it)
            self.selected = it
            self.mode = "draw"
        else:
            sel = self.selected
            tol = u(10) / self.k
            if sel and abs(x - sel["x2"]) <= tol and abs(y - sel["y2"]) <= tol:
                self.mode = "resize"
            else:
                hit = next((i for i in reversed(z_order(self.items)) if self.hit(i, x, y)), None)
                self.selected = hit
                if hit:
                    self.mode = "move"
                    self.press = (x, y)
                    self.orig = (hit["x1"], hit["y1"], hit["x2"], hit["y2"])
                else:
                    self.mode = None
        self.refresh()

    def on_drag(self, e):
        it = self.selected
        if self.preview or not it or not self.mode:
            return
        x, y = self.pos(e)
        if self.mode in ("draw", "resize"):
            it["x2"], it["y2"] = x, y
        elif self.mode == "move":
            dx, dy = x - self.press[0], y - self.press[1]
            ox1, oy1, ox2, oy2 = self.orig
            it.update(x1=ox1 + dx, y1=oy1 + dy, x2=ox2 + dx, y2=oy2 + dy)
        self.redraw()

    def on_release(self, e):
        it = self.selected
        mode, self.mode = self.mode, None
        if it and mode in ("draw", "resize"):
            self.fix_size(it)
            if mode == "draw":
                self.tool = None
                self.status.set(tr("status"))
                kind = SHAPES[it["shape"]]["kind"]
                keep = True
                if kind == "widget":
                    if it["shape"] not in QUICK_WIDGETS:
                        self.refresh()
                        keep = self.edit_widget(it)
                elif kind != "line":
                    self.refresh()
                    keep = self.edit_role(it)
                if not keep:
                    self.items.remove(it)
                    self.selected = None
        self.refresh()

    def on_double(self, e):
        if not self.preview and self.selected and not self.tool:
            self.edit_selected()

    def on_motion(self, e):
        if self.preview:
            x, y = self.pos(e)
            over = any(is_button(i) and self.hit(i, x, y) for i in self.items)
            self.canvas.config(cursor="hand2" if over else "")
        else:
            self.canvas.config(cursor="crosshair" if self.tool else "")

    def on_delete_key(self, e):
        if isinstance(self.root.focus_get(), (tk.Entry, tk.Text)):
            return
        self.delete_selected()

    def redraw(self):
        c = self.canvas
        c.delete("all")
        for it in z_order(self.items):
            draw_item(c, it, self.k, get_font)
        s = self.selected
        if s and not self.preview:
            l, r = sorted((s["x1"] * self.k, s["x2"] * self.k))
            t, b = sorted((s["y1"] * self.k, s["y2"] * self.k))
            c.create_rectangle(l, t, r, b, outline=config.ACCENT, dash=(4, 3))
            h = u(8) / 2
            c.create_rectangle(s["x2"] * self.k - h, s["y2"] * self.k - h,
                               s["x2"] * self.k + h, s["y2"] * self.k + h,
                               fill=config.ACCENT, outline="#ffffff")

    def update_toolbar(self):
        self.shapes_btn.set_accent(self.tool is not None)
        self.select_btn.set_accent(self.tool is None and not self.preview)
        self.run_btn.set_accent(self.preview)
        self.run_btn.set_label(tr("stop") if self.preview else tr("run"))

    def refresh(self):
        self.redraw()
        self.update_toolbar()
        s = self.selected
        self._updating = True
        self.text_var.set(s.get("text", "") if s else "")
        self._updating = False
        if s:
            kind = SHAPES[s["shape"]]
            lines = [f"{kind['label']} · {s['name']}"]
            lines.append(f"X {int(min(s['x1'], s['x2']))}  Y {int(min(s['y1'], s['y2']))}  "
                         f"W {int(abs(s['x2'] - s['x1']))}  H {int(abs(s['y2'] - s['y1']))}")
            self.info.config(text="\\n".join(lines))
        else:
            self.info.config(text=tr("nothing"))

    def on_text_change(self, *_):
        s = self.selected
        if self._updating or not s:
            return
        kind = SHAPES[s["shape"]]["kind"]
        if kind == "line" or (kind == "widget" and "text" not in s):
            return
        s["text"] = self.text_var.get()
        if kind != "widget" and s["role"] == "none" and s["text"]:
            s["role"] = "text"
        self.redraw()

    def edit_selected(self):
        s = self.selected
        if not s or self.preview:
            return
        kind = SHAPES[s["shape"]]["kind"]
        if kind == "line":
            return
        if kind == "widget":
            self.edit_widget(s)
        else:
            self.edit_role(s)
        self.refresh()

    def pick_color(self, key="fill"):
        from tkinter import colorchooser
        s = self.selected
        if not s or self.preview:
            return
        color = colorchooser.askcolor(color=s.get(key) or "#ffffff")[1]
        if color:
            s[key] = color
            self.redraw()

    def no_fill(self):
        s = self.selected
        if s and SHAPES[s["shape"]]["kind"] != "line":
            s["fill"] = ""
            self.redraw()

    def duplicate(self):
        s = self.selected
        if not s or self.preview:
            return
        d = copy.deepcopy(s)
        d["x1"] += 20; d["x2"] += 20; d["y1"] += 20; d["y2"] += 20
        d["name"] = self.auto_name(s["shape"])
        self.items.append(d)
        self.selected = d
        self.refresh()

    def delete_selected(self):
        if self.preview:
            return
        if self.selected in self.items:
            self.items.remove(self.selected)
        self.selected = None
        self.refresh()

    def save_project(self):
        path = filedialog.asksaveasfilename(defaultextension=".json",
                                            initialfile="my_project.json",
                                            filetypes=[("Studio", "*.json")])
        if not path:
            return
        data = {"version": 4, "page_w": self.page_w, "page_h": self.page_h,
                "next_page": self.next_page, "pages": self.pages}
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=1)
            self.status.set(tr("save_success") + f": {path}")
        except OSError as exc:
            messagebox.showerror(tr("err"), str(exc))

    def open_project(self):
        path = filedialog.askopenfilename(filetypes=[("Studio", "*.json")])
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            pages = []
            for p in data["pages"]:
                items = []
                for it in p["items"]:
                    if it.get("shape") in SHAPES:
                        base = new_item(it["shape"], 0, 0, "")
                        base.update(it)
                        items.append(base)
                pages.append({"id": str(p["id"]), "name": str(p["name"]), "items": items})
            if not pages:
                raise ValueError("Empty")
        except Exception:
            messagebox.showerror(tr("err"), tr("open_fail"))
            return
        if self.preview:
            self.toggle_preview()
        self.pages = pages
        self.page_w = min(3000, max(300, int(data.get("page_w", 780))))
        self.page_h = min(3000, max(300, int(data.get("page_h", 480))))
        self.cur = 0
        self.selected = None
        self.rebuild_tabs()
        self.fit_view()
        self.refresh()

    def export_code(self):
        from exporter import build_export_ctk
        if not any(p["items"] for p in self.pages):
            messagebox.showinfo("Export", "Draw something first.")
            return
        try:
            code = build_export_ctk(self.pages, self.page_w, self.page_h)
        except Exception as exc:
            messagebox.showerror("Export", str(exc))
            return
        path = filedialog.asksaveasfilename(defaultextension=".py",
                                            initialfile="my_app.py",
                                            filetypes=[("Python", "*.py")])
        if path:
            with open(path, "w", encoding="utf-8") as f:
                f.write(code)
            messagebox.showinfo("Export", f"Saved:\\n{path}\\n\\nRun with:\\npython my_app.py")
'''

FILES["main.py"] = '''"""Shape Studio entry point."""
import sys
import tkinter as tk
import tkinter.font as tkfont

import config


def enable_sharp_text():
    if sys.platform == "win32":
        try:
            import ctypes
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            pass


def style_titlebar(win):
    if sys.platform != "win32":
        return
    try:
        import ctypes
        win.update_idletasks()
        hwnd = ctypes.windll.user32.GetParent(win.winfo_id())
        def set_attr(attr, value):
            v = ctypes.c_int(value)
            ctypes.windll.dwmapi.DwmSetWindowAttribute(hwnd, attr, ctypes.byref(v), ctypes.sizeof(v))
        set_attr(35, 0x00F3F3F3)
        set_attr(36, 0x001B1B1B)
        set_attr(33, 2)
    except Exception:
        pass


def main():
    enable_sharp_text()

    # Load settings before anything else
    config.load_settings()
    config.load_theme()

    # Create root window FIRST
    root = tk.Tk()

    # Now compute scale + fonts using this root
    try:
        config.S = max(1.0, root.winfo_fpixels("1i") / 96.0) if sys.platform == "win32" else 1.0
    except Exception:
        config.S = 1.0

    config.init_fonts(root)

    families = set(config._FONTS_INSTALLED)
    for name in ("Segoe UI Variable Text", "Segoe UI", "Helvetica Neue", "Helvetica", "Arial"):
        if name in families:
            config.FONT_FAMILY = name
            break
    root.option_add("*Font", "{%s} 10" % config.FONT_FAMILY)
    root.configure(bg=config.BG)

    # Load session
    from fikaro_api import load_session
    load_session()

    # Import App AFTER config is fully ready
    from editor import App

    app = App(root)
    app.update_account_btn()
    style_titlebar(root)
    root.update_idletasks()
    root.minsize(root.winfo_reqwidth(), root.winfo_reqheight())
    root.mainloop()


if __name__ == "__main__":
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        try:
            input("\\nPress Enter to close...")
        except Exception:
            pass
'''


def create_project():
    root_dir = os.path.dirname(os.path.abspath(__file__))
    project_path = os.path.join(root_dir, PROJECT)

    print("=" * 60)
    print("  Shape Studio Installer v2")
    print("=" * 60)

    if os.path.exists(project_path):
        print(f"[!] Removing old folder: {PROJECT}/")
        shutil.rmtree(project_path)

    os.makedirs(project_path)
    print(f"[+] Created: {PROJECT}/")

    for filename, content in FILES.items():
        path = os.path.join(project_path, filename)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"  [+] {filename}")

    print("\n" + "=" * 60)
    print("  Installing dependencies...")
    print("=" * 60)
    req = os.path.join(project_path, "requirements.txt")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", req], check=False)
    except Exception as e:
        print(f"[!] Auto install failed: {e}")
        print(f"    Manual: pip install -r {req}")

    print("\n" + "=" * 60)
    print("  DONE!")
    print("=" * 60)
    print(f"\n  Run with:\n    cd {PROJECT}\n    python main.py\n")


if __name__ == "__main__":
    create_project()