# sales = []
# def display_menu():
#     print("1.Add sales")
#     print("2.view sales")
#     print("3.view total and avg")
#     print("4.highest and lowest")
#     print("5.sort")
#     print("6.search sales")
#     print("7.generate business insights")
#     print("8.monthly summary")
#     print("9.backup the data")
#     print("10.clear")

# def add_sales():  # add sales
#     for i in range(1, 11):
#         #sales.append(i)
#         amount = float(input("enter the amount"))
#         sales.append(amount)
#     print("amount added sucessfully")

# def view_sales():
#     print(sales)

# def view_total():
#     total = sum(sales)
#     average = total / len(sales)
#     print("total sales: ", total)
#     print("average sales: ", average)

# def highest_lowest():
#     print(f"highest_sales: {max(sales)}")
#     print(f"lowest_sales: {min(sales)}")

# def sort_sales():
#     order = input("enter the sort by a and d")
#     if order == "a":
#         print(sorted(sales))
#     elif order == "d":
#         print(sorted(sales,reverse=True))


# def sales_amount():
#     amount = float(input("enter amount to search"))
#     if amount in sales:
#         index = sales.index(amount)
#         print(f"sales of {amount} is found at the position {index}")


# def business_insights():
#     total = sum(sales)
#     average = total / len(sales)
#     print(f"highest_sales: {max(sales)}")
#     print(f"lowest_sales: {min(sales)}")
#     total_above_average = len([s for s in sales if s > average])
#     above_average_data = [s for s in sales if s > average]
#     total_below_average = len([s for s in sales if s < average])
#     below_average_data = [s for s in sales if s < average]
#     growth = sales[-1] - sales[0] / sales[0] * 100 if sales[0] != 0 else 0

#     print(business_insights)
#     print(total)
#     print(average)
#     print(f"total_above_average {total_above_average}")
#     print(f"total_below_average {total_below_average}")
#     print(f"above_average_data{above_average_data}")
#     print(f"below_average_data{below_average_data}")
#     #print(below_average_data)
#     print(growth)
#     if growth > 0:
#         print("business is growing")
#     elif growth < 0:
#         print("sales is decreasing")
#     else:
#         print("business is stagnant")


# def Monthly_summary_report():
#     total_days = len(sales)
#     total_sales = sum(sales)
#     avg = total_sales / total_days
#     highest_sales_day = sales.index(max(sales)) + 1
#     lowest_sales_day = sales.index(min(sales)) + 1
#     monthly_sorted_sales = sorted(sales, reverse=True)
#     top_3_sales = monthly_sorted_sales[:3]
#     last_3_sales = monthly_sorted_sales[-3:]
#     print("Montly summary:")
#     print(f"total sales record:{total_days}")
#     print(f"total sales:{total_sales}")
#     print(f"average sales{avg}")
#     print(f"highest sale:{highest_sales_day}")
#     print(f"lowest sale:{lowest_sales_day}")
#     print(f"top 3 sales:{top_3_sales}")
#     print(f"last 3 sales{last_3_sales}")
# def backup_data():
#     backup_list = sales.copy()
#     print("backup created")
# def clear_data():
#     confirm = input("do you want to clear?[y/n]")
#     if confirm.lower() == "y":
#         sales.clear()
#         print("data cleared successfully")
#     else:
#         print("clear operation cancelled")
# while (True):
#     display_menu()
#     select = input("enter your choice:")
#     if select == "1":
#         add_sales()
#     elif select == "2":
#         view_sales()
#     elif select == "3":
#         view_total()
#     elif select == "4":
#         highest_lowest()
#     elif select == "5":
#         sort_sales()
#     elif select == "6":
#         sales_amount()
#     elif select == "7":
#         business_insights()
#     elif select == "8":
#         Monthly_summary_report()
#     elif select == "9":
#         backup_data()
#     elif select == "10":
#         clear_data()
#     else:
#         exit()


ls=[1,2,3,4,5,]
search = int(input("Enter the contact to update:"))
update = int(input("Enter the updating phone number:"))
if search in ls:
    ind=ls.index(search)
    ls[ind]=update
print(ls)
