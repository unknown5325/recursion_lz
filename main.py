import Euclid
import notation
import pascal
import perfectoin



def main():
    a = int(input("ЗАДАНИЯ: (0-3) "))
    match a:
        case 0:
            Euclid.main()
        case 1:
            notation.main()
        case 2:
            pascal.main()
        case 3:
            perfectoin.main()
        case _:
            print("Больше не делал :(")


if __name__ == "__main__":
    main()