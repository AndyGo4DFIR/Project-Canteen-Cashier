# ERIC
import tkinter as tk
from tkinter import ttk

from ..models import Cart
from ..services import (
    OrderService,
    PricingService,
    ReceiptService,
    ReportService,
    StorageService,
)
from ..utils.constants import (
    ACCENT_COLOR,
    ACCENT_HOVER,
    ACCENT_SOFT,
    APP_NAME,
    BORDER_COLOR,
    CARD_BACKGROUND,
    DANGER_COLOR,
    FONT_FAMILY,
    MUTED_COLOR,
    SIDEBAR_BACKGROUND,
    SUCCESS_COLOR,
    SUCCESS_SOFT,
    TEXT_COLOR,
    WINDOW_BACKGROUND,
)
from .icons import make_cart_icon
from .screens.cart_screen import CartScreen
from .screens.dashboard_screen import DashboardScreen
from .screens.menu_screen import MenuScreen
from .screens.payment_screen import PaymentScreen
from .screens.receipt_screen import ReceiptScreen
from .screens.summary_screen import SummaryScreen

NAV_ICONS = {
    "Dashboard": "\U0001F3E0",  # 🏠
    "Menu": "\U0001F374",  # 🍴
    "Daily Summary": "\U0001F4CA",  # 📊
}


class CashierApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title(f"{APP_NAME} | Syntech Cafe")
        self.geometry("1060x700")
        self.minsize(900, 600)
        self.configure(background=WINDOW_BACKGROUND)

        self.storage = StorageService()
        self.menu = self.storage.load_menu()
        self.cart = Cart()
        self.pricing = PricingService()
        self.orders = OrderService(self.storage, self.pricing)
        self.reports = ReportService(self.orders.orders)
        self.receipts = ReceiptService()
        self.store_name = APP_NAME
        self.current_screen = None
        self.current_screen_name = "Dashboard"
        self.navigation: dict[str, ttk.Button] = {}

        self._configure_styles()
        self._build_layout()
        self.show_screen("Dashboard")

    def _configure_styles(self) -> None:
        style = ttk.Style(self)
        style.theme_use("clam")
        font = FONT_FAMILY

        style.configure(
            ".",
            font=(font, 10),
            foreground=TEXT_COLOR,
            background=WINDOW_BACKGROUND,
        )
        style.configure("TFrame", background=WINDOW_BACKGROUND)
        style.configure("TLabel", background=WINDOW_BACKGROUND)
        style.configure("PageTitle.TLabel", font=(font, 22, "bold"))
        style.configure("Section.TLabel", font=(font, 14, "bold"))
        style.configure(
            "Metric.TLabel",
            font=(font, 18, "bold"),
            foreground=ACCENT_COLOR,
        )
        style.configure("Muted.TLabel", foreground=MUTED_COLOR)

        style.configure(
            "Card.TFrame",
            background=CARD_BACKGROUND,
            relief="solid",
            borderwidth=1,
            bordercolor=BORDER_COLOR,
            lightcolor=BORDER_COLOR,
            darkcolor=BORDER_COLOR,
        )
        style.configure("CardInner.TFrame", background=CARD_BACKGROUND)
        style.configure("Card.TLabel", background=CARD_BACKGROUND)
        style.configure(
            "CardMuted.TLabel",
            background=CARD_BACKGROUND,
            foreground=MUTED_COLOR,
        )
        style.configure(
            "CardTitle.TLabel",
            background=CARD_BACKGROUND,
            font=(font, 11, "bold"),
        )
        style.configure(
            "CardSection.TLabel",
            background=CARD_BACKGROUND,
            font=(font, 13, "bold"),
        )
        style.configure(
            "CardMetric.TLabel",
            background=CARD_BACKGROUND,
            foreground=ACCENT_COLOR,
            font=(font, 22, "bold"),
        )
        style.configure(
            "CardPrice.TLabel",
            background=CARD_BACKGROUND,
            foreground=ACCENT_COLOR,
            font=(font, 12, "bold"),
        )
        style.configure(
            "CardTotal.TLabel",
            background=CARD_BACKGROUND,
            foreground=ACCENT_COLOR,
            font=(font, 15, "bold"),
        )
        style.configure(
            "CardDiscount.TLabel",
            background=CARD_BACKGROUND,
            foreground=SUCCESS_COLOR,
        )
        style.configure(
            "Badge.TLabel",
            background=ACCENT_SOFT,
            foreground=ACCENT_COLOR,
            font=(font, 8, "bold"),
            padding=(8, 2),
        )

        style.configure(
            "Promo.TFrame",
            background=ACCENT_SOFT,
            relief="solid",
            borderwidth=1,
            bordercolor=ACCENT_SOFT,
            lightcolor=ACCENT_SOFT,
            darkcolor=ACCENT_SOFT,
        )
        style.configure(
            "PromoTitle.TLabel",
            background=ACCENT_SOFT,
            foreground=ACCENT_COLOR,
            font=(font, 14, "bold"),
        )
        style.configure("Promo.TLabel", background=ACCENT_SOFT, foreground=TEXT_COLOR)

        style.configure(
            "Success.TLabel",
            background=SUCCESS_SOFT,
            foreground=SUCCESS_COLOR,
            font=(font, 9, "bold"),
            padding=(10, 4),
        )

        style.configure(
            "TButton",
            background=CARD_BACKGROUND,
            foreground=TEXT_COLOR,
            bordercolor=BORDER_COLOR,
            lightcolor=CARD_BACKGROUND,
            darkcolor=CARD_BACKGROUND,
            focuscolor=CARD_BACKGROUND,
            relief="flat",
            padding=(12, 7),
        )
        style.map(
            "TButton",
            background=[("pressed", ACCENT_SOFT), ("active", ACCENT_SOFT)],
            lightcolor=[("active", ACCENT_SOFT)],
            darkcolor=[("active", ACCENT_SOFT)],
            bordercolor=[("active", ACCENT_COLOR)],
            relief=[("pressed", "flat")],
        )

        style.configure(
            "Accent.TButton",
            background=ACCENT_COLOR,
            foreground="#ffffff",
            bordercolor=ACCENT_COLOR,
            lightcolor=ACCENT_COLOR,
            darkcolor=ACCENT_COLOR,
            focuscolor=ACCENT_COLOR,
            font=(font, 10, "bold"),
            padding=(16, 9),
        )
        style.map(
            "Accent.TButton",
            background=[("pressed", ACCENT_HOVER), ("active", ACCENT_HOVER)],
            lightcolor=[("active", ACCENT_HOVER)],
            darkcolor=[("active", ACCENT_HOVER)],
            bordercolor=[("active", ACCENT_HOVER)],
            foreground=[("active", "#ffffff")],
        )

        style.configure(
            "Arrow.TButton",
            font=(font, 13, "bold"),
            foreground=ACCENT_COLOR,
            width=2,
            anchor="center",
            padding=(8, 3),
        )

        style.configure(
            "CalHeader.TButton",
            font=(font, 11, "bold"),
            bordercolor=CARD_BACKGROUND,
            padding=(8, 5),
        )
 
        style.configure("Danger.TButton", foreground=DANGER_COLOR)
        style.map(
            "Danger.TButton",
            background=[("active", "#fbeceb")],
            lightcolor=[("active", "#fbeceb")],
            darkcolor=[("active", "#fbeceb")],
            bordercolor=[("active", DANGER_COLOR)],
        )

        style.configure(
            "Nav.TButton",
            background=SIDEBAR_BACKGROUND,
            foreground=TEXT_COLOR,
            bordercolor=SIDEBAR_BACKGROUND,
            lightcolor=SIDEBAR_BACKGROUND,
            darkcolor=SIDEBAR_BACKGROUND,
            focuscolor=SIDEBAR_BACKGROUND,
            anchor="w",
            font=(font, 10),
            padding=(14, 10),
        )
        style.map(
            "Nav.TButton",
            background=[("pressed", ACCENT_COLOR), ("active", ACCENT_SOFT)],
            foreground=[("pressed", "#ffffff"), ("active", ACCENT_COLOR)],
            bordercolor=[("pressed", ACCENT_COLOR), ("active", ACCENT_SOFT)],
            lightcolor=[("pressed", ACCENT_COLOR), ("active", ACCENT_SOFT)],
            darkcolor=[("pressed", ACCENT_COLOR), ("active", ACCENT_SOFT)],
            focuscolor=[("pressed", ACCENT_COLOR), ("active", ACCENT_SOFT)],
            font=[("pressed", (font, 10, "bold"))],
            relief=[("pressed", "flat")],
        )

        for widget_style in ("TEntry", "TCombobox"):
            style.configure(
                widget_style,
                fieldbackground=CARD_BACKGROUND,
                background=CARD_BACKGROUND,
                bordercolor=BORDER_COLOR,
                lightcolor=CARD_BACKGROUND,
                darkcolor=CARD_BACKGROUND,
                arrowcolor=ACCENT_COLOR,
                padding=6,
            )
            style.map(
                widget_style,
                bordercolor=[("focus", ACCENT_COLOR)],
                lightcolor=[("focus", ACCENT_COLOR)],
            )
        style.map(
            "TEntry",
            fieldbackground=[("disabled", CARD_BACKGROUND), ("readonly", CARD_BACKGROUND)],
            foreground=[("disabled", TEXT_COLOR)],
            bordercolor=[("disabled", BORDER_COLOR), ("focus", ACCENT_COLOR)],
            lightcolor=[("disabled", CARD_BACKGROUND), ("focus", ACCENT_COLOR)],
        )
        style.map(
            "TCombobox",
            fieldbackground=[("readonly", CARD_BACKGROUND)],
            selectbackground=[("readonly", CARD_BACKGROUND)],
            selectforeground=[("readonly", TEXT_COLOR)],
            bordercolor=[("focus", ACCENT_COLOR)],
        )

        style.configure(
            "Treeview",
            rowheight=30,
            background=CARD_BACKGROUND,
            fieldbackground=CARD_BACKGROUND,
            bordercolor=CARD_BACKGROUND,
            lightcolor=CARD_BACKGROUND,
            darkcolor=CARD_BACKGROUND,
            borderwidth=0,
        )
        style.map(
            "Treeview",
            background=[("selected", ACCENT_SOFT)],
            foreground=[("selected", ACCENT_COLOR)],
        )
        style.configure(
            "Treeview.Heading",
            font=(font, 10, "bold"),
            background=ACCENT_SOFT,
            foreground=ACCENT_COLOR,
            bordercolor=ACCENT_SOFT,
            lightcolor=ACCENT_SOFT,
            darkcolor=ACCENT_SOFT,
            relief="flat",
            padding=(8, 8),
        )
        style.map("Treeview.Heading", background=[("active", ACCENT_SOFT)])

        style.configure(
            "Vertical.TScrollbar",
            background=BORDER_COLOR,
            troughcolor=WINDOW_BACKGROUND,
            bordercolor=WINDOW_BACKGROUND,
            lightcolor=BORDER_COLOR,
            darkcolor=BORDER_COLOR,
            arrowcolor=MUTED_COLOR,
        )

        style.configure("TSeparator", background=BORDER_COLOR)

    def _build_layout(self) -> None:
        header = tk.Frame(self, bg=CARD_BACKGROUND, height=64)
        header.pack(fill="x")
        header.pack_propagate(False)
        brand = tk.Frame(header, bg=CARD_BACKGROUND)
        brand.pack(side="left", padx=22)
        tk.Label(
            brand,
            text="☕",
            bg=ACCENT_COLOR,
            fg="#ffffff",
            font=(FONT_FAMILY, 14),
            width=2,
        ).pack(side="left", pady=14)
        tk.Label(
            brand,
            text="SynCāfé",
            bg=CARD_BACKGROUND,
            fg=ACCENT_COLOR,
            font=(FONT_FAMILY, 19, "bold"),
        ).pack(side="left", padx=(10, 8))
        tk.Label(
            brand,
            text="Resto & Cafe",
            bg=CARD_BACKGROUND,
            fg=MUTED_COLOR,
            font=(FONT_FAMILY, 10),
        ).pack(side="left", pady=(6, 0))

        body = ttk.Frame(self)
        body.pack(fill="both", expand=True)
        sidebar = tk.Frame(body, bg=SIDEBAR_BACKGROUND, width=200)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)
        tk.Frame(body, bg=BORDER_COLOR, width=1).pack(side="left", fill="y")
        tk.Label(
            sidebar,
            text="NAVIGATION",
            bg=SIDEBAR_BACKGROUND,
            fg=MUTED_COLOR,
            font=(FONT_FAMILY, 8, "bold"),
            anchor="w",
        ).pack(fill="x", padx=22, pady=(20, 8))
        self.cart_icon = make_cart_icon(self, TEXT_COLOR)
        self.cart_icon_hover = make_cart_icon(self, ACCENT_COLOR)
        self.cart_icon_active = make_cart_icon(self, "#ffffff")
        for name in ("Dashboard", "Menu", "Cart", "Daily Summary"):
            if name == "Cart":
                button = ttk.Button(
                    sidebar,
                    text=f"  {name}",
                    image=(
                        self.cart_icon,
                        "pressed",
                        self.cart_icon_active,
                        "active",
                        self.cart_icon_hover,
                    ),
                    compound="left",
                    style="Nav.TButton",
                    command=lambda selected=name: self.show_screen(selected),
                )
            else:
                button = ttk.Button(
                    sidebar,
                    text=f"{NAV_ICONS[name]}  {name}",
                    style="Nav.TButton",
                    command=lambda selected=name: self.show_screen(selected),
                )
            button.pack(fill="x", padx=12, pady=3)
            self.navigation[name] = button

        self.content = ttk.Frame(body)
        self.content.pack(side="left", fill="both", expand=True)
        self.status = tk.StringVar(value="Ready")
        status_bar = tk.Frame(self, bg=CARD_BACKGROUND)
        status_bar.pack(fill="x", side="bottom")
        tk.Frame(self, bg=BORDER_COLOR, height=1).pack(fill="x", side="bottom")
        tk.Label(
            status_bar,
            text="●",
            bg=CARD_BACKGROUND,
            fg=SUCCESS_COLOR,
            font=(FONT_FAMILY, 8),
        ).pack(side="left", padx=(14, 0))
        tk.Label(
            status_bar,
            textvariable=self.status,
            anchor="w",
            bg=CARD_BACKGROUND,
            fg=MUTED_COLOR,
            padx=6,
            pady=6,
        ).pack(side="left", fill="x")

    def show_screen(self, name: str) -> None:
        screens = {
            "Dashboard": DashboardScreen,
            "Menu": MenuScreen,
            "Cart": CartScreen,
            "Daily Summary": SummaryScreen,
        }
        if name not in screens:
            raise ValueError(f"Unknown screen: {name}")
        if self.current_screen is not None:
            self.current_screen.destroy()
        self.current_screen = screens[name](self.content, self)
        self.current_screen.pack(fill="both", expand=True)
        self.current_screen_name = name
        for button_name, button in self.navigation.items():
            button.state(["pressed"] if button_name == name else ["!pressed"])

    def refresh_screen(self) -> None:
        self.show_screen(self.current_screen_name)

    def add_to_cart(self, menu_item) -> None:
        self.cart.add(menu_item)
        self.status.set(f"{menu_item.name} added to cart")
        self.refresh_screen()

    def add_combo(self, menu_items) -> None:
        for menu_item in menu_items:
            self.cart.add(menu_item)
        names = " + ".join(item.name for item in menu_items)
        self.status.set(f"Combo added to cart: {names}")
        self.refresh_screen()

    def open_payment(self) -> None:
        if self.cart.is_empty:
            from tkinter import messagebox

            messagebox.showinfo("Cart", "Add at least one item first.", parent=self)
            return
        PaymentScreen(self, self)

    def complete_payment(self, amount_paid: int) -> None:
        order = self.orders.checkout(self.cart, amount_paid)
        self.status.set(f"Payment completed | Order {order.id}")
        if self.current_screen is not None:
            self.current_screen.destroy()
        self.current_screen = ReceiptScreen(self.content, self, order)
        self.current_screen.pack(fill="both", expand=True)
        self.current_screen_name = "Receipt"
