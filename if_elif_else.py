dist=float(input("enter distance in KM: "))

if dist<=2:
    print('you can walk')
elif dist<=5:
    print('you can use bicycle')
elif dist<=50:
    print('you can use bike or car')
else:
    print('you can use train or flight')

