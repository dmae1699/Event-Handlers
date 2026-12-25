import tkinter as tk
window=tk.Tk()
def clickme():
    print("welcome santa")
window.geometry("300x300")
window.title("Button experiment")
btn=tk.Button(window,text="Hello",command=clickme)
btn.pack()
window.mainloop()