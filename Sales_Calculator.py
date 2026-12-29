days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
sales = [90, 180, 90, 145, 110]

def tot_vendite_e_media(sales):
    tot = 0
    counter = 0
    for number in sales:
        tot += number
        counter += 1

    print(f"The total of sales is {tot}")
    print(f"The sales daily average is {tot/counter}")

    return tot, tot/counter

def max(days, sales):
    counter = 0
    max = 0
    max_days = []
    for number in sales:
        if max < number:
            max = number
            counter += 1
        else:
            counter += 1

    counter = 0
    for number in sales:
        if number == max:
            max_days.append((days[counter], number))
            counter += 1
        else:
            counter += 1

    return max, max_days

def minimum(days, sales):
    counter = 0
    min = sales[0]
    min_days = []
    for number in sales:
        if min > number:
            min = number
            counter += 1
        else:
            counter += 1

    counter = 0
    for number in sales:
        if number == min:
            min_days.append((days[counter], number))
            counter += 1
        else:
            counter += 1

    return min, min_days

def giorni_superiori_media(media, sales, days, totale_vendite):
    counter = 0
    for number in sales:
        if number > media:
            print(f"{days[counter]} sales are greater than weekly average.")
            print(f"{days[counter]} was the {round((number/totale_vendite)*100, 2)}% of the weekly total")
            counter += 1
        else:
            counter += 1


if len(days) != len(sales):
    print("There is an length error in the list. Please check your data. ")
else:
    totale_vendite, media_vendite = tot_vendite_e_media(sales)
    massimo, lista_massimi = max(days, sales)
    minimo, lista_minimi = minimum(days, sales)

    print(f"Max value is {massimo}")
    print(f"min value is {minimo}")
    if len(lista_massimi) > 1:
        print(f"This week the max selling value was reached these days: ")
        for item, price in lista_massimi:
            print(item, price)
    if len(lista_minimi) > 1:
        print(f"This week the low selling value was reached these days: ")
        for item, price in lista_minimi:
            print(item, price)

    giorni_superiori_media(media_vendite, sales, days, totale_vendite)





