import tkinter


window = tkinter.Tk()
window.title("Mile to Km Converter")
window.minsize(300, 100)
window.config(padx=20, pady=20)

def convert():
    mile = entry.get()
    mile_int = int(mile)
    kilo = mile_int * 1.609
    rounded_kilo = round(kilo, 2)
    result.config(text=f"{rounded_kilo}")


equal = tkinter.Label(text="equal to")
equal.grid(column=0, row=1)





entry = tkinter.Entry(width=10)
entry.grid(column=1, row=0)

miles = tkinter.Label(text="Miles")
miles.grid(column=2, row=0)

result = tkinter.Label(text="0")
result.grid(column=1, row=1)

calculate = tkinter.Button(text="Calculate", command=convert)
calculate.grid(column=1, row=2)

km = tkinter.Label(text="Km")
km.grid(column=2, row=1)










window.mainloop()