

questions = ["Pytanie 1", "Pytanie 2"]

options = ["Odpowiedz 1", "Odpowiedz 2", "Odpowiedz 3", "Odpowiedz 4"], ["Odpowiedz 1", "Odpowiedz 2", "Odpowiedz 3", "Odpowiedz 4"]

answers = ["1", "2"]

guesses = []
num = 0

for question in questions:
    print("-------------------")
    print(question)
    print(options[num])
    guesses.append(input("Podaj odpowiedz: "))
    if guesses[num] == answers[num]:
        print("Odpowiedz prawidłowa")
    else:
        print("odpowiedz nieprawidlowa")
    num += 1

