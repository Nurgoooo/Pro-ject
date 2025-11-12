#kitaphanalar
import customtkinter as ctk
from tkinter import messagebox
from PIL import Image

# сұрақтар мен жауаптар
questions = [
  {
    "question": "Python тілінде айнымалыны қалай жариялайды?",
    "options": ["int x;", "var x;", "x = 5", "let x = 5"],
    "answer": "x = 5"
  },
  {
    "question": "Төмендегі қайсысы цикл болып табылады?",
    "options": ["if", "while", "print", "def"],
    "answer": "while"
  },
  {
    "question": "Python тілінде тізім (list) қалай жазылады?",
    "options": ["(1, 2, 3)", "[1, 2, 3]", "{1, 2, 3}", "<1, 2, 3>"],
    "answer": "[1, 2, 3]"
  },
  {
    "question": "Python тілінде функцияны қалай анықтаймыз?",
    "options": ["func myFunc()", "function myFunc()", "def myFunc():", "create myFunc()"],
    "answer": "def myFunc():"
  },
  {
    "question": "Python тілінде комментарий қалай жазылады?",
    "options": ["// комментарий", "<!-- комментарий -->", "# комментарий", "/* комментарий */"],
    "answer": "# комментарий"
  },
  {
    "question": "len() функциясы не үшін қолданылады?",
    "options": ["Сандарды қосу үшін", "Тізім немесе жолдың ұзындығын білу үшін", "Мәтінді баспаға шығару үшін", "Айнымалы жариялау үшін"],
    "answer": "Тізім немесе жолдың ұзындығын білу үшін"
  },
  {
    "question": "Төмендегі қайсысы деректер типі емес?",
    "options": ["int", "float", "string", "cycle"],
    "answer": "cycle"
  },
  {
    "question": "Python тілінде шартты оператор қалай жазылады?",
    "options": ["if (x > 5) {}", "if x > 5:", "if x > 5 then", "when x > 5:"],
    "answer": "if x > 5:"
  },
  {
    "question": "print() функциясы не істейді?",
    "options": ["Айнымалыны өшіреді", "Мәтінді консольге шығарады", "Файл жасайды", "Кодты тоқтатады"],
    "answer": "Мәтінді консольге шығарады"
  },
  {
    "question": "Python тілінде жол (string) қалай белгіленеді?",
    "options": ["'Hello'", "Hello", "(Hello)", "<Hello>"],
    "answer": "'Hello'"
  },
  {
    "question": "for циклі қай кезде қолданылады?",
    "options": ["Тек шарт шын болса", "Белгілі бір тізіммен жұмыс істегенде", "Функция жазғанда", "Айнымалы енгізгенде"],
    "answer": "Белгілі бір тізіммен жұмыс істегенде"
  },
  {
    "question": "Python тілінде True және False не болып табылады?",
    "options": ["Сандар", "Мәтіндер", "Логикалық мәндер", "Айнымалылар"],
    "answer": "Логикалық мәндер"
  },
  {
    "question": "input() функциясы не үшін керек?",
    "options": ["Файл ашу үшін", "Пайдаланушыдан мән алу үшін", "Экранды тазалау үшін", "Кодты тоқтату үшін"],
    "answer": "Пайдаланушыдан мән алу үшін"
  },
  {
    "question": "Python тілінде қате (error) пайда болғанда не болады?",
    "options": ["Код тоқтайды", "Код жалғасады", "Код автоматты түрде түзетіледі", "Компьютер өшеді"],
    "answer": "Код тоқтайды"
  },
  {
    "question": "Төмендегінің қайсысы Python кітапханасы?",
    "options": ["numpy", "react", "html5", "php"],
    "answer": "numpy"
  }
]

#логин
kupyasoz = "1234"

def bastau_login():
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")

    app = ctk.CTk()
    app.title("Тестiлеушi программа")
    app.geometry("650x650")

    top_frame = ctk.CTkFrame(app, height=90, fg_color="white", corner_radius=10)
    top_frame.pack(fill="x", padx=10, pady=10)

    title_label = ctk.CTkLabel(
        top_frame,
        text="Тестілеуші программа",
        font=("Arial", 22, "bold"),
        text_color="darkblue"
    )
    title_label.place(relx=0.5, rely=0.5, anchor="center")

    logo_path = r"C:\Users\Asus\Desktop\Workspace\Nurait things\Python 3.13\py313\nur\projectbay\unnamed.png"
    logo_image = ctk.CTkImage(
        light_image=Image.open(logo_path),
        dark_image=Image.open(logo_path),
        size=(60, 60)
    )
    logo_label = ctk.CTkLabel(top_frame, image=logo_image, text="")
    logo_label.place(relx=0.93, rely=0.5, anchor="center")

    frame = ctk.CTkFrame(app, width=400, height=300, corner_radius=20, fg_color="#ffffff")
    frame.pack(pady=60)
    frame.pack_propagate(False)

    name_entry = ctk.CTkEntry(frame, placeholder_text="Аты жөні", width=280, height=40, font=("Arial", 16))
    name_entry.pack(pady=30)

    password_entry = ctk.CTkEntry(frame, placeholder_text="Паролі", show="*", width=280, height=40, font=("Arial", 16))
    password_entry.pack(pady=1)

    def check_login():
        username = name_entry.get().strip()
        password = password_entry.get().strip()
        if password == kupyasoz and username != "":
            messagebox.showinfo("Қош келдіңіз!", f"{username}, сәтті кірдіңіз!")
            app.destroy()
            open_test_window(username)
        else:
            messagebox.showerror("Қате", "Пароль немесе есім дұрыс емес!")

    bastau_button = ctk.CTkButton(
        frame,
        text="Бастау",
        command=check_login,
        width=180,
        height=50,
        fg_color="deepskyblue",
        hover_color="#b30000",
        font=("Arial", 18, "bold")
    )
    bastau_button.pack(pady=20)

    app.mainloop()

