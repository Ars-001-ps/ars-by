class Customer:
    def get_discount(self, order_total):
        pass
  
class DiscountCalculator:
    def calculate_discount(self, customer, order_total):
       return customer.get_discount(order_total)      

class RegularCustomer(Customer):
    def get_discount(self, order_total):
        return order_total * 0.05  


class VIPCustomer(Customer):
    def get_discount(self, order_total):
        return order_total * 0.15  



class NewCustomer(Customer):
    def get_discount(self, order_total):
        return order_total * 0.02  


regular = RegularCustomer()
vip = VIPCustomer()
new = NewCustomer()

calc = DiscountCalculator()

order_total = 1000

print(f"Скидка для regular: {calc.calculate_discount(regular, order_total)}")
print(f"Скидка для VIP: {calc.calculate_discount(vip, order_total)}")
print(f"Скидка для new: {calc.calculate_discount(new, order_total)}")







        
