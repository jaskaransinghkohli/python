Weight =int( input("weight :"))

units =input('(L) bs or (K)g:')
if(units.upper() == "L"):
 total= Weight * 0.45
 print(f"total weight is {total} Kilos")

else:
    total = Weight / 0.45
    print(f"total weight is {total} Lbs")
