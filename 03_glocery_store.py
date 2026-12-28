#glocery store 
name = input("Enter item name: ")
item_price = float(input("Enter each item price: "))   
buy_item = int(input("Enter buying item number."))


total_bill = buy_item * item_price 
print("total bil: ",total_bill)

pay_bil = float(input("Enter pay price: "))
cash_return = pay_bil - total_bill

print("\n ....Glocery item....")
print("item name ",name)
print("Each item price",item_price)

print("Total pay bil ",pay_bil)

print("return price: ",cash_return)
