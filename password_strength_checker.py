import re
import getpass
def check_password_strength(password):
    score=0
    suggestions=[]

    if len(password)>=8:
        score+=1
    else:
        suggestions.append("use atleast 8 character")

    if re.search(r"[A-Z]",password):
        score+=1
    else:
        suggestions.append("add atleast one uppercase letter")

    if re.search(r"[a-z]",password):
        score+=1
    else:
        suggestions.append("add atleat one lowercase letter")

    if re.search(r"[0-9]",password):
        score+=1
    else:
        suggestions.append("add atleat one number")

    if re.search(r"[!@#$%^&*(),.:<>{}|\?]",password):
        score+=1
    else:
        suggestions.append("add atleat one special character")

    if score<=2:
        strength = "weak"
    elif score==3 or score==4:
        strength = "medium"
    else:
        strength = "strong"
    return strength,suggestions
while True:
    password = getpass.getpass("enter your password:")
    strength,suggestions=check_password_strength(password)
    print("password strength:",strength)
    if suggestions:
        print("suggestions to improve")
        for s in suggestions:
            print("-",s)
    choice = input("do you want to check another password?(yes/no):").lower()
    if choice=="no":
        print("exiting program....")
        break
        
