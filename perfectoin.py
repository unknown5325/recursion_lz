def sov(n, n1, lis):  #функция для проверки
    if n1 == n - 1:
        return 1
    else:
        if n % n1 == 0:  #находим все делители
            lis.append(n1)
            return sov(n, n1+1, lis)
        else:
            n1 = n1 + 1  #увеличиваем делитель
            return sov(n,n1, lis)
    



def main():  #
    lis = []
    n = int(input("Введите число: "))
    n1 = 1
    sov(n, n1, lis)
    if sum(lis) == n:  #проверка числа на совершенное
        print("True")
    else:
        print("False")


if __name__ == "__main__":
    main()