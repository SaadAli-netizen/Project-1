
Menu = {
    "Fast Food": {
        "Burger":("available",550),
        "Pizza":("available",1200),
        "Fries":("available",700),
        "Pasta":("unavailable",400),
    }
    
    ,
    
    "Drinks": {
        "Apple Juice":("available",250),
        "Cold Drink":("available",150),
        "Mint Margarita":("unavailable",300),
        "Chai":("available",100),
        "Coffee":("available",200),
    }
    
    ,
    
    "Desserts": {
            "Brownie":("available",650),
            "Cheese Cake":("available",1800),
            "Halwa":("unavailable",150),
            "Ice Cream":("available",250),
        } ,   
}

def display_menu(Menu):

    for category in Menu:
        print()
        print(category)
        for items, (status,price) in Menu[category].items():
            if (status == "available"):
                print(f" {items} : {price}")
            else:
                print(f" {items} : unavailable")

if __name__ == "__main__":
    display_menu(Menu)