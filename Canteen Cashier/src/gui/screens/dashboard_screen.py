#Jefri Handika
from tkinter import ttk

from ...utils.datetime_helper import today_string
from ...utils.money import format_rupiah


class DashboardScreen(ttk.Frame):
    def __init__(self, master, app) -> None:
        super().__init__(master, padding=22)
        summary = app.reports.daily_summary()

        ttk.Label(self, text="Dashboard", style="PageTitle.TLabel").pack(anchor="w")
        ttk.Label(
            self,
            text=f"{today_string()} | Welcome to {app.store_name}",
            style="Muted.TLabel",
        ).pack(anchor="w", pady=(2, 16))

        cards = ttk.Frame(self)
        cards.pack(fill="x")
        for index, (title, value) in enumerate(
            (
                ("Orders Today", str(summary.order_count)),
                ("Items Sold", str(summary.items_sold)),
                ("Net Sales", format_rupiah(summary.net_sales)),
            )
        ):
            card = ttk.Frame(cards, style="Card.TFrame", padding=(20, 18))
            card.grid(
                row=0,
                column=index,
                padx=(0, 14) if index < 2 else 0,
                sticky="nsew",
            )
            cards.columnconfigure(index, weight=1, uniform="metric")
            ttk.Label(card, text=title.upper(), style="CardMuted.TLabel").pack(
                anchor="w"
            )
            ttk.Label(card, text=value, style="CardMetric.TLabel").pack(
                anchor="w", pady=(6, 0)
            )

        promo_card = ttk.Frame(self, style="Promo.TFrame", padding=(20, 18))
        promo_card.pack(fill="x", pady=(14, 0))
        ttk.Label(promo_card, text="★  Combo Deals", style="PromoTitle.TLabel").pack(
            anchor="w"
        )
        ttk.Label(
            promo_card,
            text=(
                "Pair any Main Course or Rice Bowl with any Drink and get 25% off your drink!\n"
                "Enjoy an additional 10% discount on orders over Rp150,000.\n"
                "Each main item can be paired with one drink."
            ),
            style="Promo.TLabel",
            wraplength=680,
            justify="left",
        ).pack(anchor="w", pady=(8, 0))

        sale_card = ttk.Frame(self, style="Card.TFrame", padding=(20, 18))
        sale_card.pack(fill="x", pady=(14, 0))
        sale_text = ttk.Frame(sale_card, style="CardInner.TFrame")
        sale_text.pack(side="left", fill="x", expand=True)
        ttk.Label(sale_text, text="Start a Sale", style="CardSection.TLabel").pack(
            anchor="w"
        )
        ttk.Label(
            sale_text,
            text="Choose menu items, review the cart, and complete payment.",
            style="CardMuted.TLabel",
        ).pack(anchor="w", pady=(4, 0))
        ttk.Button(
            sale_card,
            text="Open Menu  →",
            style="Accent.TButton",
            command=lambda: app.show_screen("Menu"),
        ).pack(side="right")
