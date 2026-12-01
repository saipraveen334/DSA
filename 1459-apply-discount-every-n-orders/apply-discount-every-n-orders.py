class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n 
        self.discount = discount 
        self.count = 0 
        self.getPrice = {}

        for pId , cost in zip(products , prices):
            self.getPrice[pId] = cost 
        

    def getBill(self, product: list[int], amount: list[int]) -> float:
        res = 0 
        self.count += 1

        for pId , amt in zip(product , amount):
            res += (self.getPrice[pId] * amt)

        if self.count == self.n:
            res = res * (( 100 - self.discount ) / 100.0)
            self.count = 0 
        
        return res


        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)