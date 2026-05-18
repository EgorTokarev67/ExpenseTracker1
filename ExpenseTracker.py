from tkinter import *
import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"

expenses = []

def load_data():
    global expenses
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                expenses = json.load(f)
        except:
            expenses = []


def save_data():
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=4, ensure_ascii=False)


def update_listbox():
    """Обновляет список в интерфейсе с учётом текущих фильтров"""
    lb.delete(0, END)

    cat_filter = filter_cat_var.get()
    date_from = filter_date_from.get().strip()
    date_to = filter_date_to.get().strip()

    filtered = []
    for exp in expenses:

        if cat_filter != "Все" and exp["category"] != cat_filter:
            continue

        if date_from and exp["date"] < date_from:
            continue

        if date_to and exp["date"] > date_to:
            continue
        filtered.append(exp)

    for exp in filtered:
        item = f"{exp['date']} | {exp['category']:12} | {exp['amount']:>8.2f} руб."
        lb.insert(END, item)

    res_filter.config(text=f"Показано записей: {len(filtered)}", fg="blue")


def add_expense():
    global expenses
    amount_str = amount_entry.get().strip()
    category = category_var.get()
    date_str = date_entry.get().strip()

    try:
        amount = float(amount_str)
        if amount <= 0:
            res.config(text="Ошибка: сумма должна быть положительным числом!", fg="red")
            return
    except ValueError:
        res.config(text="Ошибка: сумма должна быть числом!", fg="red")
        return

    if not category or category == "Выберите категорию":
        res.config(text="Ошибка: выберите категорию!", fg="red")
        return

    try:
        datetime.strptime(date_str, "%Y-%m-%d")
    except:
        res.config(text="Ошибка: дата должна быть в формате ГГГГ-ММ-ДД (например, 2026-05-16)", fg="red")
        return

    expenses.append({
        "date": date_str,
        "category": category,
        "amount": amount
    })
    save_data()
    update_listbox()

    amount_entry.delete(0, END)
    category_var.set("Выберите категорию")
    date_entry.delete(0, END)

    res.config(text="Расход добавлен!", fg="green")

def calculate_sum():
    date_from = sum_from_entry.get().strip()
    date_to = sum_to_entry.get().strip()

    if not date_from or not date_to:
        res_sum.config(text="Укажите обе даты!", fg="red")
        return

    total = 0.0
    count = 0
    for exp in expenses:
        if exp["date"] >= date_from and exp["date"] <= date_to:
            total += exp["amount"]
            count += 1

    res_sum.config(text=f"Сумма за период: {total:.2f} руб. (записей: {count})", fg="green")

def reset_filters():
    filter_cat_var.set("Все")
    filter_date_from.delete(0, END)
    filter_date_to.delete(0, END)
    update_listbox()

window = Tk()
window.title("Expense Tracker / Трекер расходов")
window.geometry("1200x700")
window.configure(bg="#f0f0f0")

load_data()

Label(text="Expense Tracker", font="Arial 24 bold", bg="#f0f0f0", fg="#333333").place(x=450, y=20)

Label(text="Сумма (руб):", font="Arial 14", bg="#f0f0f0").place(x=50, y=100)
amount_entry = Entry(font="Arial 14", width=20, bg="white", relief="solid")
amount_entry.place(x=50, y=130)

Label(text="Категория:", font="Arial 14", bg="#f0f0f0").place(x=50, y=180)
categories = ["Еда", "Транспорт", "Развлечения", "Жильё", "Здоровье", "Прочее"]
category_var = StringVar(value="Выберите категорию")
category_menu = OptionMenu(window, category_var, *categories)
category_menu.config(font="Arial 12", width=18)
category_menu.place(x=50, y=210)

Label(text="Дата (ГГГГ-ММ-ДД):", font="Arial 14", bg="#f0f0f0").place(x=50, y=260)
date_entry = Entry(font="Arial 14", width=20, bg="white", relief="solid")
date_entry.place(x=50, y=290)

Button(text="Добавить расход", font="Arial 14", command=add_expense, bg="#4CAF50",
       fg="white", padx=10, pady=5).place(x=50, y=350)

res = Label(font="Arial 10", text="", bg="#f0f0f0")
res.place(x=50, y=410)

Label(text="Фильтр по категории:", font="Arial 14 bold", bg="#f0f0f0").place(x=50, y=470)
filter_cat_var = StringVar(value="Все")
filter_cat_menu = OptionMenu(window, filter_cat_var, "Все", *categories)
filter_cat_menu.config(font="Arial 12", width=18)
filter_cat_menu.place(x=50, y=500)

Label(text="Дата от:", font="Arial 12", bg="#f0f0f0").place(x=280, y=475)
filter_date_from = Entry(font="Arial 12", width=12, bg="white", relief="solid")
filter_date_from.place(x=280, y=500)

Label(text="Дата до:", font="Arial 12", bg="#f0f0f0").place(x=400, y=475)
filter_date_to = Entry(font="Arial 12", width=12, bg="white", relief="solid")
filter_date_to.place(x=400, y=500)

Button(text="Применить фильтр", font="Arial 12", command=update_listbox, bg="#2196F3", fg="white", width=14).place(
    x=520, y=495)
Button(text="Сбросить фильтр", font="Arial 12", command=reset_filters, bg="#FF9800", fg="white", width=14).place(x=650,
                                                                                                                 y=495)

res_filter = Label(font="Arial 10", text="", bg="#f0f0f0")
res_filter.place(x=50, y=545)

lb = Listbox(font="Arial 12", width=80, height=22, bg="white", relief="solid", selectbackground="#4CAF50")
lb.place(x=350, y=80)

Label(text="Подсчёт суммы за период:", font="Arial 14 bold", bg="#f0f0f0").place(x=50, y=600)
Label(text="Дата от (ГГГГ-ММ-ДД):", font="Arial 12", bg="#f0f0f0").place(x=50, y=635)
sum_from_entry = Entry(font="Arial 12", width=12, bg="white", relief="solid")
sum_from_entry.place(x=210, y=635)

Label(text="Дата до (ГГГГ-ММ-ДД):", font="Arial 12", bg="#f0f0f0").place(x=340, y=635)
sum_to_entry = Entry(font="Arial 12", width=12, bg="white", relief="solid")
sum_to_entry.place(x=490, y=635)

Button(text="Подсчитать сумму", font="Arial 12", command=calculate_sum, bg="#9C27B0", fg="white").place(x=630, y=630)

res_sum = Label(font="Arial 11", text="", bg="#f0f0f0")
res_sum.place(x=50, y=670)

update_listbox()

window.mainloop()



v