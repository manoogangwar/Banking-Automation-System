from tkinter import *
from tkintertable import TableCanvas, TableModel

root = Tk()
root.geometry("600x400")
root.title("Tkinter Table Example")

# Frame jisme table aayega
frame = Frame(root)
frame.pack(fill=BOTH, expand=1)

# Table ke liye model (data structure)
model = TableModel()

# Sample data insert karte hain
model.importDict({
    '1': {'Name': 'Munendra', 'Age': 25, 'City': 'Delhi'},
    '2': {'Name': 'Amit', 'Age': 23, 'City': 'Bareilly'},
    '3': {'Name': 'Riya', 'Age': 27, 'City': 'Noida'}
})

# Table canvas (UI part)
table = TableCanvas(frame, model=model, editable=True)
table.show()

root.mainloop()
