import tkinter as tk
import random as rnd
import traceback
from PIL import Image, ImageTk
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

Startwindow = tk.Tk()
Startwindow.geometry("1200x720")
Startwindow.title("Game")
Startwindow.resizable(False, False)


startbg_image = Image.open("startbg.png")
startbg_image = startbg_image.resize((1200, 720), Image.LANCZOS)
startbg_image = ImageTk.PhotoImage(startbg_image)

#
batat_image = Image.open("batat.png").resize((100, 100), Image.LANCZOS)
batat_image = ImageTk.PhotoImage(batat_image)

berries_image = Image.open("berries.png").resize((100, 100), Image.LANCZOS)
berries_image = ImageTk.PhotoImage(berries_image)

candycane_image = Image.open("candycane.png").resize((100, 100), Image.LANCZOS)
candycane_image = ImageTk.PhotoImage(candycane_image)

dragon_image = Image.open("dragon.png").resize((100, 100), Image.LANCZOS)
dragon_image = ImageTk.PhotoImage(dragon_image)

ear_image = Image.open("ear.png").resize((100, 100), Image.LANCZOS)
ear_image = ImageTk.PhotoImage(ear_image)

krapiva_image = Image.open("krapiva.png").resize((100, 100), Image.LANCZOS)
krapiva_image = ImageTk.PhotoImage(krapiva_image)

mint_image = Image.open("mint.png").resize((100, 100), Image.LANCZOS)
mint_image = ImageTk.PhotoImage(mint_image)

mushroom_image = Image.open("mushroom.png").resize((100, 100), Image.LANCZOS)
mushroom_image = ImageTk.PhotoImage(mushroom_image)

penguin_image = Image.open("penguin.png").resize((100, 100), Image.LANCZOS)
penguin_image = ImageTk.PhotoImage(penguin_image)

podsnechnik_image = Image.open("podsnechnik.png").resize((100, 100), Image.LANCZOS)
podsnechnik_image = ImageTk.PhotoImage(podsnechnik_image)

romashka_image = Image.open("romashka.png").resize((100, 100), Image.LANCZOS)
romashka_image = ImageTk.PhotoImage(romashka_image)

unicorn_image = Image.open("unicorn.png").resize((100, 100), Image.LANCZOS)
unicorn_image = ImageTk.PhotoImage(unicorn_image)

venus_image = Image.open("venus.png").resize((100, 100), Image.LANCZOS)
venus_image = ImageTk.PhotoImage(venus_image)

whiterose_image = Image.open("whiterose.png").resize((100, 100), Image.LANCZOS)
whiterose_image = ImageTk.PhotoImage(whiterose_image)

wings_image = Image.open("wings.png").resize((100, 100), Image.LANCZOS)
wings_image = ImageTk.PhotoImage(wings_image)

potion_image = Image.open("potion.png").resize((140, 140), Image.LANCZOS)
potion_image = ImageTk.PhotoImage(potion_image)

potion1_image = Image.open("potion1.png").resize((140, 140), Image.LANCZOS)
potion1_image = ImageTk.PhotoImage(potion1_image)

potion3_image = Image.open("potion3.png").resize((140, 140), Image.LANCZOS)
potion3_image = ImageTk.PhotoImage(potion3_image)

potion4_image = Image.open("potion4.png").resize((140, 140), Image.LANCZOS)
potion4_image = ImageTk.PhotoImage(potion4_image)

potion5_image = Image.open("potion5.png").resize((140, 140), Image.LANCZOS)
potion5_image = ImageTk.PhotoImage(potion5_image)

potion6_image = Image.open("potion6.png").resize((140, 140), Image.LANCZOS)
potion6_image = ImageTk.PhotoImage(potion6_image)



char1x_image = Image.open("char1x.png").resize((200, 200), Image.LANCZOS)
char1x_image = ImageTk.PhotoImage(char1x_image)

charArtful_image = Image.open("charArtful.png").resize((200, 200), Image.LANCZOS)
charArtful_image = ImageTk.PhotoImage(charArtful_image)

charAzure_image = Image.open("charAzure.png").resize((200, 200), Image.LANCZOS)
charAzure_image = ImageTk.PhotoImage(charAzure_image)

charCalypso_image = Image.open("charCalypso.png").resize((200, 200), Image.LANCZOS)
charCalypso_image = ImageTk.PhotoImage(charCalypso_image)

charFolly_image = Image.open("charFolly.png").resize((200, 200), Image.LANCZOS)
charFolly_image = ImageTk.PhotoImage(charFolly_image)

charGriefer_image = Image.open("charGriefer.png").resize((200, 200), Image.LANCZOS)
charGriefer_image = ImageTk.PhotoImage(charGriefer_image)

charGrillby_image = Image.open("charGrillby.png").resize((200, 200), Image.LANCZOS)
charGrillby_image = ImageTk.PhotoImage(charGrillby_image)

