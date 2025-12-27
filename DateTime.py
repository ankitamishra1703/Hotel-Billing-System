'''from datetime import date
dd=int(input("Enter Date of Birth:"))
mm=int(input("Enter the month:"))
yy=int(input("Enter the year:"))
t=date(yy,mm,dd)
print(t)
print(t.strftime("%A"))
print(t.strftime("%j"))'''

from datetime import datetime as d
t=d.now().strftime("%R")
t=float(t[:2]+"."+t[3::])
print(t)
print("WELCOME TO CAFE!!!\nHAVE A GREAT TIME AT THE HOTEL:")
bill=0
if 7.00<=t<=10.00:
    print("At this time We Serve:")
    item={1:['IDLY',80],2:['DOSA',90],3:['POORI',90],2:['RICE BATH',50]}
    ch=int(input('''1.IDLY\n2.DOSA\n3.POORI\n4.RICEBATH\nEnter your choice:'''))
    if 1<=ch<=4:
        print(f"You have choosen {item[ch][0]} and price of one plate is {item[ch][0]} is {item[ch][1]}")
        q=int(input("Enter the quantity:"))
        bill+=item[ch][1]*q
        print(f'TOTAL BILL A sof Now is {bill}')
        a=int(input("Do you need to add more items?\n1.Yes\n0.No?:"))
        while a:
            ch=int(input('''1.IDLY\n2.DOSA\n3.POORI\n4.RICEBATH\nEnter your choice:'''))
            if 1<=ch<=4:
                print(f"You have choosen {item[ch][0]} and price of one plate is {item[ch][0]} is {item[ch][1]}")
                q=int(input("Enter the quantity:"))
                bill+=item[ch][1]*q
                print(f'TOTAL BILL As of Now is {bill}')
                a=int(input("Do you need to add more items?\n1.Yes\n0.No?:"))
            else:
                print("Invalid Choice")
                a=int(input("Do you need to add more items?\n1.Yes\n0.No?:"))
    else:
        print("INvalid choice")
        print(f'Total Bill As of Now is {bill}')
        
elif 10.01<=t<=12.00 or 15.01<=t<=18.00:
    print("At this time We Serve:")
    item={1:['IDLY',80],2:['DOSA',90],3:['TEA',20],4:['COFFEE',25]}
    ch=int(input('''1.IDLY\n2.DOSA\n3.TEA\n4.COFFEE\nEnter your choice:'''))
    if 1<=ch<=4:
        print(f"You have choosen {item[ch][0]} and price of one plate is {item[ch][0]} is {item[ch][1]}")
        q=int(input("Enter the quantity:"))
        bill+=item[ch][1]*q
        print(f'TOTAL BILL A sof Now is {bill}')
        a=int(input("Do you need to add more items?\n1.Yes\n0.No?:"))
        while a:
            ch=int(input('''1.IDLY\n2.DOSA\n3.TEA\n4.COFFEE\nEnter your choice:'''))
            if 1<=ch<=4:
                print(f"You have choosen {item[ch][0]} and price of one plate is {item[ch][0]} is {item[ch][1]}")
                q=int(input("Enter the quantity:"))
                bill+=item[ch][1]*q
                print(f'TOTAL BILL As of Now is {bill}')
                a=int(input("Do you need to add more items?\n1.Yes\n0.No?:"))
            else:
                print("Invalid Choice")
                a=int(input("Do you need to add more items?\n1.Yes\n0.No?:"))
    else:
        print("InNvalid choice")
        print(f'Total Bill As of Now is {bill}')
elif 12.01<=t<=15.00:
    print("At this time We Serve:")
    item={1:['IDLY',80],2:['DOSA',90],3:['NORTH MEALS',200],2:['SOUTH MEALS',250]}
    ch=int(input('''1.IDLY\n2.DOSA\n3.North Meals\n4.South Meals\nEnter your choice:'''))
    if 1<=ch<=4:
        print(f"You have choosen {item[ch][0]} and price of one plate is {item[ch][0]} is {item[ch][1]}")
        q=int(input("Enter the quantity:"))
        bill+=item[ch][1]*q
        print(f'TOTAL BILL As of Now is {bill}')
        a=int(input("Do you need to add more items?\n1.Yes\n0.No?:"))
        while a:
            ch=int(input('''1.IDLY\n2.DOSA\n3.North Meals\n4.South Meals\nEnter your choice:'''))
            if 1<=ch<=4:
                print(f"You have choosen {item[ch][0]} and price of one plate is {item[ch][0]} is {item[ch][1]}")
                q=int(input("Enter the quantity:"))
                bill+=item[ch][1]*q
                print(f'TOTAL BILL As of Now is {bill}')
                a=int(input("Do you need to add more items?\n1.Yes\n0.No?:"))
            else:
                print("Invalid Choice")
                a=int(input("Do you need to add more items?\n1.Yes\n0.No?:"))
    else:
        print("INvalid choice")
        print(f'Total Bill As of Now is {bill}')

elif 18.01<=t<=22.00:
    print("At this time We Serve:")
    item={1:['PANIPURI',80],2:['CHATS',90],3:['BADA PAV',60],2:['PAV BHAJI',120]}
    ch=int(input('''1.IDLY\n2.DOSA\n3.North Meals\n4.South Meals\nEnter your choice:'''))
    if 1<=ch<=4:
        print(f"You have choosen {item[ch][0]} and price of one plate is {item[ch][0]} is {item[ch][1]}")
        q=int(input("Enter the quantity:"))
        bill+=item[ch][1]*q
        print(f'TOTAL BILL As of Now is {bill}')
        a=int(input("Do you need to add more items?\n1.Yes\n0.No?:"))
        while a:
            ch=int(input('''1.IDLY\n2.DOSA\n3.North Meals\n4.South Meals\nEnter your choice:'''))
            if 1<=ch<=4:
                print(f"You have choosen {item[ch][0]} and price of one plate is {item[ch][0]} is {item[ch][1]}")
                q=int(input("Enter the quantity:"))
                bill+=item[ch][1]*q
                print(f'TOTAL BILL As of Now is {bill}')
                a=int(input("Do you need to add more items?\n1.Yes\n0.No?:"))
            else:
                print("Invalid Choice")
                a=int(input("Do you need to add more items?\n1.Yes\n0.No?:"))
    else:
        print("Invalid choice")
        print(f'Total Bill As of Now is {bill}')

else:
    print("Invalid choice")
    

