import tkinter as tk
import random
import time

words = "apple book computer happy water school people world learn python keyboard simple".split()

start_time = None
raw_chars = 0
correct_chars = 0
best_score = 0
current_word = ""
timer_job = None

def new_word():
    global current_word
    current_word = random.choice(words)
    word_label.config(text=current_word)

def start_test(event=None):
    global start_time
    if start_time is None:
        start_time = time.time()
        update_timer()

def submit_word(event):
    global raw_chars, correct_chars

    typed = entry.get().strip()

    if typed:
        raw_chars += len(typed) + 1

        if typed == current_word:
            correct_chars += len(current_word) + 1

        entry.delete(0, tk.END)
        new_word()

    return "break"

def update_timer():
    global timer_job

    remaining = 60 - int(time.time() - start_time)
    timer_label.config(text=f"Time left: {max(0, remaining)}")

    if remaining <= 0:
        finish_test()
    else:
        timer_job = window.after(200, update_timer)

def finish_test():
    global best_score

    entry.config(state="disabled")

    raw_cpm = raw_chars
    corrected_cpm = correct_chars
    wpm = round(corrected_cpm / 5)

    best_score = max(best_score, wpm)

    result_label.config(
        text=f"Raw CPM: {raw_cpm}   Corrected CPM: {corrected_cpm}   WPM: {wpm}"
    )
    best_label.config(text=f"Your best: {best_score} WPM")

def restart():
    global start_time, raw_chars, correct_chars, timer_job

    if timer_job:
        window.after_cancel(timer_job)

    start_time = None
    raw_chars = 0
    correct_chars = 0

    entry.config(state="normal")
    entry.delete(0, tk.END)

    timer_label.config(text="Time left: 60")
    result_label.config(text="")

    new_word()
    entry.focus_set()

# Window
window = tk.Tk()
window.title("Typing Speed Test")
window.geometry("650x350")
window.configure(bg="white")

tk.Label(
    window, text="Typing Speed Test",
    font=("Arial", 22, "bold"), bg="white"
).pack(pady=20)

word_label = tk.Label(
    window, text="", font=("Arial", 28),
    fg="blue", bg="white"
)
word_label.pack(pady=15)

entry = tk.Entry(window, font=("Arial", 18), justify="center", width=25)
entry.pack(pady=10)
entry.bind("<KeyPress>", start_test)
entry.bind("<space>", submit_word)

timer_label = tk.Label(
    window, text="Time left: 60",
    font=("Arial", 14), bg="white"
)
timer_label.pack(pady=10)

result_label = tk.Label(
    window, text="", font=("Arial", 12), bg="white"
)
result_label.pack(pady=10)

best_label = tk.Label(
    window, text="Your best: 0 WPM",
    font=("Arial", 12), bg="white"
)
best_label.pack(pady=5)

tk.Button(
    window, text="Restart",
    command=restart, font=("Arial", 12)
).pack(pady=10)

new_word()
entry.focus_set()

window.mainloop()