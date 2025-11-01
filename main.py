from tkinter import *

window = Tk()
window.config(padx=30, pady=30)
window.title("Converter")

converter_frame = Frame(window)
converter_frame.pack()

CONVERTERS = {
    "Miles/KM": {"unit_1": "Miles", "unit_2": "Km", "factor": 1.609},
    "Min/Milliseconds": {"unit_1": "Minutes", "unit_2": "Milliseconds", "factor": 60000},
}

def clear_frame():
    """Removes all widgets un converter frame"""
    for widget in converter_frame.winfo_children():
        widget.destroy()

def show_converter(name):
    clear_frame()
    config = CONVERTERS[name]

    def button_click():
        try:
            value = float(entry_box.get())
            result = value * config["factor"]
            result_display.config(text=f"{result:.2f}")
        except ValueError:
            result_display.config(text="Invalid")


    Label(converter_frame, text=config["unit_1"], font=("Arial", 18)).grid(column=3, row=1)
    entry_box = Entry(converter_frame, width=10)
    entry_box.grid(column=2, row=1)
    Label(converter_frame, text="is equal to: ", font=("Arial", 18)).grid(column=1, row=2)
    result_display = Label(converter_frame,text="0", font=("Arial", 18))
    result_display.grid(column=2, row=2)
    Button(converter_frame, text="Calculate", command=button_click).grid(column=2, row=3)
    Button(converter_frame, text="<- Back", command=show_menu).grid(column=2, row=4, pady=10)

def show_menu():
    """Show converters list"""
    clear_frame()
    Label(converter_frame, text="Choose a converter type:", font=("Arial", 18)).pack(pady=10)
    listbox = Listbox(converter_frame, height = len(CONVERTERS))
    for converter_nme in CONVERTERS.keys():
        listbox.insert(END, converter_nme)
    listbox.bind("<<ListboxSelect>>", lambda event: show_converter(listbox.get(listbox.curselection())))
    listbox.pack(pady=10)

show_menu()

window.mainloop()