from Menu_show import Menu, display_menu
from Order import Order

def take_order():
    # display_menu(Menu)
    
    total_items_sold = 0
    total_revenue = 0
    while True:
        print("\n1. View Menu ")
        print("2. Place New Order " , )
        print("3. View Previous Orders ")
        print("4. View Sales Summary ")
        print("5. Exit ")
   
        choice = input("Enter choice (1-5): ").strip()

        if (choice == '1'):
            display_menu(Menu)
        elif (choice == "2"):
            order = Order()
            while True: 
                item_name = input("Enter item name (or 'done' to finish): ").strip().title()
                if (item_name == "done".capitalize()):
                    print("Done, Thank you")
                    break
                try:
                    qty = int(input("Enter quantity: "))
                except ValueError:
                    print("Please enter a valid number.")
                    continue
                if (qty <= 0 ):
                    print("enter valid quantity")
                    continue
                order.add_item(item_name, qty, Menu)
            if order.item:
                _, _, final_total = order.calc_final_total()
                total_revenue += final_total
                total_items_sold += sum(q for _, q in order.item.values())
                order.save_order()
                order.display_bill()
        elif (choice == "3"):
            print("\n\n--- Previous Orders ---")
            try :
                with open("orders.txt","r") as file:
                    content = file.read().strip()
                    if not content:
                        print("No previous Order found")
                    else:
                        print(content)
                    
            except FileNotFoundError:
                print("No previous Order found")
                continue

        elif (choice == "4"):
            # print(sales_smry)
            print(f"Total items sold: {total_items_sold} | Total revenue: Rs. {total_revenue}")
        elif (choice == "5"):
            return
        else:
            print("No option selected. ")   
            

if __name__ == "__main__":take_order()


