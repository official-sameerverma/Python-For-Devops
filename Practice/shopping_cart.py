class ShoppingCart:
    def __init__(self, name):
        self.shop_list=[]
        self.name=name

    def addItem(self, item):
        self.shop_list.append(item)
        print(f"{item} is added succesfully")
       
    
    def removeItem(self, item):
        self.shop_list.remove(item)
        print(f"{item} is removed...")
    
    def view(self):
        print("-------------------------")
        print (self. name)
        if len(self.shop_list)==0:
            print("cart is empty")
        else:
            print(f"{'S.No':<6}{'Item'}")
            print("-" * 20)

            for idx, item in enumerate(self.shop_list, start=1):
                print(f"{idx:<6}{item}")

            print("-" * 20)
            print("TOTAL ITEM:", len(self.shop_list))
            print("-------------------------")
            
            
my_cart=ShoppingCart("sameer")

my_cart.view()
my_cart.addItem("ketchup")
my_cart.addItem("bread")
my_cart.addItem("peanut butter")
my_cart.addItem("milk")
my_cart.view()