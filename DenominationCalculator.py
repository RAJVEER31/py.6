from tkinter import *

root = Tk()
root.title("Denomination Calculator")
root.geometry("400x300")
root.configure(bg="aquamarine")
def calculate_denominations():
    try:
        amount = int(amount_entry.get())
        if amount < 0:
            label_result.config(text="Please enter a positive amount.")
            return
        denominations = [2000, 500, 200, 100, 50, 20, 10, 5, 2, 1]
        result = {}
        for denom in denominations:
            count = amount // denom
            if count > 0:
               
                result[denom] = count
                amount -= denom * count
        result_text = "Denominations:\n"
        for denom, count in result.items():
            result_text += f"{denom}: {count}\n"
        label_result.config(text=result_text)
    except ValueError:
        label_result.config(text="Invalid input. Please enter a numeric amount.")
        return
Label(root, text="Enter the amount:", font=("Helvetica", 16), bg= "teal", fg="white").pack(pady=10)
amount_entry = Entry(root, font=("Helvetica", 14))
amount_entry.pack(pady=10)
label_result = Label(root, text="", font=("Helvetica", 14), bg="aquamarine", fg="black")
label_result.pack(pady=10)
Text_button = Button(root, text="Calculate Denominations", command=calculate_denominations, font=("Helvetica", 14), bg="teal", fg="white")
Text_button.pack(pady=10)
root.mainloop()