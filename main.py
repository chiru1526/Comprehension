items=["Pencil","Eraser","Sharpener","Notebook","Glue"]
stockcounts=[12,0,8,5,3]
inventory={item:count for item,count in zip(items,stockcounts)}
print("Full inventory=",inventory)
instock=[i for i in items if inventory[i]>0]
print("Instock=",instock)
choice=input("Choose an item: ")
if choice not in inventory or inventory[choice]==0:
    print("Out of stock")
    exit()
prices=[10,5,15,40,20]
markup=int(input("Enter the markup amount to add: "))
markedup=list(map(lambda p:p+markup,prices))
print("Prices=",markedup)
itemindex=items.index(choice)
chosenprice=markedup[itemindex]
print(choice,"Price=",chosenprice)
inventory[choice]=inventory[choice]-1
print(input,"purchased,Remaining stock=",inventory)

print("============SCHOOL SUPPLIES===============")
print("Purchased item=",choice)
print("Price=",chosenprice)
print("==========================================")