charHoncho_image = Image.open("charHoncho.png").resize((200, 200), Image.LANCZOS)
charHoncho_image = ImageTk.PhotoImage(charHoncho_image)

charKing_image = Image.open("charKing.png").resize((200, 200), Image.LANCZOS)
charKing_image = ImageTk.PhotoImage(charKing_image)

charNosferatu_image = Image.open("charNosferatu.png").resize((200, 200), Image.LANCZOS)
charNosferatu_image = ImageTk.PhotoImage(charNosferatu_image)

charPest_image = Image.open("charPest.png").resize((200, 200), Image.LANCZOS)
charPest_image = ImageTk.PhotoImage(charPest_image)

charPressure_image = Image.open("charPressure.png").resize((200, 200), Image.LANCZOS)
charPressure_image = ImageTk.PhotoImage(charPressure_image)

charTeamon_image = Image.open("charTeamon.png").resize((200, 200), Image.LANCZOS)
charTeamon_image = ImageTk.PhotoImage(charTeamon_image)

charElliot_image = Image.open("charElliot.png").resize((200, 200), Image.LANCZOS)
charElliot_image = ImageTk.PhotoImage(charElliot_image)

victoryending_image = Image.open("victoryending.png").resize((1200, 720), Image.LANCZOS)
victoryending_image = ImageTk.PhotoImage(victoryending_image)

fail1_image = Image.open("fail1.png").resize((1200, 720), Image.LANCZOS)
fail1_image = ImageTk.PhotoImage(fail1_image)

fail2_image = Image.open("fail2.png").resize((1200, 720), Image.LANCZOS)
fail2_image = ImageTk.PhotoImage(fail2_image)

failedpotion_image = Image.open("failedpotion.png").resize((140, 140), Image.LANCZOS)
failedpotion_image = ImageTk.PhotoImage(failedpotion_image)







location_window = tk.Frame(Startwindow)
location_window.place(relwidth=1, relheight=0.85)

potion_window = tk.Frame(Startwindow)
potion_window.place(relwidth=1, relheight=0.85)

orders_window = tk.Frame(Startwindow)
orders_window.place(relwidth=1, relheight=0.85)

fail1_window = tk.Frame(Startwindow)
fail1_window.place(relwidth=1, relheight=1)

fail2_window = tk.Frame(Startwindow)
fail2_window.place(relwidth=1, relheight=1)

victory_window = tk.Frame(Startwindow)
victory_window.place(relwidth=1, relheight=1)



POTION_BG_W = 1200
POTION_BG_H = int(720 * 0.85)   # 612

potionsbg_pil = Image.open("potionbg.png").resize((POTION_BG_W, POTION_BG_H), Image.LANCZOS)
potionsbg_image = ImageTk.PhotoImage(potionsbg_pil)

potions_bg_label = tk.Label(potion_window, image=potionsbg_image, bd=0)
potions_bg_label.image = potionsbg_image
potions_bg_label.place(x=0, y=0, relwidth=1, relheight=1)


main_window = tk.Frame(Startwindow)
main_window.place(relwidth=1, relheight=1)

canvas = tk.Canvas(main_window, width=1200, height=720, highlightthickness=0)
canvas.place(x=0, y=0, relwidth=1, relheight=1)
canvas.create_image(0, 0, image=startbg_image, anchor="nw")
canvas.image = startbg_image


startbutton_image = Image.open("startbutton.png")
startbutton_image = startbutton_image.resize((500, 260), Image.LANCZOS)
startbutton_image = ImageTk.PhotoImage(startbutton_image)

button_start = tk.Button(main_window, text="Старт",
                         command=lambda: open_location_window(),
                         bd=0, image=startbutton_image, highlightthickness=0)
button_start.image = startbutton_image
button_start.place(relx=0.5, rely=0.5, anchor="center")



items_info_window = tk.Frame(potion_window)
items_info_window.place(relwidth=1, relheight=1)
items_info_window.place_forget()

items_info_window_1 = tk.Frame(items_info_window)
items_info_window_1.place(relwidth=0.5, relheight=1)

items_info_window_2 = tk.Frame(items_info_window)
items_info_window_2.place(relwidth=0.5, relheight=1, relx=0.5)

items_bg_1 = tk.Label(items_info_window_1, image=potionsbg_image, bd=0)
items_bg_1.image = potionsbg_image
items_bg_1.place(x=0, y=0, relwidth=1, relheight=1)

items_bg_2 = tk.Label(items_info_window_2, image=potionsbg_image, bd=0)
items_bg_2.image = potionsbg_image
items_bg_2.place(x=0, y=0, relwidth=1, relheight=1)



order1 = tk.Frame(orders_window)
order1.place(relwidth=0.333, relheight=1)

