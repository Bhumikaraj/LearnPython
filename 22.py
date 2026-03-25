#errors and exception handling
#try   except  else  exception   finally


a = int(input("a : "))
b = int(input("b : "))

try:
    print(a/b)
    
except Exception as e:
    print(f"Error: {e}")
    
else:
    print("no errors")
finally:
    print("Error sorted ")
    
    
    
    
try:
    boy = input("who do you want to marry?")
    if boy.lower() != "ankith":
        raise Exception("you can marry only ankith")
    
except Exception as e:
    print(f"Effor: {e}")