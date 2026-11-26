import tkinter as tk
import random

# ==========================================
# GAME SETTINGS
# ==========================================

window = tk.Tk()
window.title("Play Korean Marble Game!")

screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_width = min(1000, screen_width - 100)
window_height = min(900, screen_height - 100)

window.geometry(
    f"{window_width}x{window_height}+"
    f"{(screen_width - window_width) // 2}+"
    f"{(screen_height - window_height) // 2}"
)

window.minsize(650, 650)
window.configure(bg="#FFFFFF")
window.resizable(True, True)

FONT = "Avenir Next"

WHITE = "#FFFFFF"
BLACK = "#111111"
DARK_GRAY = "#666666"

TITLE_RED = "#E85D5D"
TITLE_BLUE = "#527BD9"
TITLE_GREEN = "#54A982"
TITLE_YELLOW = "#F2C451"

# Game variables
player1_marbles = 10
player2_marbles = 10

player1_choice = 1
player2_choice = 1

player1_parity = ""
player2_parity = ""

winner = None
main_frame = None


# ==========================================
# SCREEN MANAGEMENT
# ==========================================

def clear_screen():
    global main_frame

    if main_frame is not None:
        main_frame.destroy()

    main_frame = tk.Frame(window, bg=WHITE)
    main_frame.pack(fill="both", expand=True)


# ==========================================
# TITLE DESIGN
# ==========================================

def draw_title_circles(parent, size=30, gap=70, canvas_width=280):

    circle_canvas = tk.Canvas(
        parent,
        width=canvas_width,
        height=size + 20,
        bg=WHITE,
        highlightthickness=0
    )

    circle_colors = [
        TITLE_RED,
        TITLE_BLUE,
        TITLE_GREEN,
        TITLE_YELLOW
    ]

    start_x = (canvas_width - (3 * gap + size)) / 2
    y = 10

    for i, color in enumerate(circle_colors):
        x = start_x + i * gap

        circle_canvas.create_oval(
            x, y,
            x + size, y + size,
            fill=color,
            outline=""
        )

    return circle_canvas


def show_game_header(parent):

    header = tk.Frame(parent, bg=WHITE)
    header.pack(fill="x", pady=(25, 15))

    draw_title_circles(
        header,
        size=12,
        gap=28,
        canvas_width=120
    ).pack()

    tk.Label(
        header,
        text="HOLJJAK",
        font=(FONT, 30, "bold"),
        fg=BLACK,
        bg=WHITE
    ).pack()


# ==========================================
# BUTTON DESIGN
# ==========================================

def create_outline_button(parent, text, command, width=25):

    button_frame = tk.Frame(
        parent,
        bg=BLACK,
        padx=1,
        pady=1
    )

    button_label = tk.Label(
        button_frame,
        text=text,
        font=(FONT, 13),
        bg=WHITE,
        fg=BLACK,
        width=width,
        height=2,
        cursor="hand2"
    )

    button_label.pack()

    button_label.bind(
        "<Button-1>",
        lambda event: command()
    )

    return button_frame


# ==========================================
# HOME SCREEN
# ==========================================

def home_screen():

    clear_screen()

    home_frame = tk.Frame(main_frame, bg=WHITE)
    home_frame.place(
        relx=0.5,
        rely=0.5,
        anchor="center"
    )

    draw_title_circles(
        home_frame,
        size=30,
        gap=70,
        canvas_width=280
    ).pack(pady=(0, 15))

    tk.Label(
        home_frame,
        text="HOLJJAK",
        font=(FONT, 80, "bold"),
        fg=BLACK,
        bg=WHITE
    ).pack(pady=(0, 5))

    tk.Label(
        home_frame,
        text="REVISED TRADITIONAL KOREAN MARBLE GAME",
        font=(FONT, 13),
        fg=DARK_GRAY,
        bg=WHITE
    ).pack(pady=(0, 30))

    create_outline_button(
        home_frame,
        "START",
        start_game,
        width=25
    ).pack(pady=(175, 0))


# ==========================================
# START / RESTART GAME
# ==========================================

def start_game():

    global player1_marbles, player2_marbles
    global player1_choice, player2_choice
    global player1_parity, player2_parity
    global winner

    player1_marbles = 10
    player2_marbles = 10

    player1_choice = 1
    player2_choice = 1

    winner = None

    player1_parity = random.choice(["ODD", "EVEN"])
    player2_parity = (
        "EVEN" if player1_parity == "ODD" else "ODD"
    )

    player1_turn()


def restart_game():
    start_game()


# ==========================================
# PLAYER 1 TURN
# ==========================================