order2 = tk.Frame(orders_window)
order2.place(relwidth=0.334, relheight=1, relx=0.333)

order3 = tk.Frame(orders_window)
order3.place(relwidth=0.333, relheight=1, relx=0.667)



menu_window = tk.Frame(Startwindow, bg="#623727")



money = tk.Label(Startwindow, text="$150", bg="#623727", fg="#FFB200",
                 borderwidth=12, font=("Sans", 20, "bold"))
money.place(relx=0.98, rely=0.06, anchor="ne")
money.place_forget()


def show_money():
    money.place(relx=0.98, rely=0.06, anchor="ne")
    money.lift()

def hide_money():
    money.place_forget()



def show_menu():
    menu_window.place(relwidth=1, relheight=0.15, rely=0.85)
    menu_window.tkraise()
    show_money()

def hide_menu():
    menu_window.place_forget()

def open_potion_window():
    potion_window.tkraise()
    show_menu()
    show_money()

def open_orders_window():
    orders_window.tkraise()
    show_menu()
    show_money()

def open_location_window():
    location_window.tkraise()
    show_menu()
    show_money()

def open_main_window():
    main_window.tkraise()
    hide_menu()
    hide_money()

def open_items_info_window():
    refresh_inventory()
    items_info_window.place(relwidth=1, relheight=1)
    items_info_window.tkraise()
    show_money()

def close_items_info_window():
    items_info_window.place_forget()
    show_money()



buttonlocations_image = Image.open("buttonlocations.png").resize((350, 90), Image.LANCZOS)
buttonlocations_image = ImageTk.PhotoImage(buttonlocations_image)

buttonpotions_image = Image.open("buttonpotions.png").resize((350, 90), Image.LANCZOS)
buttonpotions_image = ImageTk.PhotoImage(buttonpotions_image)

buttonorders_image = Image.open("buttonorders.png").resize((350, 90), Image.LANCZOS)
buttonorders_image = ImageTk.PhotoImage(buttonorders_image)

button_locations = tk.Button(menu_window, command=open_location_window,
                             image=buttonlocations_image,
                             bd=0, highlightthickness=0)
button_locations.image = buttonlocations_image
button_locations.pack(padx=10, pady=10, expand=1, side='left')

button_potion = tk.Button(menu_window, command=open_potion_window,
                          image=buttonpotions_image,
                          bd=0, highlightthickness=0)
button_potion.image = buttonpotions_image
button_potion.pack(padx=10, pady=10, expand=1, side='left')

button_orders = tk.Button(menu_window, command=open_orders_window,
                          image=buttonorders_image,
                          bd=0, highlightthickness=0)
button_orders.image = buttonorders_image
button_orders.pack(padx=10, pady=10, expand=1, side='left')



FRAME_W = 400
FRAME_H = int(720 * 0.85)

def load_cover(path, w, h):
    img = Image.open(path)
    img = img.convert("RGB")
    ratio = max(w / img.width, h / img.height)
    new_size = (int(img.width * ratio + 0.5), int(img.height * ratio + 0.5))
    img = img.resize(new_size, Image.LANCZOS)
    left = (img.width - w) // 2
    top = (img.height - h) // 2
    img = img.crop((left, top, left + w, top + h))
    return ImageTk.PhotoImage(img)

location_window_plains = tk.Frame(location_window)
location_window_plains.place(relx=0.0, relwidth=0.333, relheight=1)

location_window_forest = tk.Frame(location_window)
location_window_forest.place(relx=0.333, relwidth=0.334, relheight=1)

location_window_snow = tk.Frame(location_window)
location_window_snow.place(relx=0.667, relwidth=0.333, relheight=1)

forest_image = load_cover("forest.png", FRAME_W, FRAME_H)
snow_image   = load_cover("snow.png",   FRAME_W, FRAME_H)
plains_image = load_cover("plains.png", FRAME_W, FRAME_H)

def fill_frame(frame, photo):
    lbl = tk.Label(frame, image=photo, bd=0)
    lbl.image = photo
    lbl.pack(fill="both", expand=True)

fill_frame(location_window_plains, plains_image)
fill_frame(location_window_forest, forest_image)
fill_frame(location_window_snow,   snow_image)



plainsgobutton_image = Image.open("plainsgobutton.png").resize((300, 110), Image.LANCZOS)
plainsgobutton_image = ImageTk.PhotoImage(plainsgobutton_image)

forestgobutton_image = Image.open("forestgobutton.png").resize((300, 110), Image.LANCZOS)
forestgobutton_image = ImageTk.PhotoImage(forestgobutton_image)

snowgobutton_image = Image.open("snowgobutton.png").resize((300, 110), Image.LANCZOS)
snowgobutton_image = ImageTk.PhotoImage(snowgobutton_image)

go_plains_button = tk.Button(location_window_plains,
                             image=plainsgobutton_image,
                             bd=0, highlightthickness=0)
