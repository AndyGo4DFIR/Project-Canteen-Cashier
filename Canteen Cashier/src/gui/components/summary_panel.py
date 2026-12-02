#Jefri Handika
from tkinter import ttk

class SummaryPanel(ttk.Frame):
    def __init__(self, master) -> None:
        super().__init__(master, style="Card.TFrame", padding=(18, 10))
        self.subtotal = ttk.Label(self, text="", style="Card.TLabel")
        self.combo_discount = ttk.Label(self, text="", style="CardDiscount.TLabel")
        self.order_discount = ttk.Label(self, text="", style="CardDiscount.TLabel")
        self.total = ttk.Label(self, text="", style="CardTotal.TLabel")
        for label in (
            self.subtotal,
            self.combo_discount,
            self.order_discount,
        ):
            label.pack(anchor="e", pady=2)
        ttk.Separator(self, orient="horizontal").pack(fill="x", pady=(6, 4))
        self.total.pack(anchor="e", pady=2)

    def refresh(self, quote, format_money) -> None:
        self.subtotal.configure(text=f"Subtotal: {format_money(quote.subtotal)}")
        self.combo_discount.configure(
            text=f"Combo discount: -{format_money(quote.combo_discount)}"
        )
        self.order_discount.configure(
            text=f"Order discount: -{format_money(quote.order_discount)}"
        )
        self.total.configure(text=f"Total: {format_money(quote.total)}")
