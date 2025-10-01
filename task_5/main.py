number = int(input("Введите восьмизначное число: "))

if 10000000 <= number <= 99999999:
    n1 = number // 10000000 % 10
    n2 = number // 1000000 % 10
    n3 = number // 100000 % 10
    n4 = number // 10000 % 10
    n5 = number // 1000 % 10
    n6 = number // 100 % 10
    n7 = number // 10 % 10
    n8 = number  % 10

    sum = n1 + n2 + n3 + n4 + n5 + n6 + n7 + n8

    print("Сумма цифр ", sum)
else:
    print("Ошибка: введите именно восьмизначное число")
