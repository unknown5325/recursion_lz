def notat(n, ch, lis):  #функция для перевода
    if n <= 0:  #если число станет меьнше нуля
        result = "".join(str(x) for x in lis)  #
        print(result)
        return 0
    if n == 1:  #если равно 1
        lis.insert(0,n)  #добавляем элементы на первое место
        result = "".join(str(x) for x in lis)  #перевод в строку
        print(result)
        return 1  
    else:
        nu = n % ch
        if nu == 10:  #для перевода чисел больше 10
            nu = 'A'
        elif nu == 11:
            nu = 'B'
        elif nu == 12:
            nu = 'C'
        elif nu == 13:
            nu = 'D'
        elif nu == 14:
            nu = 'E'
        elif nu == 15:
            nu = 'F'
        elif nu == 16:
            nu = 'G'
        lis.insert(0,nu)  #добавляем элементы на первое место
        return notat(n//ch, ch, lis)        




def main():
    lis = []
    n = int(input("Введите число: "))
    ch = int(input("В какую систему переводить?: "))
    notat(n, ch, lis)

if __name__ == "__main__":
    main()