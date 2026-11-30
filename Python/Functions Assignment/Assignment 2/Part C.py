# Q31
def calculate_bill(price, quantity):
    return price * quantity

print("Total Bill :", calculate_bill(50, 3))

# Q32
def convert_time(total_minutes):
    hours = total_minutes // 60
    remaining_minutes = total_minutes % 60
    return (f"Expected hours {hours} | Expected remaining minutes {remaining_minutes}")
print(convert_time(135))

# Q33
def calculate_marks(mark_1, mark_2, mark_3):
    total = mark_1 + mark_2 + mark_3
    average = total / 3
    return total, average

t1, a1 = calculate_marks(70, 80, 90)
print("Total:", t1, "| Average:", a1)

# Q34
def calculate_final_price(price, discount):
    discount_amount = price * discount / 100
    final_price = price - discount_amount
    return (f" Expected discount {discount_amount} | Expected final price {final_price}")

print(calculate_final_price)


