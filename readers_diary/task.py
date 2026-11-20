journal = ["Первая книга", "Вторая книга", "Третья книга", "Четвёртая книга", "Пятая книга", "Шестая книга", "Седьмая книга"]
def show_menu():
    print("Доступны данные комманды:")
    print(" 1 - Добавить книгу \n 2 - Показать все книги \n 3 - Показать последние 5 прочитанных \n 4 - Заменить название по номеру \n 5 - Поиск по названию \n 6 - Статистика \n 0 - Выход \n")

def add_book():
    word = input("Введите название книги: ")
    if word.strip == "":
        print("Ошибка, попробуйте ещё раз.")
        
    else:
        journal.append(word.strip())
        print("Книга добавлена.")
        

def show_books():
    print("Список книг: ")
    for i in range(len(journal)):
        print(f"{i + 1}. {journal[i]}")

def show_last_five():
    print(journal[-5:])


def replace_book():
    index = int(input("Введите номер книги: "))
    if index <= 0 or index > len(journal):
        print("Ошибка, попробуйте ещё раз.")
    else:
        word = input("Введите название книги: ")
        journal[index - 1] = word
        print(journal)

def search_book():
    word = input("Введите слово для поиска: ").strip().lower()
    if word == "":
        print("Пустой запрос.")
    else:
        is_found = False
        for i in range(len(journal)):
            if word in journal[i].lower():
                print(f"Книга найдена: {i + 1}. {journal[i]}")
                is_found = True
                
        if not is_found:
            print("Не найдено.")
            
    

def stats():
    print(f"Всего книг: {len(journal)}")
    print(f"Первая прочитанная книга: {journal[:1]}")
    print(f"Последняя прочитанная книга: {journal[-1:]}")
    

def error():
    print("Неправильно набрана команда.")
    

def main():
    while True:
        show_menu()

        choice = (input("Введите операцию: "))

        if choice == "1":
            if len(journal) == 0:
                print("Дневник пуст.")
            else:
                add_book()
        elif choice == "2":
            if len(journal) == 0:
                print("Дневник пуст.")
            else:
                show_books()
        elif choice == "3":
            if len(journal) == 0:
                print("Дневник пуст.")
            else:
                show_last_five()
        elif choice == "4":
            if len(journal) == 0:
                print("Дневник пуст.")
            else:
                replace_book()
        elif choice == "5":
            if len(journal) == 0:
                print("Дневник пуст.")
            else:
                search_book()
        elif choice == "6":
            if len(journal) == 0:
                print("Дневник пуст.")
            else:
                stats()
        elif choice == "0":
            print("Работа завершена.")
            break
        else:
            error()


main()


    