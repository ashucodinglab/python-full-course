# Mini app 1: tip and bill splitter
import math 

print("Tip and bill splitter")
bill = float(input("Bill in dollars: "))
tip = int(input("Tip in percent: "))
people = int(input("How many people? "))

if bill <= 0 or people < 1:
    print("Please type a bill above zero and at least one person")
else:
    total = bill * (1 + tip / 100)
    share = round(total / people, 2)
    print(f"Tip: ${total - bill:.2f}")
    print(f"Total: ${total:.2f}")
    print(f"Everyone pays: ${share:.2f}")
    print(f"In cash, everyone pays ${math.ceil(share)}")
    if share > 50:
        print("That's an expensive dinner!")
