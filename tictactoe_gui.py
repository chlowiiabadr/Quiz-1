import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("⁠tiktaktow ni klow⁠")
root.configure(bg="pink")

header = tk.Label(
    root,
    text="       ❤︎⁠tiktaktow ni klow       ❤︎ ⁠",
    font=("Times New Roman", 30, "bold"),
    bg="pink",
    fg="white"
)
header.grid(row=0, column=0, columnspan=3, pady=20)

current_player = "X"
board = [""] * 9
buttons = []

def check_winner():
    winning_combinations = [
        (0,1,2), (3,4,5), (6,7,8),  #rows
        (0,3,6), (1,4,7), (2,5,8),  #columns
        (0,4,8), (2,4,6)            #diagonals
    ]

    for combo in winning_combinations:
        a, b, c = combo
        if board[a] == board[b] == board[c] and board[a] != "":
            messagebox.showinfo("Game Over", f"Player {board[a]} wins! YAYAYAY")
            root.quit()

    if "" not in board:
        messagebox.showinfo("Game Over ToT", "It's a draw! O.O")
        root.quit()

def button_click(index):
    global current_player

    if board[index] == "":
        board[index] = current_player
        buttons[index]["text"] = current_player
        if current_player == "X":
            buttons[index]["bg"] = "powderblue"
        else:
            buttons[index]["bg"] = "#ddbfe2"
        check_winner()
        current_player = "O" if current_player == "X" else "X"

def restart_game():
    global board, current_player
    board = [""] * 9
    current_player = "X"
    for btn in buttons:
        btn["text"] = ""
        btn["bg"] = "lightyellow"

# buttons
for i in range(9):
    button = tk.Button( 
        root,
        text="",
        font=("Poppins", 30, "bold"),
        width=7,
        height=3,
        bg="lightyellow",
        fg="white",
        bd=0,
        highlightthickness=3,
        activebackground="lightyellow",
        activeforeground="lightyellow",
        command=lambda i=i: button_click(i)
    )
    button.grid(row=i//3 + 1, column=i%3, padx=14, pady=14)
    buttons.append(button)



# restart button
restart_btn = tk.Button(
    root,
    text="Restart",
    font=("Poppins", 14, "bold"),
    bg="#ed90b0",
    fg="white",
    command=restart_game
)
restart_btn.grid(row=4, column=0, columnspan=5, pady=(5, 20))

root.mainloop()