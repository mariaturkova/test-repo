# sales = [6, 10, 2, 2, 7]
# flag = True
# for i in range(len(sales) - 1):
#     print(i, sales[i], sales[i+1])
#     print(flag)
#     if sales[i + 1] <= sales[i]:
#         flag = False
#         print(flag)
#         break

# prices = [542,1110,768,650,1042,1028,882,1333]
# new_price, index = int(input()), int(input())

# prices[index] = new_price
# print(prices)

# product_name = input()
# products = {
#     'mango': 296,
#     'raspberry': 496,
#     'kiwi': 237,
#     'grape': 182
#     }

# print(products[product_name])

user = {"name": "Маша", "age": 28, "city": "Москва"}

removed = user.pop("name")
print(removed)
print(user)