def player1_turn():

    global player1_choice

    clear_screen()
    show_game_header(main_frame)

    tk.Label(
        main_frame,
        text="PLAYER 1'S TURN",
        font=(FONT, 30, "bold"),
        fg=BLACK,
        bg=WHITE
    ).pack(pady=(200, 0))

    tk.Label(
        main_frame,
        text=f"CURRENT MARBLE: {player1_marbles}",
        font=(FONT, 15),
        fg=DARK_GRAY,
        bg=WHITE
    ).pack(pady=(0, 10))

    max_choice = min(5, player1_marbles)
    selected_number = tk.IntVar(value=1)

    selection_frame = tk.Frame(main_frame, bg=WHITE)
    selection_frame.pack(pady=15)

    for number in range(1, max_choice + 1):

        tk.Radiobutton(
            selection_frame,
            text=str(number),
            variable=selected_number,
            value=number,
            font=(FONT, 16),
            bg=WHITE,
            fg=BLACK,
            activebackground=WHITE,
            selectcolor=WHITE
        ).pack(side="left", padx=12)

    def confirm():

        global player1_choice

        player1_choice = selected_number.get()
        handoff_screen()

    create_outline_button(
        main_frame,
        "GRAB IN HAND",
        confirm
    ).pack(pady=40)


# ==========================================
# HANDOFF SCREEN
# ==========================================

def handoff_screen():

    clear_screen()

    draw_title_circles(
        main_frame,
        size=30,
        gap=70,
        canvas_width=280
    ).pack(pady=(250, 15))

    tk.Label(
        main_frame,
        text="HOLJJAK",
        font=(FONT, 80, "bold"),
        fg=BLACK,
        bg=WHITE
    ).pack(pady=(0, 5))

    create_outline_button(
        main_frame,
        "SWITCH PLAYER",
        player2_turn,
        width=22
    ).pack(pady=(50, 0))


# ==========================================
# PLAYER 2 TURN
# ==========================================

def player2_turn():

    clear_screen()
    show_game_header(main_frame)

    tk.Label(
        main_frame,
        text="PLAYER 2'S TURN",
        font=(FONT, 30, "bold"),
        fg=BLACK,
        bg=WHITE
    ).pack(pady=(200, 0))

    tk.Label(
        main_frame,
        text=f"CURRENT MARBLE: {player2_marbles}",
        font=(FONT, 15),
        fg=DARK_GRAY,
        bg=WHITE
    ).pack(pady=(0, 10))

    max_choice = min(5, player2_marbles)
    selected_number = tk.IntVar(value=1)

    selection_frame = tk.Frame(main_frame, bg=WHITE)
    selection_frame.pack(pady=15)

    for number in range(1, max_choice + 1):

        tk.Radiobutton(
            selection_frame,
            text=str(number),
            variable=selected_number,
            value=number,
            font=(FONT, 16),
            bg=WHITE,
            fg=BLACK,
            activebackground=WHITE,
            selectcolor=WHITE
        ).pack(side="left", padx=12)

    def confirm():

        global player2_choice

        player2_choice = selected_number.get()
        calculate_result()

    create_outline_button(
        main_frame,
        "GRAB IN HAND",
        confirm
    ).pack(pady=40)


# ==========================================
# CALCULATE RESULT
# ==========================================

def calculate_result():

    global player1_marbles, player2_marbles, winner

    total = player1_choice + player2_choice
    result = "EVEN" if total % 2 == 0 else "ODD"

    if result == player1_parity:

        winner = "PLAYER 1"

        player1_marbles += player2_choice
        player2_marbles -= player2_choice

    else:

        winner = "PLAYER 2"

        player2_marbles += player1_choice
        player1_marbles -= player1_choice

    result_screen()


# ==========================================
# RESULT SCREEN
# ==========================================

def result_screen():

    clear_screen()
    show_game_header(main_frame)

    tk.Label(
        main_frame,
        text=f"{winner} TAKES IT ALL.",
        font=(FONT, 50, "bold"),
        fg=BLACK,
        bg=WHITE
    ).pack(pady=(200, 15))

    if player1_marbles <= 0 or player2_marbles <= 0:

        create_outline_button(
            main_frame,
            "SEE FINAL RESULT",
            end_game,
            width=22
        ).pack(pady=25)

    else:

        create_outline_button(
            main_frame,
            "CONTINUE TO NEXT ROUND",
            player1_turn,
            width=30
        ).pack(pady=25)


# ==========================================
# END GAME
# ==========================================

def end_game():

    clear_screen()
    show_game_header(main_frame)

    final_winner = (
        "PLAYER 2" if player1_marbles <= 0 else "PLAYER 1"
    )

    tk.Label(
        main_frame,
        text="GAME OVER",
        font=(FONT, 60, "bold"),
        fg=BLACK,
        bg=WHITE
    ).pack(pady=(150, 0))

    tk.Label(
        main_frame,
        text=f"{final_winner}'S VICTORY!",
        font=(FONT, 20),
        fg=DARK_GRAY,
        bg=WHITE
    ).pack(pady=(5, 30))

    create_outline_button(
        main_frame,
        "PLAY AGAIN",
        restart_game,
        width=22
    ).pack(pady=20)

    create_outline_button(
        main_frame,
        "QUIT",
        window.destroy,
        width=22
    ).pack(pady=5)


# ==========================================
# RUN GAME
# ==========================================

home_screen()
window.mainloop()
