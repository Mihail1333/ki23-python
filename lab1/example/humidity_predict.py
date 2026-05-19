try:
    hours = int(input("Ведіть кількість годин для розрахування вологості повітря."))
    assert hours < 25, "у дні не більше 24 годин"

    for x in range(1, hours):
        humidity = x * 2.5 + 10
        if humidity > 50:
            print("Стався збій. Аварійне переривання програми")
            break
        if x == 13:
            print("У нас обід. Ніхто нічого не буде робити")
            continue
        print(f"Вологість о {x} годині становить {humidity} відсотків.")
    else:
        print("Обчислення завершено успішно")
except ValueError as ex:
    print(f"Invalid input data: {ex}")
except AssertionError as ex:
    print(f"Assertion error: {ex}")
except Exception as ex:
    print(f"Unknown error: {ex}")