#test

def open_test_window(username):
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")
    
    app = ctk.CTk()
    app.title("Тестiлеушi программа")
    app.geometry("650x650")

    # Панель
    top_frame = ctk.CTkFrame(app, height=80, fg_color="white", corner_radius=10)
    top_frame.pack(fill="x", padx=10, pady=10)

    title_label = ctk.CTkLabel(
        top_frame,
        text=f"Тестілеуші программа ",
        font=("Arial", 22, "bold"),
        text_color="darkblue"
    )
    title_label.place(relx=0.5, rely=0.5, anchor="center")

    logo_path = r"C:\Users\Asus\Desktop\Workspace\Nurait things\Python 3.13\py313\nur\projectbay\unnamed.png"
    logo_image = ctk.CTkImage(
        light_image=Image.open(logo_path),
        dark_image=Image.open(logo_path),
        size=(60, 60)
    )
    logo_label = ctk.CTkLabel(top_frame, image=logo_image, text="")
    logo_label.place(relx=0.93, rely=0.5, anchor="center")

    # Негізгі фрейм
    main_frame = ctk.CTkFrame(app)
    main_frame.pack(expand=False, fill="both", pady=30)

    
    kazirgi_index = 0
    ball = 0

    question_label = ctk.CTkLabel(main_frame, text="", font=("Arial", 22, "bold"), wraplength=500)
    question_label.pack(pady=10)

    selected_option = ctk.StringVar(value="")
    option_buttons = []

    def create_option_block(parent, text, value):
        frame = ctk.CTkFrame(parent, corner_radius=12, fg_color="#f1f3f6")
        frame.pack(fill="x", pady=6, padx=30)

        radio = ctk.CTkRadioButton(frame, variable=selected_option, value=value, text="")
        radio.pack(side="left", padx=12, pady=12)

        label = ctk.CTkLabel(frame, text=text, font=("Arial", 18), wraplength=420, justify="left")
        label.pack(side="left", fill="x", padx=5)

        return radio

    for i in range(4):
        radio = create_option_block(main_frame, "", f"opt{i}")
        option_buttons.append(radio)

    def show_question(index):
        selected_option.set("")
        q = questions[index]
        question_label.configure(text=q["question"])
        for i, opt in enumerate(q["options"]):
            option_buttons[i].configure(text=opt)

    def next_question():
        nonlocal kazirgi_index, ball
        if selected_option.get() == "":
            messagebox.showwarning("Ескерту", "Алдымен жауап таңдаңыз!")
            return

        selected = selected_option.get()
        chosen_text = option_buttons[int(selected[-1])].cget("text")

        if chosen_text == questions[kazirgi_index]["answer"]:
            ball += 1

        kazirgi_index += 1

        if kazirgi_index < len(questions):
            show_question(kazirgi_index)
        else:
            app.destroy()
            result_window(username, ball, len(questions))

    next_btn = ctk.CTkButton(main_frame, text="Келесі", font=("Arial", 18, "bold"), command=next_question)
    next_btn.pack(pady=20)

    show_question(0)
    app.mainloop()


#нәтиже

def result_window(username, ball, total):
    procent = round(ball / total * 100, 1)

    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")

    app = ctk.CTk()
    app.title("Тестiлеушi программа")
    app.geometry("650x650")

    # Панель
    top_frame = ctk.CTkFrame(app, height=80, fg_color="white", corner_radius=10)
    top_frame.pack(fill="x", padx=10, pady=10)


    # логотип
    logo_path = r"C:\Users\Asus\Desktop\Workspace\Nurait things\Python 3.13\py313\nur\projectbay\unnamed.png"
    logo_image = ctk.CTkImage(
        light_image=Image.open(logo_path),
        dark_image=Image.open(logo_path),
        size=(60, 60)
    )
    logo_label = ctk.CTkLabel(top_frame, image=logo_image, text="")
    logo_label.place(relx=0.93, rely=0.5, anchor="center")

    title_label = ctk.CTkLabel(
        top_frame,
        text="Тестілеуші программа",
        font=("Arial", 22, "bold"),
        text_color="darkblue"
    )
    title_label.place(relx=0.5, rely=0.5, anchor="center")

    #Нәтиже 
    frame = ctk.CTkFrame(app, width=400, height=300, corner_radius=20, fg_color="#ffffff")
    frame.pack(pady=60)
    frame.pack_propagate(False)

    user_label = ctk.CTkLabel(frame, text=f"Аты-жөні: {username}", font=("Arial", 18))
    user_label.pack(pady=(60, 10))

    score_label = ctk.CTkLabel(frame, text=f"Жиналған Балл: {ball}/{total}", font=("Arial", 18))
    score_label.pack(pady=10)

    percent_label = ctk.CTkLabel(frame, text=f"Пайызбен: {procent}%", font=("Arial", 24, "bold"), text_color="green")
    percent_label.pack(pady=10)

    ok_button = ctk.CTkButton(frame, text="OK", width=100, command=app.destroy)
    ok_button.pack(pady=(30, 0))

    app.mainloop()

if __name__ == "__main__":
    bastau_login()
