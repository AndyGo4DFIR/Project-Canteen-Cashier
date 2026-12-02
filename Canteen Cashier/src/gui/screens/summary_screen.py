#Coder : Endro Delviaro
import tkinter as tk
from datetime import date, timedelta
from tkinter import messagebox, ttk

from ...utils.constants import FONT_FAMILY
from ...utils.datetime_helper import today_string
from ...utils.money import format_rupiah
from ..components.date_picker import DatePicker

class SummaryScreen(ttk.Frame):
    def __init__(self, master, app) -> None:
        super().__init__(master, padding=22)
        self.app = app
        ttk.Label(self, text="Daily Sales Summary", style="PageTitle.TLabel").pack(
            anchor="w"
        )
        ttk.Label(
            self,
            text="Check the sales recap for any date.",
            style="Muted.TLabel",
        ).pack(anchor="w", pady=(2, 0))
        controls = ttk.Frame(self, style="Card.TFrame", padding=(16, 12))
        controls.pack(fill="x", pady=(16, 14))
        self.report_date = tk.StringVar(value=today_string())
        ttk.Button(
            controls,
            text="❮",
            style="Arrow.TButton",
            command=lambda: self.shift_day(-1),
        ).pack(side="left")
        date_box = ttk.Frame(controls, style="Card.TFrame", padding=1)
        date_box.pack(side="left", padx=6)
        ttk.Label(
            date_box,
            textvariable=self.report_date,
            style="CardTitle.TLabel",
            width=11,
            anchor="center",
            padding=(10, 6),
        ).pack()
        ttk.Button(
            controls,
            text="❯",
            style="Arrow.TButton",
            command=lambda: self.shift_day(1),
        ).pack(side="left")
        self.calendar_button = ttk.Button(
            controls,
            text="\U0001F4C5  Calendar",  # 📅
            command=self.open_calendar,
        )
        self.calendar_button.pack(side="left", padx=(12, 0))
        ttk.Button(
            controls,
            text="Show Summary",
            style="Accent.TButton",
            command=self.refresh,
        ).pack(side="right")

        result_card = ttk.Frame(self, style="Card.TFrame", padding=(22, 18))
        result_card.pack(fill="x")
        self.summary_text = ttk.Label(
            result_card,
            text="",
            style="CardSection.TLabel",
            justify="left",
        )
        self.date_title = ttk.Label(result_card, text="", style="CardMuted.TLabel")
        self.date_title.pack(anchor="w", pady=(0, 8))
        self.summary_text.pack(anchor="w")
        self.refresh()

    def open_calendar(self) -> None:
        try:
            initial = date.fromisoformat(self.report_date.get().strip())
        except ValueError:
            initial = date.today()
        sales_dates = {order.created_at[:10] for order in self.app.reports.orders}
        DatePicker(self.calendar_button, initial, sales_dates, self.pick_date)

    def pick_date(self, picked: date) -> None:
        self.report_date.set(picked.isoformat())
        self.refresh()

    def shift_day(self, step: int) -> None:
        try:
            current = date.fromisoformat(self.report_date.get().strip())
        except ValueError:
            current = date.today()
        self.pick_date(current + timedelta(days=step))
    def refresh(self) -> None:
        date_text = self.report_date.get().strip()
        try:
            date.fromisoformat(date_text)
            report = self.app.reports.daily_summary(date_text)
        except ValueError as error:
            messagebox.showerror("Invalid Date", str(error), parent=self)
            return
        self.date_title.configure(
            text=date.fromisoformat(date_text).strftime("%A, %d %B %Y").upper()
        )
        self.summary_text.configure(
            text=(
                f"Orders : {report.order_count}\n"
                f"Items sold : {report.items_sold}\n"
                f"Gross sales : {format_rupiah(report.gross_sales)}\n"
                f"Discounts : {format_rupiah(report.discounts)}\n"
                f"Net sales : {format_rupiah(report.net_sales)}"
            )
        )