go_plains_button.image = plainsgobutton_image
go_plains_button.place(relx=0.5, rely=0.78, anchor="center")

go_forest_button = tk.Button(location_window_forest,
                             image=forestgobutton_image,
                             bd=0, highlightthickness=0)
go_forest_button.image = forestgobutton_image
go_forest_button.place(relx=0.5, rely=0.78, anchor="center")

go_snow_button = tk.Button(location_window_snow,
                           image=snowgobutton_image,
                           bd=0, highlightthickness=0)
go_snow_button.image = snowgobutton_image
go_snow_button.place(relx=0.5, rely=0.78, anchor="center")



plains_price = tk.Label(location_window_plains, text="$15",
                        font=("Sans", 18, "bold"),
                        bg="#623727", fg="#FFB200", borderwidth=8)
plains_price.place(relx=0.5, rely=0.92, anchor="center")

forest_price = tk.Label(location_window_forest, text="$20",
                        font=("Sans", 18, "bold"),
                        bg="#623727", fg="#FFB200", borderwidth=8)
forest_price.place(relx=0.5, rely=0.92, anchor="center")

snow_price = tk.Label(location_window_snow, text="$30",
                      font=("Sans", 18, "bold"),
                      bg="#623727", fg="#FFB200", borderwidth=8)
snow_price.place(relx=0.5, rely=0.92, anchor="center")



choose_location_label = tk.Label(location_window, text="Выберите локацию",
                        font=("Sans", 20, "bold"), bg="#623727",
                        fg="#FFB200", borderwidth=12)
choose_location_label.pack()



status_label = tk.Label(potion_window, text="Нет активного заказа",
                        font=("Sans", 20, "bold"), bg="#623727",
                        fg="#FFB200", borderwidth=12)
status_label.pack(anchor=tk.N)

backpack_image = Image.open("backpack.png").resize((60, 60), Image.LANCZOS)
backpack_image = ImageTk.PhotoImage(backpack_image)

button_inv = tk.Button(potion_window,
                       command=open_items_info_window,
                       image=backpack_image,
                       bd=0, height=70, width=70, highlightthickness=0)
button_inv.image = backpack_image
button_inv.pack(anchor=tk.NW)



def make_ingredient_photo(path, size=140):
    img = Image.open(path).resize((size, size), Image.LANCZOS)
    return ImageTk.PhotoImage(img)

ingredients = {
    "batat": make_ingredient_photo("batat.png"),
    "berries": make_ingredient_photo("berries.png"),
    "candycane": make_ingredient_photo("candycane.png"),
    "dragon": make_ingredient_photo("dragon.png"),
    "ear": make_ingredient_photo("ear.png"),
    "krapiva": make_ingredient_photo("krapiva.png"),
    "mint": make_ingredient_photo("mint.png"),
    "mushroom": make_ingredient_photo("mushroom.png"),
    "penguin": make_ingredient_photo("penguin.png"),
    "podsnechnik": make_ingredient_photo("podsnechnik.png"),
    "romashka": make_ingredient_photo("romashka.png"),
    "unicorn": make_ingredient_photo("unicorn.png"),
    "venus": make_ingredient_photo("venus.png"),
    "whiterose": make_ingredient_photo("whiterose.png"),
    "wings": make_ingredient_photo("wings.png"),
}


first_item = tk.Button(potion_window, text=" ", height=9, width=20,
                       highlightthickness=0, bd=0)
first_item.pack(pady=1, expand=1, side='left')

second_item = tk.Button(potion_window, text=" ", height=9, width=20,
                        highlightthickness=0, bd=0)
second_item.pack(pady=1, expand=1, side='left')

third_item = tk.Button(potion_window, text=" ", height=9, width=20,
                       highlightthickness=0, bd=0)
third_item.pack(pady=1, expand=1, side='left')

result_potion = tk.Button(potion_window, text=" ", height=9, width=20, highlightthickness=0, bd=0)
result_potion.pack(pady=1, expand=1, side='left')

first_item.config(bg="#623727")
second_item.config(bg="#623727")
third_item.config(bg="#623727")
result_potion.config(bg="#FFB200")



notification_label = tk.Label(potion_window, text="Нет активного заказа",
                              font=("Sans", 16, "bold"),
                              bg="#623727", fg="#FFB200",
                              borderwidth=8,
                              width=55)
notification_label.place(relx=0.5, rely=0.80, anchor="center")

deliver_order_button = tk.Button(potion_window, text="Отдать заказ",
                                 font=("Sans", 14, "bold"),
                                 bg="#FFB200", fg="#623727",
                                 activebackground="#FFD166",
                                 bd=0, highlightthickness=0,
                                 width=18, height=2)
deliver_order_button.place(relx=0.5, rely=0.90, anchor="center")


