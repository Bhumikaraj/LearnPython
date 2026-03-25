'''import library.greetings as greetings
import library.mypack2.mysubpack1.mymod2 as m

m.mod2alirofucntion()
greetings.namaskara("bhumika")

'''

'''
import wikipedia

print(wikipedia.summary("Virat kohli"))
'''

'''
from currency_converter import CurrencyConverter

c = CurrencyConverter()
amt = float(input("enter amount is EUR: "))

new_amt = c.convert(amt ,"EUR","INR")

print(f"Amout in INR is : {new_amt}")'''

import qrcode 

image = qrcode.make("Hi Babeeee. I love you sooooo much\n with love, Bhumika")

image.save("br.png")

print("Qr code succesfull")