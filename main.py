import tkinter as tk
root=tk.Tk()
root.title("CALCULATOR")
root.geometry("1000x1000")
root.resizable(True,True)

display=tk.Entry(root,font=("Aerial",24),bd=10,relief=tk.RIDGE,justify="right")
display.insert(0,"0")
display.pack(fill="both",padx=10,pady=10)

buttons=[
    ["7","8","9","/"],
    ["4","5","6","+"],
    ["1","2","3","-"],
    ["0",".","=","*"],
]

btn_frame=tk.Frame(root)
btn_frame.pack(expand=True,fill="both")

for row in buttons:
    row_frame=tk.Frame(btn_frame)
    row_frame.pack(expand=True,fill="both")
    for btn_text in row:
        btn=tk.Button(
            row_frame,
            text=btn_text,
            font=("Aerial",18),
            bd=5,
            relief=tk.RAISED,
            width=5,
            height=5
        )
        btn.pack(side="left",expand=True,fill="both",padx=2,pady=2)

root.mainloop()