def set_notification(text):
    notification_label.config(text=text)


location_window_forest.config(bg="#6FB675")
location_window_snow.config(bg="#6E859E")
location_window_plains.config(bg="#B94B4B")
orders_window.config(bg="#452215")
order1.config(bg="#452215")
order2.config(bg="#452215")
order3.config(bg="#452215")



back_image = Image.open("arrowback.png").resize((60, 60), Image.LANCZOS)
back_image = ImageTk.PhotoImage(back_image)

button_back = tk.Button(items_info_window_1,
                        command=close_items_info_window,
                        image=back_image,
                        bd=0, height=70, width=70, highlightthickness=0)
button_back.image = back_image
button_back.pack(anchor=tk.NW)

roza = tk.Label(items_info_window_1, text="Белая роза: 0")
roza.pack(pady=5)
roza.config(font=("Sans", 20, "bold"), bg="#623727", fg="#FFB200", borderwidth=12)

venus = tk.Label(items_info_window_1, text="Венерина мухоловка: 0")
venus.pack(pady=5)
venus.config(font=("Sans", 20, "bold"), bg="#623727", fg="#FFB200", borderwidth=12)

mushroom = tk.Label(items_info_window_1, text="Гриб-паразит: 0")
mushroom.pack(pady=5)
mushroom.config(font=("Sans", 20, "bold"), bg="#623727", fg="#FFB200", borderwidth=12)

penguin = tk.Label(items_info_window_1, text="Клюв пингвина: 0")
penguin.pack(pady=5)
penguin.config(font=("Sans", 20, "bold"), bg="#623727", fg="#FFB200", borderwidth=12)

wings = tk.Label(items_info_window_1, text="Крылья бабочки: 0")
wings.pack(pady=5)
wings.config(font=("Sans", 20, "bold"), bg="#623727", fg="#FFB200", borderwidth=12)

podsneschnik = tk.Label(items_info_window_1, text="Подснежник: 0")
podsneschnik.pack(pady=5)
podsneschnik.config(font=("Sans", 20, "bold"), bg="#623727", fg="#FFB200", borderwidth=12)

edinorog = tk.Label(items_info_window_1, text="Рог единорога: 0")
edinorog.pack(pady=5)
edinorog.config(font=("Sans", 20, "bold"), bg="#623727", fg="#FFB200", borderwidth=12)

ledenec = tk.Label(items_info_window_1, text="Рождественский леденец: 0")
ledenec.pack(pady=5)
ledenec.config(font=("Sans", 20, "bold"), bg="#623727", fg="#FFB200", borderwidth=12)

batat = tk.Label(items_info_window_2, text="Снежный батат: 0")
batat.pack(pady=(60, 5))
batat.config(font=("Sans", 20, "bold"), bg="#623727", fg="#FFB200", borderwidth=12)

ears = tk.Label(items_info_window_2, text="Уши эльфа: 0")
ears.pack(pady=5)
ears.config(font=("Sans", 20, "bold"), bg="#623727", fg="#FFB200", borderwidth=12)

krapiva = tk.Label(items_info_window_2, text="Фиолетовая крапива: 0")
krapiva.pack(pady=5)
krapiva.config(font=("Sans", 20, "bold"), bg="#623727", fg="#FFB200", borderwidth=12)

romashka = tk.Label(items_info_window_2, text="Целебная ромашка: 0")
romashka.pack(pady=5)
romashka.config(font=("Sans", 20, "bold"), bg="#623727", fg="#FFB200", borderwidth=12)

mint = tk.Label(items_info_window_2, text="Свежая мята: 0")
mint.pack(pady=5)
mint.config(font=("Sans", 20, "bold"), bg="#623727", fg="#FFB200", borderwidth=12)

dragon = tk.Label(items_info_window_2, text="Клык дракона: 0")
dragon.pack(pady=5)
dragon.config(font=("Sans", 20, "bold"), bg="#623727", fg="#FFB200", borderwidth=12)

berry = tk.Label(items_info_window_2, text="Светящиеся ягоды: 0")
berry.pack(pady=5)
berry.config(font=("Sans", 20, "bold"), bg="#623727", fg="#FFB200", borderwidth=12)



order1_img_frame = tk.Frame(order1, bg="#623727", width=200, height=200)
order1_img_frame.pack(pady=(40, 10))
order1_img_frame.pack_propagate(False)

order1_img_label = tk.Label(order1_img_frame, bg="#623727", bd=0)
order1_img_label.pack(fill="both", expand=True)

order1_text_label = tk.Label(order1, text="Заказ 1\nСвойства: ...",
                             font=("Sans", 14, "bold"), bg="#623727",
                             fg="#FFB200", borderwidth=8, justify="center")
order1_text_label.pack(pady=10, padx=10, fill="x")

