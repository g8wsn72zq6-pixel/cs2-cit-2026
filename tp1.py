import random
import string
 
letters=string.ascii_letters+ string.digits
car=""
while car!="t":
    car=random.choice(letters)
    print(f"la caractere chaoisie est : {car}")
    