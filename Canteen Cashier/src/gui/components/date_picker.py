#Coder : Andy
#Class DatePicker digunakan untuk Mengatur Kalender pada Summary screen
import calendar
import tkinter as tk
from datetime import date
from tkinter import ttk
from ...utils.constants import (
    ACCENT_COLOR,
    ACCENT_SOFT,
    CARD_BACKGROUND,
    FONT_FAMILY,
    MUTED_COLOR,
    TEXT_COLOR,
)

WEEKDAYS = ("Mo", "Tu", "We", "Th", "Fr", "Sa", "Su")
HOVER_BACKGROUND = "#e9ddd0"
YEARS_PER_PAGE = 12


class DatePicker(tk.Toplevel):
    def __init__(self, parent, initial: date, marked_dates: set[str], on_select) -> None:
        super().__init__(parent)
        self.title("Select Date")
        self.configure(background=CARD_BACKGROUND)
        self.resizable(False, False)
        self.transient(parent.winfo_toplevel())

        self.selected = initial
        self.shown_year = initial.year
        self.shown_month = initial.month
        self.marked_dates = marked_dates
        self.on_select = on_select
        self.today = date.today()
        self.view = "days"
        self.year_page_start = self._page_start(initial.year)

        body = ttk.Frame(self, style="CardInner.TFrame", padding=14)
        body.pack(fill="both", expand=True)

        header = ttk.Frame(body, style="CardInner.TFrame")
        header.pack(fill="x", pady=(0, 10))
        ttk.Button(
            header,
            text="❮",
            style="Arrow.TButton",
            command=lambda: self._step(-1),
        ).pack(side="left")
        ttk.Button(
            header,
            text="❯",
            style="Arrow.TButton",
            command=lambda: self._step(1),
        ).pack(side="right")
        title = ttk.Frame(header, style="CardInner.TFrame")
        title.pack(expand=True)
        self.month_button = ttk.Button(
            title,
            style="CalHeader.TButton",
            command=lambda: self._show("months"),
        )
        self.month_button.pack(side="left")
        self.year_button = ttk.Button(
            title,
            style="CalHeader.TButton",
            command=lambda: self._show("years"),
        )
        self.year_button.pack(side="left", padx=(2, 0))

        self.grid_frame = tk.Frame(body, bg=CARD_BACKGROUND)
        self.grid_frame.pack()

        footer = ttk.Frame(body, style="CardInner.TFrame")
        footer.pack(fill="x", pady=(10, 0))
        tk.Label(
            footer,
            text="■",
            bg=CARD_BACKGROUND,
            fg=ACCENT_SOFT,
            font=(FONT_FAMILY, 11),
        ).pack(side="left")
        ttk.Label(footer, text="has sales", style="CardMuted.TLabel").pack(
            side="left", padx=(2, 0)
        )
        ttk.Button(
            footer,
            text="Today",
            style="Accent.TButton",
            command=lambda: self._choose(self.today),
        ).pack(side="right")

        self.bind("<Escape>", lambda _event: self.destroy())
        self._draw()
        self._place_near(parent)
        self.grab_set()
        self.focus_set()

    def _place_near(self, widget) -> None:
        self.update_idletasks()
        x = widget.winfo_rootx()
        y = widget.winfo_rooty() + widget.winfo_height() + 4
        self.geometry(f"+{x}+{y}")

    @staticmethod
    def _page_start(year: int) -> int:
        return year - (year % YEARS_PER_PAGE)

    def _show(self, view: str) -> None:
        self.view = view
        if view == "years":
            self.year_page_start = self._page_start(self.shown_year)
        self._draw()

    def _step(self, step: int) -> None:
        """Panah ❮ ❯: geser 1 bulan / 1 tahun / 12 tahun sesuai tampilan."""
        if self.view == "days":
            month = self.shown_month + step
            year = self.shown_year
            if month < 1:
                month, year = 12, year - 1
            elif month > 12:
                month, year = 1, year + 1
            self.shown_month, self.shown_year = month, year
        elif self.view == "months":
            self.shown_year += step
        else:
            self.year_page_start += step * YEARS_PER_PAGE
        self._draw()

    def _draw(self) -> None:
        for child in self.grid_frame.winfo_children():
            child.destroy()
        self.month_button.configure(text=f"{calendar.month_name[self.shown_month]} ▾")
        if self.view == "years":
            last_year = self.year_page_start + YEARS_PER_PAGE - 1
            self.year_button.configure(text=f"{self.year_page_start} – {last_year}")
        else:
            self.year_button.configure(text=f"{self.shown_year} ▾")

        if self.view == "months":
            self._draw_months()
        elif self.view == "years":
            self._draw_years()
        else:
            self._draw_days()

    def _draw_days(self) -> None:
        for column, name in enumerate(WEEKDAYS):
            tk.Label(
                self.grid_frame,
                text=name,
                bg=CARD_BACKGROUND,
                fg=MUTED_COLOR,
                font=(FONT_FAMILY, 8, "bold"),
                width=4,
            ).grid(row=0, column=column, pady=(0, 4))

        weeks = calendar.Calendar(firstweekday=0).monthdatescalendar(
            self.shown_year, self.shown_month
        )
        for row, week in enumerate(weeks, start=1):
            for column, day in enumerate(week):
                self._day_cell(day).grid(row=row, column=column, padx=1, pady=1)

    def _draw_months(self) -> None:
        sales_months = {text[:7] for text in self.marked_dates}
        for index in range(12):
            month = index + 1
            key = f"{self.shown_year:04d}-{month:02d}"
            cell = self._cell(
                text=calendar.month_abbr[month],
                selected=(month == self.selected.month and self.shown_year == self.selected.year),
                marked=key in sales_months,
                current=(month == self.today.month and self.shown_year == self.today.year),
                width=8,
                command=lambda chosen=month: self._pick_month(chosen),
            )
            cell.grid(row=index // 3, column=index % 3, padx=2, pady=2)

    def _draw_years(self) -> None:
        sales_years = {text[:4] for text in self.marked_dates}
        for index in range(YEARS_PER_PAGE):
            year = self.year_page_start + index
            cell = self._cell(
                text=str(year),
                selected=(year == self.selected.year),
                marked=str(year) in sales_years,
                current=(year == self.today.year),
                width=8,
                command=lambda chosen=year: self._pick_year(chosen),
            )
            cell.grid(row=index // 3, column=index % 3, padx=2, pady=2)

    def _day_cell(self, day: date) -> tk.Label:
        cell = self._cell(
            text=str(day.day),
            selected=(day == self.selected),
            marked=day.isoformat() in self.marked_dates,
            current=(day == self.today),
            width=4,
            command=lambda: self._choose(day),
            faded=(day.month != self.shown_month),
        )
        return cell

    def _cell(self, text, selected, marked, current, width, command, faded=False) -> tk.Label:
        background = CARD_BACKGROUND
        foreground = "#c9c1b8" if faded else TEXT_COLOR
        weight = "normal"
        if marked:
            background = ACCENT_SOFT
            foreground = foreground if faded else ACCENT_COLOR
            weight = "bold"
        if current and not faded:
            foreground = ACCENT_COLOR
            weight = "bold"
        if selected:
            background, foreground, weight = ACCENT_COLOR, "#ffffff", "bold"

        cell = tk.Label(
            self.grid_frame,
            text=text,
            bg=background,
            fg=foreground,
            font=(FONT_FAMILY, 9, weight),
            width=width,
            pady=5 if width == 4 else 10,
            cursor="hand2",
        )
        cell.bind("<Button-1>", lambda _event: command())
        if not selected:
            cell.bind("<Enter>", lambda _event: cell.configure(bg=HOVER_BACKGROUND))
            cell.bind("<Leave>", lambda _event: cell.configure(bg=background))
        return cell

    def _pick_month(self, month: int) -> None:
        self.shown_month = month
        self._show("days")

    def _pick_year(self, year: int) -> None:
        self.shown_year = year
        self._show("months")

    def _choose(self, day: date) -> None:
        self.on_select(day)
        self.destroy()