order1_button = tk.Button(order1, text="Принять",
                          font=("Sans", 14, "bold"),
                          bg="#FFB200", fg="#623727",
                          activebackground="#FFD166",
                          bd=0, highlightthickness=0,
                          height=2, width=15)
order1_button.pack(pady=10)



order2_img_frame = tk.Frame(order2, bg="#623727", width=200, height=200)
order2_img_frame.pack(pady=(40, 10))
order2_img_frame.pack_propagate(False)

order2_img_label = tk.Label(order2_img_frame, bg="#623727", bd=0)
order2_img_label.pack(fill="both", expand=True)

order2_text_label = tk.Label(order2, text="Заказ 2\nСвойства: ...",
                             font=("Sans", 14, "bold"), bg="#623727",
                             fg="#FFB200", borderwidth=8, justify="center")
order2_text_label.pack(pady=10, padx=10, fill="x")

order2_button = tk.Button(order2, text="Принять",
                          font=("Sans", 14, "bold"),
                          bg="#FFB200", fg="#623727",
                          activebackground="#FFD166",
                          bd=0, highlightthickness=0,
                          height=2, width=15)
order2_button.pack(pady=10)



order3_img_frame = tk.Frame(order3, bg="#623727", width=200, height=200)
order3_img_frame.pack(pady=(40, 10))
order3_img_frame.pack_propagate(False)

order3_img_label = tk.Label(order3_img_frame, bg="#623727", bd=0)
order3_img_label.pack(fill="both", expand=True)

order3_text_label = tk.Label(order3, text="Заказ 3\nСвойства: ...",
                             font=("Sans", 14, "bold"), bg="#623727",
                             fg="#FFB200", borderwidth=8, justify="center")
order3_text_label.pack(pady=10, padx=10, fill="x")

order3_button = tk.Button(order3, text="Принять",
                          font=("Sans", 14, "bold"),
                          bg="#FFB200", fg="#623727",
                          activebackground="#FFD166",
                          bd=0, highlightthickness=0,
                          height=2, width=15)
order3_button.pack(pady=10)




ITEM_NAMES = {
    "krapiva": "фиолетовая крапива",
    "romashka": "целебная ромашка",
    "wings": "крылья бабочки",
    "mint": "свежая мята",
    "whiterose": "белая роза",
    "batat": "снежный батат",
    "candycane": "рождественский леденец",
    "penguin": "клюв пингвина",
    "ear": "уши эльфа",
    "podsnechnik": "подснежник",
    "dragon": "клык дракона",
    "venus": "венерина мухоловка",
    "berries": "светящиеся ягоды",
    "mushroom": "гриб-паразит",
    "unicorn": "рог единорога",
}

ITEM_PROPS = {
    "krapiva": "жжет язык",
    "romashka": "сонливит",
    "wings": "вяжет язык",
    "mint": "пахнет свежестью",
    "whiterose": "колется",
    "batat": "охлаждает",
    "candycane": "очень сладкое",
    "penguin": "повышает тепло",
    "ear": "дарует мудрость",
    "podsnechnik": "напоминает о весне",
    "dragon": "увеличивает силу",
    "venus": "почему-то кусается",
    "berries": "кисло-сладкое",
    "mushroom": "забирает силы",
    "unicorn": "дарит счастье",
}

PLAINS_POOL = ["krapiva", "romashka", "wings", "mint", "whiterose"]
SNOW_POOL   = ["batat", "candycane", "penguin", "ear", "podsnechnik"]
FOREST_POOL = ["dragon", "venus", "berries", "mushroom", "unicorn"]

ALL_ITEMS = PLAINS_POOL + SNOW_POOL + FOREST_POOL

CHARACTERS = [
    "char1x_image", "charArtful_image", "charAzure_image",
    "charCalypso_image", "charFolly_image", "charGriefer_image",
    "charGrillby_image", "charHoncho_image", "charKing_image",
    "charNosferatu_image", "charPest_image", "charPressure_image",
    "charTeamon_image", "charElliot_image",
]
CHAR_PHOTOS = {
    "char1x_image": char1x_image,
    "charArtful_image": charArtful_image,
    "charAzure_image": charAzure_image,
    "charCalypso_image": charCalypso_image,
    "charFolly_image": charFolly_image,
    "charGriefer_image": charGriefer_image,
    "charGrillby_image": charGrillby_image,
    "charHoncho_image": charHoncho_image,
    "charKing_image": charKing_image,
    "charNosferatu_image": charNosferatu_image,
    "charPest_image": charPest_image,
    "charPressure_image": charPressure_image,
    "charTeamon_image": charTeamon_image,
    "charElliot_image": charElliot_image,
}

POTION_PHOTOS = [
    potion_image, potion1_image, potion3_image,
    potion4_image, potion5_image, potion6_image,
]


budget = 150
good_potions = 0
fail_potions = 0
bag = []

