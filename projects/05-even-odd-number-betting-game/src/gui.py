"""Dark-themed Tkinter GUI for the Even-Odd Betting Game.

Refactored from `Untitled5.ipynb` (Cell 16) to delegate game state and
validation to `BettingGameEngine`.
"""

from __future__ import annotations

from src.engine import BettingGameEngine


def launch_gui(starting_balance: int = 1000) -> None:
    """Launch the Tkinter desktop window (requires Tkinter + graphical display)."""
    import tkinter as tk  # Deferred import so headless CLI/tests do not require Tk

    engine = BettingGameEngine(starting_balance=starting_balance)

    root = tk.Tk()
    root.title("Even / Odd Betting Game")
    root.geometry("420x500")
    root.configure(bg="#0f172a")

    main_frame = tk.Frame(root, bg="#111827", bd=2, relief="ridge")
    main_frame.place(relx=0.5, rely=0.5, anchor="center", width=350, height=450)

    tk.Label(
        main_frame, text="EVEN / ODD", font=("Arial", 20, "bold"), bg="#111827", fg="#facc15"
    ).pack(pady=15)

    balance_label = tk.Label(
        main_frame, text=f"Rs. {engine.balance}", font=("Arial", 16, "bold"), bg="#111827", fg="#38bdf8"
    )
    balance_label.pack(pady=5)

    entry_bet = tk.Entry(
        main_frame, font=("Arial", 16), justify="center", bd=0, bg="#1f2937", fg="white"
    )
    entry_bet.pack(pady=15, ipady=8, ipadx=10)

    system_title = tk.Label(
        main_frame, text="RESULT", font=("Arial", 12), bg="#111827", fg="#9ca3af"
    )
    system_label = tk.Label(
        main_frame, text="?", font=("Arial", 28, "bold"), bg="#111827", fg="white"
    )
    result_label = tk.Label(main_frame, text="", font=("Arial", 14, "bold"), bg="#111827")

    def handle_play(choice: str) -> None:
        try:
            bet = int(entry_bet.get())
            res = engine.play_even_odd(choice, bet)
        except (ValueError, RuntimeError) as exc:
            result_label.config(text=str(exc), fg="#ff4d4d")
            return

        system_label.config(text=str(res.system_number))
        if res.won:
            result_label.config(text=f"+Rs.{res.net_change}", fg="#00ff99")
        else:
            result_label.config(text=f"-Rs.{abs(res.net_change)}", fg="#ff4d4d")

        balance_label.config(text=f"Rs. {engine.balance}")
        entry_bet.delete(0, tk.END)
        if engine.is_game_over:
            result_label.config(text="Game Over", fg="white")

    btn_frame = tk.Frame(main_frame, bg="#111827")
    btn_frame.pack(pady=10)

    tk.Button(
        btn_frame, text="EVEN", font=("Arial", 12, "bold"), bg="#2563eb", fg="white",
        width=10, command=lambda: handle_play("even"),
    ).grid(row=0, column=0, padx=10)

    tk.Button(
        btn_frame, text="ODD", font=("Arial", 12, "bold"), bg="#7c3aed", fg="white",
        width=10, command=lambda: handle_play("odd"),
    ).grid(row=0, column=1, padx=10)

    system_title.pack(pady=(20, 0))
    system_label.pack()
    result_label.pack(pady=15)

    root.mainloop()
