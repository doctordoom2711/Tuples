def multiply_tuple_elements():
    user_input = input("Enter numbers separated by commas: ")
    number_tuple = tuple(int(num.strip()) for num in user_input.split(','))

    product = 1
    for num in number_tuple:
        product *= num

    print("Product of tuple elements:", product)


multiply_tuple_elements()