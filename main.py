def get_days():
    while True:
        try:
            count = int(input("how many days are in between your next payment? "))
            if count < 1:
                print("Please enter a valid number!")
            else:
                return count
        except ValueError:
            print("Only enter numbers!")
def get_price():
    while True:
            try:
                 price = float(input("what is the cost of your subscription? "))
                 return price
            except ValueError:
                print("please enter a valid number!")
print("Subscription tracker starting...")
sub_names = []
cost_prices = []
day_counts = []
total_yearly_cost = []
try:
    with open("subscriptions.txt", "r") as file:
        for line in file:
           line = line.strip().split(",")
           n = line[0]
           p = float(line[1])
           d = int(line[2])
           sub_names.append(n)
           cost_prices.append(p)
           day_counts.append(d)
except FileNotFoundError:
    pass
answer = "yes"
while answer in ["yes", "y"]:
    name = input("What is the name of your subscription? ")
    price = get_price()
    count = get_days()
    sub_names.append(name)
    cost_prices.append(price)
    day_counts.append(count)
    answer = input("Do you want to add another subscription? (yes/no) ") .lower()
with open("subscriptions.txt", "w") as file:
    for n, p, d in zip(sub_names , cost_prices , day_counts):
        file.write(n + "," + str(p) + "," + str(d) + "\n")
for sub_name , cost_price , day_count in zip(sub_names , cost_prices , day_counts):
    payments_per_year = 365/day_count
    yearly_cost = (cost_price * payments_per_year)
    total_yearly_cost.append(yearly_cost)
    print(sub_name , "costs" , cost_price , "every" , day_count , "days", "you have a total of", round(payments_per_year , 2) , "payments per year", "the yearly cost is", round(yearly_cost , 2))
    if yearly_cost > 500:
        print("Very expensive subscription, consider cancelling it")
    elif yearly_cost > 50:
        print("This subscription is moderately priced")
    else:
        print("This subscription is very cheap")
print("the total yearly costs for all of your subscriptions will be" , round(sum(total_yearly_cost) , 2))
