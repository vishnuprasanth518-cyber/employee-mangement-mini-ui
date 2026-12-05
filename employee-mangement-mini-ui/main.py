import tkinter as tk

root = tk.Tk()
root.title("my first application")
root.geometry("800x500")

hello_label = tk.Label(root, text="hellooooooo", font=("arial", 20))
hello_label.pack(pady=50)

def say_hello():
    #print("button clicked")
     hello_label.config(text="welcome to EMPLOYEE MANAGEMENT SYSTEM")
hello_button=tk.Button(root, text="Click Me", command=say_hello)
hello_button.pack()

root.mainloop()