#Jefri Handika
from tkinter import ttk

from ...utils.money import format_rupiah


class ItemCard(ttk.Frame):
    def __init__(self, master, menu_item, on_add) -> None:
        super().__init__(master, padding=16, style="Card.TFrame")
        ttk.Button(
            self,
            text="+  Add to Cart",
            style="Accent.TButton",
            command=lambda: on_add(menu_item),
        ).pack(side="bottom", fill="x")
        ttk.Label(
            self,
            text=format_rupiah(menu_item.price),
            style="CardPrice.TLabel",
        ).pack(side="bottom", anchor="w", pady=(6, 12))
        ttk.Label(
            self,
            text=menu_item.category.upper(),
            style="Badge.TLabel",
        ).pack(anchor="w", pady=(0, 8))
        ttk.Label(
            self,
            text=menu_item.name,
            style="CardTitle.TLabel",
            wraplength=200,
        ).pack(anchor="w")
