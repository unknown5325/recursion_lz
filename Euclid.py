def evklid(n1, n2, lis):  #функция алгоритма Евклида
    if n1 == 0 or n2 == 0:  #
        result = "".join(str(x) for x in lis)
        print(f"НОД равен: {result}")
        return 1
    elif n1 == 1:  #если один из элементов равен 1
        lis.append(n1)
        lis.pop(0)
        result = "".join(str(x) for x in lis)
        print(f"НОД равен: {result}")
        return n2
    elif n2 == 1:  #если один из элементов равен 1
        lis.append(n2)
        lis.pop(0)
        result = "".join(str(x) for x in lis)
        print(f"НОД равен: {result}")
        return n1
    else:
        if (n1 > n2 or n2 > n1) and (n1 % n2 == 0 or n2 % n1 == 0):  #если одно делит другое нацело
            if n2 > n1:
                lis.append(n1)
                lis.pop(0)
            elif n1 > n2:
                lis.append(n2)
                lis.pop(0)
            elif n1 == n2:
                lis.append(n1)
                lis.pop(0)
            result = "".join(str(x) for x in lis)
            print(f"НОД равен: {result}")
            return 1
        elif n1 > n2 and n1 % n2 != 0: #если не делит нацело
            ost1 = n1 % n2
            lis.append(ost1)
            lis.pop(0)
            return evklid(n1%n2, n2, lis)
        elif n2 > n1 and n2 % n1 != 0:  #если не делит нацело
            ost2 = n2 % n1
            lis.append(ost2)
            lis.pop(0)
            return evklid(n1, n2%n1, lis)
    result = "".join(str(x) for x in lis)
    print(f"НОД равен: {result}")


def main():
    lis = [0]
    n1 = int(input("Введите первое число: "))
    n2 = int(input("Введите второе число: "))
    evklid(n1, n2, lis)



if __name__ == "__main__":
    main()