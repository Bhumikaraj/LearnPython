#Decorators


def dec_name(func):
    def wrapper():
        print("Namskara")
        func()
        print("Take care")
    return wrapper

@dec_name
def intro():
    print("Hi im Bhumika from bengaluru") 
intro()

@dec_name
def bye():
    print("Byeee")
    
bye()