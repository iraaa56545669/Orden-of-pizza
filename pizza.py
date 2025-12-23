import tkinter as tk
from tkinter import messagebox  #чтобы показывало сообщение об ошибке/просто с текстом
root=tk.Tk()
root.geometry("600x800")
root.title("Доставка пиццы")
root.config(bg="#b3e0e8")
#добавляем наполнение пиццы
razmers={"Большая":15,
         "Средняя":10,
         "Маленькая":5}
pizas={"Маргарита":150,
       "Четыре сыра": 170,
       "Пепперони": 140,
       "Гавайская": 160}
napitkis={"Фанта":25,
          "Кока-кола":30,
          "Яблочный сок":20,
          "Апельсиновый сок":20,
          "Спрайт":27}
dopolnenias={"Оливки":15,
             "Ананас":15,
             "Топпинг барбекю":18,
             "Сырные бортики":25,
             "Бортики с колбасой":30}

#создаем первую страницу
pg1=tk.Frame(root, bg="#b3e0e8")
pg1.pack(fill="both", expand=True)
tk.Label(pg1, text="Закажи пиццу!", font=("Georgia", 19, "bold"), bg="#b3e0e8").pack(pady=18)
tk.Label(pg1, text="Ваше имя:", font=("Arial",12), bg="#b3e0e8").pack(pady=5)
ima=tk.Entry(pg1, font=("Arial", 10), width=30)
ima.pack()
tk.Label(pg1, text="Адресс доставки:", font=("Arial",12), bg="#b3e0e8").pack(pady=7)
adres=tk.Entry(pg1, font=("Arial", 10), width=30)
adres.pack()

#Размеры пиццы
tk.Label(pg1, text="Выберите размер пиццы:", font=("Arial", 12, "bold"), bg="#b3e0e8").pack(anchor="w", padx=13, pady=9)
size=tk.StringVar(value="Средняя")
for razmer,cena in razmers.items():
    tk.Radiobutton(pg1, text=f"{razmer}: {cena} грн", variable=size, value=razmer, bg="#b3e0e8", font=("Arial", 12)).pack(anchor="w", padx=13, pady=4)
#Выбираем пиццу
tk.Label(pg1, text="Выберите пиццу:", font=("Arial", 12, "bold"), bg="#b3e0e8").pack(anchor="w", padx=13, pady=13)
tips=tk.StringVar(value="Пепперони")
for piza,cena in pizas.items():
    tk.Radiobutton(pg1, text=f"{piza}: {cena} грн", variable=tips, value=piza, bg="#b3e0e8", font=("Arial", 12)).pack(anchor="w", padx=13, pady=4)

#Переход на вторую страницу
def gopg2():
    if not ima.get() or not adres.get():
        messagebox.showwarning("Ошибка!", "Укажите свой адрес или имя")
        return
    pg1.pack_forget()
    pg2.pack(fill="both", expand=True)
tk.Button(pg1, text="Дальше->", font=("Arial", 10, "bold"), bg="white", fg="black", width=15, command=gopg2).pack(pady=30)

#Страница 2
pg2=tk.Frame(root, bg="#b3e0e8")
tk.Label(pg2, text="Дополни свою пиццу!😊", font=("Georgia", 19, "bold"), bg="#b3e0e8").pack(pady=18)
tk.Label(pg2, text="Выберите напитки:", font=("Arial", 12, "bold"), bg="#b3e0e8").pack(anchor="w", padx=13, pady=13)
bebida={}
for napitki,cena in napitkis.items():
    galochka=tk.IntVar()
    bebida[napitki]=galochka
    tk.Checkbutton(pg2, text=f"{napitki}: {cena} грн", font=("Arial", 12), variable=galochka, bg="#b3e0e8").pack(anchor="w", padx=13, pady=9)
tk.Label(pg2, text="Выбери начинки:", font=("Arial", 12, "bold"), bg="#b3e0e8").pack(anchor="w", padx=13, pady=13)
nachinki2={}
for dopolnenia,cena in dopolnenias.items():
    galochka=tk.IntVar()
    nachinki2[dopolnenia]=galochka
    tk.Checkbutton(pg2, text=f"{dopolnenia}: {cena} грн", font=("Arial", 12), variable=galochka, bg="#b3e0e8").pack(anchor="w", padx=13, pady=8)

#Считаем сумму
suma=tk.Label(pg2, text="Сумма:0", font=("Arial", 12, "bold"), bg="#b3e0e8")
suma.pack(pady=10)
def podshet():
    total=0
    total+=razmers[size.get()]
    total+=pizas[tips.get()]
    for napitki,cena in napitkis.items():
        if bebida[napitki].get():
            total+=cena
    for dopolnenia,cena in dopolnenias.items():
        if nachinki2[dopolnenia].get():
            total+=cena
    suma.config(text=f"suma: {total} грн")
tk.Button(pg2, text="Подсчет суммы", font=("Arial", 12), bg="#b3e0e8", fg="black", command=podshet).pack(pady=10)
root.mainloop()
