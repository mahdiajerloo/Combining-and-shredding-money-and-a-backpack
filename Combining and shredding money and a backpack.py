# Exercises: Money Combinations, Making Change, and Knapsack
# A beginner-friendly version without the greedy algorithm


def get_coin_options(total):
    # Find all possible combinations using 10, 5, 2, and 1 unit coins.
    options = []
    ten_coin = 0

    while ten_coin * 10 <= total:
        five_coin = 0

        while ten_coin * 10 + five_coin * 5 <= total:
            two_coin = 0

            while ten_coin * 10 + five_coin * 5 + two_coin * 2 <= total:
                one_coin = total - ten_coin * 10 - five_coin * 5 - two_coin * 2
                options.append([ten_coin, five_coin, two_coin, one_coin])
                two_coin = two_coin + 1

            five_coin = five_coin + 1

        ten_coin = ten_coin + 1

    return options


def show_combinations():
    print("\n--- Exercise 1: Money Combinations ---")
    money = int(input("Enter an amount: "))

    if money < 0:
        print("Invalid amount.")
    else:
        options = get_coin_options(money)
        print("Possible combinations:")

        for option in options:
            print("10-unit coins:", option[0],
                  "5-unit coins:", option[1],
                  "2-unit coins:", option[2],
                  "1-unit coins:", option[3])

        print("Total number of combinations:", len(options))


def find_smallest_change():
    print("\n--- Exercise 2: Making Change ---")
    money = int(input("Enter an amount: "))

    if money < 0:
        print("Invalid amount.")
    else:
        options = get_coin_options(money)
        best_option = options[0]
        best_number = best_option[0] + best_option[1] + best_option[2] + best_option[3]

        place = 1
        while place < len(options):
            this_option = options[place]
            this_number = this_option[0] + this_option[1] + this_option[2] + this_option[3]

            if this_number < best_number:
                best_number = this_number
                best_option = this_option

            place = place + 1

        print("Number of coins:", best_number)
        print("10-unit coins:", best_option[0])
        print("5-unit coins:", best_option[1])
        print("2-unit coins:", best_option[2])
        print("1-unit coins:", best_option[3])


def solve_bag():
    print("\n--- Exercise 3: Knapsack Problem ---")
    number_of_items = int(input("How many items do you have? "))

    if number_of_items < 0:
        print("Invalid number of items.")
        return

    weights = []
    values = []

    for place in range(number_of_items):
        print("Enter information for item", place + 1)
        item_weight = int(input("Weight: "))
        item_value = int(input("Value: "))
        weights.append(item_weight)
        values.append(item_value)

    bag_capacity = int(input("Enter the bag capacity: "))

    if bag_capacity < 0:
        print("Invalid capacity.")
        return

    highest_value = 0
    saved_weight = 0
    saved_items = []

    # The total number of possible selections is found by multiplying by 2.
    case_count = 1
    for place in range(number_of_items):
        case_count = case_count * 2

    # Each number represents one possible selection of items.
    for case_number in range(case_count):
        next_number = case_number
        weight_sum = 0
        value_sum = 0
        items_in_bag = []

        for place in range(number_of_items):
            if next_number % 2 == 1:
                weight_sum = weight_sum + weights[place]
                value_sum = value_sum + values[place]
                items_in_bag.append(place + 1)

            next_number = next_number // 2

        if weight_sum <= bag_capacity and value_sum > highest_value:
            highest_value = value_sum
            saved_weight = weight_sum
            saved_items = items_in_bag

    print("Highest total value:", highest_value)
    print("Total weight of selected items:", saved_weight)
    print("Selected item numbers:", saved_items)


# Run all three exercises one after another.
show_combinations()
find_smallest_change()
solve_bag()
