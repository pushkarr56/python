def main():
    number = get_n()
    meow(number)

def get_n():
    while True:
        n = int(input("Whats n??"))
        if n > 0:   
            return n 

def meow(number):
    for _ in range(number):
        print("meow")

main()
