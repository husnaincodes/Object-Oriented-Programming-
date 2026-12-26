
class Shop:
    def __init__(self, name, sales, rent):
        self.name = name
        self.sales = sales
        self.rent = rent


class ShoppingMall:
    def __init__(self, shops):
        self.shops = shops

    def calculate_profit(self):

        total_profit = 0

        for shop in self.shops:

            # Calculate bonus
            if shop.sales > 100000:
                bonus = shop.sales * 0.05
            else:
                bonus = 0
           
            profit = shop.sales - shop.rent

           
            final_profit = profit + bonus

            total_profit += final_profit

           
            print("Shop Name:", shop.name)
            print("Monthly Sales: Rs.", shop.sales)
            print("Rent: Rs.", shop.rent)
            print("Bonus: Rs.", bonus)
            print("Final Profit: Rs.", final_profit)
            print("------------------------")

        print("Total Profit of Mall: Rs.", total_profit)



shop1 = Shop("Clothing Shop", 150000, 30000)
shop2 = Shop("Mobile Shop", 90000, 20000)
shop3 = Shop("Shoes Shop", 120000, 25000)


mall = ShoppingMall([shop1, shop2, shop3])


mall.calculate_profit()
