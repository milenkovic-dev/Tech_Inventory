#Racunarska firma projekat

from functions import add_product
from functions import inventory_overview
from functions import sell_product
from functions import product_search
from functions import business_report
from functions import low_stock_warning

#Upozorenje na nizak lager koje se pokrece pre glavnog menija
low_stock_warning()

print("============ TECH INVENTORY APP ==============")
print("Options:")
print("Inventory Overview    -> press 1")
print("Add Product           -> press 2")
print("Sell Product          -> press 3")
print("Product Search        -> press 4")
print("Business Report       -> press 5")

option = input("Enter option: ")

if option == "1":
    print("\nID      PROIZVOD                        KOL.          CENA")
    print("-------------------------------------------------------------")
    inventory_overview()

elif option == "2":
    add_product()

elif option == "3":
    sell_product()

elif option == "4":
    product_search()

elif option == "5":
    business_report()
print("\n")