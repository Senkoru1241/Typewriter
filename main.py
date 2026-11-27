import random
import requests
from tkinter import *
from tkinter import ttk
import customtkinter as ctk
from PIL import Image, ImageTk

# initalizing tkinter window
root = Tk()
root.title("Typewriter")
root.geometry('1000x800')
root.configure(background='white')
root.columnconfigure((0, 1, 2, 3), weight=1)

# logo setup
logo = Image.open("logo.png")
logo.thumbnail((400, 400))

logo = ImageTk.PhotoImage(logo)
logo_label = Label(root, image=logo, background='white')
logo_label.image = logo
logo_label.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="")

# separator setup (divider line)
separator = ttk.Separator(root, orient='horizontal')
separator.place(relx=0, rely=0.15, relwidth=1)

# page outline
page = ctk.CTkFrame(
    master=root,
    width=850,
    height=700,
    corner_radius=20,
    fg_color="#FFFFFF",
    border_width=2,
    border_color="#8B5A2B"
)

page.grid_propagate(False)
page.grid(row=1, column=0, columnspan=4, pady=100, sticky="")
page.rowconfigure(0, weight=1)
page.columnconfigure(0, weight=1)

# sentence box
sentence_box = Text(
    page,
    font=("Times New Roman", 20),
    background="white",
    fg="#8E6D4D",
    insertbackground="#8E6D4D",
    wrap="word",
    bd=0,
    highlightthickness=0,
    height=18,
    width=42
)
sentence_box.grid(row=0, column=0, padx=70, pady=70, sticky="nsew")

sentence_box.tag_config("correct", foreground="green")
sentence_box.tag_config("highlight", background="#A9DFBF")

# random sentence logic (using API)
def random_sentence():
    global letter_index
    letter_index = 0

    url1 = f"https://dummyjson.com/posts/{random.randint(1, 251)}"
    url2 = f"https://dummyjson.com/posts/{random.randint(1, 251)}"
    url3 = f"https://dummyjson.com/posts/{random.randint(1, 251)}"

    response1 = requests.get(url1, timeout=5)
    response2 = requests.get(url2, timeout=5)
    response3 = requests.get(url3, timeout=5)

    if response1.status_code == 200 and response2.status_code == 200 and response3.status_code == 200:
        sentence = response1.json()['body'] + " " + response2.json()['body'] + " " + response3.json()['body']

        sentence_box.config(state="normal")
        sentence_box.delete("1.0", END)
        sentence_box.tag_remove("correct", "1.0", END)
        sentence_box.insert("1.0", sentence)
        sentence_box.tag_add("highlight", "1.0", "1.1")
        sentence_box.config(state="disabled")
    else:
        print("Failed to fetch data :(")

# check typing

letter_index = 0

def check_typing(event):
    global letter_index

    target_text = sentence_box.get("1.0", "end-1c")

    if letter_index >= len(target_text):
        return

    if not event.char:
        return

    target_letter = target_text[letter_index]

    sentence_box.config(state="normal")

    if event.char == target_letter:
        print(event.char, end="")
        letter_index += 1

        sentence_box.tag_remove("highlight", "1.0", END)

        sentence_box.tag_add(
            "correct",
            "1.0",
            f"1.0 + {letter_index} chars"
        )

        # Reset highlight to green
        sentence_box.tag_config("highlight", background="#A9DFBF")

        if letter_index < len(target_text):
            sentence_box.tag_add(
                "highlight",
                f"1.0 + {letter_index} chars",
                f"1.0 + {letter_index + 1} chars"
            )
        else:
            random_sentence()

    else:
        # Turn current character red
        sentence_box.tag_config("highlight", background="#C0392B")

        sentence_box.tag_remove("highlight", "1.0", END)

        sentence_box.tag_add(
            "highlight",
            f"1.0 + {letter_index} chars",
            f"1.0 + {letter_index + 1} chars"
        )

    sentence_box.config(state="disabled")




# check_typing() activation upon key press
root.bind("<Key>", check_typing)

# generate random sentence
random_sentence()

# keep window open
root.mainloop()