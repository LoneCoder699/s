import tkinter as tk

app = tk.Tk()
app.title("Emoji Color Selector")
app.geometry("400x300")
app.config(bg="black")

selected_color = "yellow"
selected_emoji = "😀"

display_label = tk.Label(app,text=selected_emoji,font=("Segoe UI Emoji",60),fg=selected_color,bg = "black")

display_label.pack(pady=20)

def choose_color(color):
    global selected_color
    selected_color = color
    display_label.config(fg=selected_color)

def choose_emoji(emoji):
    global selected_emoji
    selected_emoji = emoji
    display_label.config(text = selected_emoji)

tk.Label(app,text="Choose The Color",bg="black",fg="white",font=("Arial",14)).pack()
color_frame = tk.Frame(app,bg="black")
color_frame.pack(pady=5)
tk.Button(color_frame,text="red",bg="red",fg="white",command=lambda:choose_color("red")).pack(side="left",padx = 5)
tk.Button(color_frame,text="blue",bg="blue",fg="white",command=lambda:choose_color("blue")).pack(side="left",padx = 5)
tk.Button(color_frame,text="green",bg="green",fg="white",command=lambda:choose_color("green")).pack(side="left",padx = 5)
tk.Label(app,text = "Choose an Emoji",bg="black",fg="white",font = ("Arial",14)).pack(pady=5)
emoji_frame = tk.Frame(app,bg="black")
emoji_frame.pack(pady=5)
tk.Button(emoji_frame,text = "🤪",font=("Segoe UI Emoji",20),command=lambda:choose_emoji("🤪")).pack(padx=5,side = "left")
tk.Button(emoji_frame,text = "😂",font=("Segoe UI Emoji",20),command=lambda:choose_emoji("😂")).pack(padx=5,side = "left")
tk.Button(emoji_frame,text = "😡",font=("Segoe UI Emoji",20),command=lambda:choose_emoji("😡")).pack(padx=5,side = "left")

app.mainloop()