current_order = None
active_order_slot = None

order_buttons = [order1_button, order2_button, order3_button]
order_img_labels = [order1_img_label, order2_img_label, order3_img_label]
order_text_labels = [order1_text_label, order2_text_label, order3_text_label]

selected_ingredients = [None, None, None]

game_ended = False



def update_money_label():
    money.config(text=f"${budget}")


def refresh_inventory():
    roza.config(text=f"Белая роза: {bag.count('whiterose')}")
    venus.config(text=f"Венерина мухоловка: {bag.count('venus')}")
    mushroom.config(text=f"Гриб-паразит: {bag.count('mushroom')}")
    penguin.config(text=f"Клюв пингвина: {bag.count('penguin')}")
    wings.config(text=f"Крылья бабочки: {bag.count('wings')}")
    podsneschnik.config(text=f"Подснежник: {bag.count('podsnechnik')}")
    edinorog.config(text=f"Рог единорога: {bag.count('unicorn')}")
    ledenec.config(text=f"Рождественский леденец: {bag.count('candycane')}")
    batat.config(text=f"Снежный батат: {bag.count('batat')}")
    ears.config(text=f"Уши эльфа: {bag.count('ear')}")
    krapiva.config(text=f"Фиолетовая крапива: {bag.count('krapiva')}")
    romashka.config(text=f"Целебная ромашка: {bag.count('romashka')}")
    mint.config(text=f"Свежая мята: {bag.count('mint')}")
    dragon.config(text=f"Клык дракона: {bag.count('dragon')}")
    berry.config(text=f"Светящиеся ягоды: {bag.count('berries')}")



def make_order_for_slot(slot_index):
    char_name = rnd.choice(CHARACTERS)
    char_photo = CHAR_PHOTOS[char_name]
    ingr_keys = rnd.sample(ALL_ITEMS, 3)
    reward = rnd.randint(40, 60)

    order_img_labels[slot_index].config(image=char_photo, text="")
    order_img_labels[slot_index].image = char_photo

    props_lines = "\n".join(f"• {ITEM_PROPS[k]}" for k in ingr_keys)
    order_text_labels[slot_index].config(
        text=f"Заказ\nСвойства:\n{props_lines}\nОплата: ${reward}"
    )

    btn = order_buttons[slot_index]
    btn.config(text="Принять", state="normal")

    btn.order_data = {
        "ingredients": ingr_keys,
        "reward": reward,
        "char": char_name,
    }


def generate_orders():
    for i in range(3):
        make_order_for_slot(i)



def accept_order(slot_index):
    global current_order, active_order_slot
    try:
        btn = order_buttons[slot_index]
        if not hasattr(btn, "order_data"):
            return
        if current_order is not None:
            set_notification("У вас уже есть активный заказ!")
            return

        current_order = btn.order_data
        active_order_slot = slot_index
        btn.config(text="Принято", state="disabled")

        for i, b in enumerate(order_buttons):
            if i != slot_index:
                b.config(state="disabled")

        status_label.config(text="Заказ в работе")
        set_notification("Соберите зелье из 3 ингредиентов")
    except Exception:
        traceback.print_exc()



def go_to_location(location_key):
    global budget
    try:
        if game_ended:
            return
        prices = {"plains": 15, "snow": 30, "forest": 20}
        pools = {"plains": PLAINS_POOL, "snow": SNOW_POOL, "forest": FOREST_POOL}
        cost = prices[location_key]

        budget -= cost
        update_money_label()

        if budget < 0:
            check_bankruptcy()
            return

        found = rnd.sample(pools[location_key], 3)
        bag.extend(found)

        found_names = [ITEM_NAMES[k] for k in found]
        set_notification(f"Вы собрали: {', '.join(found_names)}")

        refresh_inventory()
    except Exception:
        traceback.print_exc()


def go_plains():
    go_to_location("plains")

def go_forest():
    go_to_location("forest")

def go_snow():
    go_to_location("snow")



def select_ingredient_for_slot(slot_index, item_key):
    selected_ingredients[slot_index] = item_key
    btn = [first_item, second_item, third_item][slot_index]
    photo = ingredients[item_key]
    btn.config(image=photo, text="", width=0, height=0)
    btn.image = photo
    btn.ingredient = item_key


