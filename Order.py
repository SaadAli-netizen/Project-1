# if __name__ == "__main__":
import uuid
from Menu_show import Menu, display_menu


class Order:

    def __init__(self):
        self.item = {}
        self.order_id = f"ORD-{uuid.uuid4().hex[:6].upper()}"
        
    def add_item(self,item_name,quantity,menu):
    
        if (quantity<=0):
            print("Quantity must be greater than 0.")
            return
        
        for category in menu:

            if (item_name in menu[category]):
                status,price = menu[category][item_name]
                
                if (status == "available"):
                    if item_name in self.item:
                        self.item[item_name][1] += quantity
                    else:
                        self.item[item_name] = [price, quantity]
                else:
                    print("Sorry, that item is unavailable.")                    
                return
            
        print("Item not found on the menu.")        
                    

    def calc_subtotal(self):
        total = sum(quantity*price for price, quantity in self.item.values())
        return total

    def calc_final_total(self):
        subtotal = self.calc_subtotal()
        
        if (subtotal >= 4000):
            discount = subtotal*0.10
            final_total = subtotal-discount

        else:
            discount = 0
            final_total = subtotal 
            # subtotal, discount
         
        return subtotal, discount, final_total   

    def display_bill(self):

        if not self.item: 
            print("your order is empty")
            return  

        print("=" * 39)
        print(f"Order ID: {self.order_id}")

        for item_name, (price,quantity) in self.item.items():
            print(f"{item_name} price is {price}Rs. and Quantity: x{quantity}\n=Total {quantity * price}")
        # subtotal, discount, final_total = self.calc_final_total()
        
        subtotal, discount, final_total = self.calc_final_total()            
        print(f"Subtotal:    Rs. {subtotal}")
        print(f"Discount:    Rs. {discount}")
        print(f"Final Total: Rs. {final_total}")

        print("-" * 39)
    
    def save_order(self, filename="orders.txt"):
        with open(filename,"a") as file:
            file.write(f"Order ID: {self.order_id}\n")
            for item_name, (price, quantity) in self.item.items():
                file.write(f"{item_name} x{quantity} & {price}Rs. = {quantity * price}\n")
            subtotal, discount, final_total = self.calc_final_total()
            file.write(f"Subtotal:    Rs. {subtotal}\n")
            # file.write("-" * 30 + "\n")
            file.write(f"Discount:    Rs. {discount}\n")
            # file.write("-" * 30 + "\n")
            file.write(f"Final Total: Rs. {final_total}\n")
            # file.write("-" * 30 + "\n")
              
                    
if __name__ == "__main__":

    o = Order()
    o2 = Order()
    o.add_item("cheese cake".title(), 4, Menu)
    o.display_bill()
    o2.add_item("fries".title(), 5, Menu)
    print()
    o2.display_bill()







