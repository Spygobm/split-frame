import tkinter as tk

window = tk.Tk()
window.geometry("700x500")
window.title("frames")
frame1 = tk.Frame(window,bg = "green",borderwidth = 2,relief = "ridge")
frame1.pack(fill = tk.BOTH,expand = True)
frame2 = tk.Frame(window,bg = "pink",borderwidth = 2,relief = "sunken")
frame2.pack(fill = tk.BOTH,expand = True)
label1 = tk.Label(frame1,text = "This Is In Frame 1")
label1.pack()
label2 = tk.Label(frame2,text = "This Is In Frame 2")
label2.pack()

window.mainloop()