def open_ingredient_picker(target_button):
    try:
        if current_order is None:
            set_notification("Сначала возьмите заказ!")
            return

        if target_button is first_item:
            slot_index = 0
        elif target_button is second_item:
            slot_index = 1
        elif target_button is third_item:
            slot_index = 2
        else:
            return

        picker = tk.Toplevel(Startwindow)
        picker.title("Выберите ингредиент")
        picker.geometry("900x700")
        picker.resizable(False, False)
        picker.configure(bg="#623727")
        picker.transient(Startwindow)
        picker.grab_set()

        title = tk.Label(picker, text="Выберите ингредиент",
                         font=("Sans", 18, "bold"),
                         bg="#623727", fg="#FFB200", borderwidth=8)
        title.pack(pady=10)

        grid_frame = tk.Frame(picker, bg="#623727")
        grid_frame.pack(pady=10)

        def choose(name, photo):
            select_ingredient_for_slot(slot_index, name)
            picker.destroy()

        names = list(ingredients.keys())
        cols = 5
        for i, name in enumerate(names):
            photo = ingredients[name]
            btn = tk.Button(grid_frame, image=photo,
                            command=lambda n=name, p=photo: choose(n, p),
                            bd=0, highlightthickness=0, bg="#623727",
                            activebackground="#452215")
            btn.image = photo
            btn.grid(row=i // cols, column=i % cols, padx=6, pady=6)

        close_btn = tk.Button(picker, text="Отмена", command=picker.destroy,
                              font=("Sans", 14, "bold"),
                              bg="#FFB200", fg="#623727",
                              bd=0, highlightthickness=0,
                              width=12, height=2)
        close_btn.pack(pady=10)
    except Exception:
        traceback.print_exc()



def deliver_order():
    global budget, good_potions, fail_potions, current_order, active_order_slot
    try:
        if game_ended:
            return
        if current_order is None:
            set_notification("Нет активного заказа")
            return

        if any(x is None for x in selected_ingredients):
            set_notification("Выберите все 3 ингредиента")
            return

        temp_bag = bag.copy()
        for key in selected_ingredients:
            if key not in temp_bag:
                set_notification(f"Ингредиента «{ITEM_NAMES[key]}» нет в мешке")
                return
            temp_bag.remove(key)

        for key in selected_ingredients:
            bag.remove(key)

        order_keys = current_order["ingredients"]
        matches = sum(1 for k in selected_ingredients if k in order_keys)

        if matches >= 2:
            photo = rnd.choice(POTION_PHOTOS)
            result_potion.config(image=photo, text="", width=0, height=0)
            result_potion.image = photo

            reward = current_order["reward"]
            budget += reward
            good_potions += 1

            update_money_label()
            refresh_inventory()
            set_notification(f"Зелье готово! +${reward}")
        else:
            result_potion.config(image=failedpotion_image, text="", width=0, height=0)
            result_potion.image = failedpotion_image

            reward = current_order["reward"]
            if matches == 1:
                fine = int(reward * 0.2)
                budget += fine
                fail_potions += 1
                set_notification(f"Слабое зелье. +${fine}")
            else:
                budget -= reward
                fail_potions += 1
                set_notification(f"Зелье испорчено! -${reward}")

            update_money_label()
            refresh_inventory()

        current_order = None
        active_order_slot = None
        generate_orders()
        status_label.config(text="Нет активного заказа")

        selected_ingredients[0] = None
        selected_ingredients[1] = None
        selected_ingredients[2] = None

        for btn in (first_item, second_item, third_item):
            btn.config(image="", text=" ", width=20, height=9)
            btn.image = None
            if hasattr(btn, "ingredient"):
                del btn.ingredient

        check_end_game()
    except Exception:
        traceback.print_exc()



def show_victory():
    lbl = tk.Label(victory_window, image=victoryending_image, bd=0)
    lbl.image = victoryending_image
    lbl.pack(fill="both", expand=True)
    victory_window.tkraise()

def show_fail1():
    lbl = tk.Label(fail1_window, image=fail1_image, bd=0)
    lbl.image = fail1_image
    lbl.pack(fill="both", expand=True)
    fail1_window.tkraise()

def show_fail2():
    lbl = tk.Label(fail2_window, image=fail2_image, bd=0)
    lbl.image = fail2_image
    lbl.pack(fill="both", expand=True)
    fail2_window.tkraise()


def check_end_game():
    global game_ended
    if game_ended:
        return
    if good_potions >= 5:
        show_victory()
        game_ended = True
        return
    if fail_potions >= 5:
        show_fail1()
        game_ended = True
        return


def check_bankruptcy():
    global game_ended
    if game_ended:
        return
    if budget < 0:
        show_fail2()
        game_ended = True
        return


go_plains_button.config(command=go_plains)
go_forest_button.config(command=go_forest)
go_snow_button.config(command=go_snow)

order1_button.config(command=lambda: accept_order(0))
order2_button.config(command=lambda: accept_order(1))
order3_button.config(command=lambda: accept_order(2))

first_item.config(command=lambda: open_ingredient_picker(first_item))
second_item.config(command=lambda: open_ingredient_picker(second_item))
third_item.config(command=lambda: open_ingredient_picker(third_item))

deliver_order_button.config(command=deliver_order)


# ---------- Старт ----------
generate_orders()
update_money_label()
refresh_inventory()


Startwindow.mainloop()
