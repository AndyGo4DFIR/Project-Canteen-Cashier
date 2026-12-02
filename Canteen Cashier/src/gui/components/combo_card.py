from tkinter import ttk

from ...utils.constants import FONT_FAMILY, MUTED_COLOR
from ...utils.money import format_rupiah


class ComboCard(ttk.Frame):
    def __init__(self, master, title, menu_items, quote, on_add) -> None:
        super().__init__(master, padding=14, style="Card.TFrame")
        ttk.Button(
            self,
            text="+  Add Combo",
            style="Accent.TButton",
            command=lambda: on_add(menu_items),
        ).pack(side="bottom", fill="x")

        prices = ttk.Frame(self, style="CardInner.TFrame")
        prices.pack(side="bottom", anchor="w", pady=(8, 10))
        ttk.Label(
            prices,
            text=format_rupiah(quote.total),
            style="CardPrice.TLabel",
        ).pack(side="left")
        if quote.total < quote.subtotal:
            ttk.Label(
                prices,
                text=format_rupiah(quote.subtotal),
                style="Card.TLabel",
                foreground=MUTED_COLOR,
                font=(FONT_FAMILY, 9, "overstrike"),
            ).pack(side="left", padx=(8, 0), pady=(3, 0))

        ttk.Label(self, text=title, style="CardTitle.TLabel").pack(anchor="w")
        ttk.Label(
            self,
            text=" + ".join(item.name for item in menu_items),
            style="CardMuted.TLabel",
            wraplength=170,
            justify="left",
        ).pack(anchor="w", pady=(2, 0))
