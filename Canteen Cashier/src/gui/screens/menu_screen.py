#Jefri Handika
import tkinter as tk
from tkinter import ttk

from ...models import Cart
from ...utils.constants import COMBO_DEALS, FONT_FAMILY, WINDOW_BACKGROUND
from ..components.combo_card import ComboCard
from ..components.item_card import ItemCard


class MenuScreen(ttk.Frame):
    def __init__(self, master, app) -> None:
        super().__init__(master)
        self.app = app
        self.category = tk.StringVar(value="All Categories")
        self.search = tk.StringVar()

        canvas = tk.Canvas(self, highlightthickness=0, bg=WINDOW_BACKGROUND)
        scrollbar = ttk.Scrollbar(self, orient="vertical", command=canvas.yview)
        page = ttk.Frame(canvas, padding=(22, 22, 16, 22))
        page.bind(
            "<Configure>",
            lambda _event: canvas.configure(scrollregion=canvas.bbox("all")),
        )
        window_id = canvas.create_window((0, 0), window=page, anchor="nw")
        canvas.bind(
            "<Configure>",
            lambda event: canvas.itemconfigure(window_id, width=event.width),
        )
        canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y", padx=(0, 4), pady=6)
        canvas.pack(side="left", fill="both", expand=True)
        self.canvas = canvas

        header = ttk.Frame(page)
        header.pack(fill="x")
        title_box = ttk.Frame(header)
        title_box.pack(side="left")
        ttk.Label(title_box, text="Menu", style="PageTitle.TLabel").pack(anchor="w")
        ttk.Label(
            title_box,
            text="Pick items to add to the current order.",
            style="Muted.TLabel",
        ).pack(anchor="w", pady=(2, 0))
        ttk.Button(
            header,
            text="  View Cart  →",
            image=app.cart_icon,
            compound="left",
            command=lambda: app.show_screen("Cart"),
        ).pack(side="right")

        self._build_combo_deals(page)

        filters = ttk.Frame(page, style="Card.TFrame", padding=(16, 12))
        filters.pack(fill="x", pady=(0, 14))
        ttk.Label(filters, text="Category", style="CardMuted.TLabel").pack(side="left")
        categories = ["All Categories", *sorted({item.category for item in app.menu})]
        category_box = ttk.Combobox(
            filters,
            values=categories,
            textvariable=self.category,
            state="readonly",
            width=18,
        )
        category_box.pack(side="left", padx=(8, 22))
        category_box.bind("<<ComboboxSelected>>", lambda _event: self.refresh())
        ttk.Label(filters, text="⌕  Search", style="CardMuted.TLabel").pack(side="left")
        search_box = ttk.Entry(filters, textvariable=self.search, width=30)
        search_box.pack(side="left", padx=(8, 0))
        search_box.bind("<KeyRelease>", lambda _event: self.refresh())

        self.cards_frame = ttk.Frame(page)
        self.cards_frame.pack(fill="x")

        self._bind_mousewheel()
        self.bind("<Destroy>", lambda _event: self._unbind_mousewheel())
        self.refresh()

    def _build_combo_deals(self, parent) -> None:
        menu_by_id = {item.id: item for item in self.app.menu}
        deals = []
        for title, *item_ids in COMBO_DEALS:
            if all(item_id in menu_by_id for item_id in item_ids):
                deals.append((title, [menu_by_id[item_id] for item_id in item_ids]))
        if not deals:
            return

        section = ttk.Frame(parent, style="Promo.TFrame", padding=(14, 10))
        section.pack(fill="x", pady=(16, 12))
        ttk.Label(
            section,
            text="★  Combo Deals  ·  one click adds the main + drink (25% off the drink)",
            style="Promo.TLabel",
            font=(FONT_FAMILY, 10, "bold"),
        ).pack(anchor="w", pady=(0, 8))
        row = ttk.Frame(section, style="Promo.TFrame")
        row.pack(fill="x")
        for index, (title, menu_items) in enumerate(deals):
            preview = Cart()
            for menu_item in menu_items:
                preview.add(menu_item)
            quote = self.app.pricing.calculate(preview)
            ComboCard(row, title, menu_items, quote, self.app.add_combo).grid(
                row=0,
                column=index,
                padx=(0, 10) if index < len(deals) - 1 else 0,
                sticky="nsew",
            )
            row.columnconfigure(index, weight=1, uniform="combo")

    def _bind_mousewheel(self) -> None:
        self.bind_all("<MouseWheel>", self._on_mousewheel)  
        self.bind_all("<Button-4>", self._on_mousewheel)  
        self.bind_all("<Button-5>", self._on_mousewheel)  

    def _unbind_mousewheel(self) -> None:
        try:
            self.unbind_all("<MouseWheel>")
            self.unbind_all("<Button-4>")
            self.unbind_all("<Button-5>")
        except tk.TclError:
            pass

    def _on_mousewheel(self, event) -> None:
        if not self.canvas.winfo_exists():
            return
        hovered = self.winfo_containing(event.x_root, event.y_root)
        canvas_path = str(self.canvas)
        hovered_path = str(hovered) if hovered is not None else ""
        if hovered_path != canvas_path and not hovered_path.startswith(canvas_path + "."):
            return  
        if hovered.winfo_class() == "TCombobox":
            return 
        if self.canvas.yview() == (0.0, 1.0):
            return  
        if getattr(event, "num", None) == 4:
            step = -1
        elif getattr(event, "num", None) == 5:
            step = 1
        elif event.delta:
            notches = max(1, abs(event.delta) // 120)
            step = -notches if event.delta > 0 else notches
        else:
            return
        self.canvas.yview_scroll(step, "units")

    def refresh(self) -> None:
        for child in self.cards_frame.winfo_children():
            child.destroy()
        search_text = self.search.get().strip().casefold()
        selected_category = self.category.get()
        items = [
            item for item in self.app.menu
            if (selected_category == "All Categories" or item.category == selected_category)
            and search_text in item.name.casefold()
        ]
        if not items:
            ttk.Label(
                self.cards_frame,
                text="No menu items found.",
                style="Muted.TLabel",
            ).grid(row=0, column=0, padx=8, pady=20)
        for index, item in enumerate(items):
            ItemCard(
                self.cards_frame,
                item,
                self.app.add_to_cart,
            ).grid(row=index // 3, column=index % 3, padx=7, pady=7, sticky="nsew")
        for column in range(3):
            self.cards_frame.columnconfigure(column, weight=1, uniform="card")
