# This is a sample Python script.

# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.


def return_largest_sum(array_digit_and_string):
    max_sum = 0
    for string in array_digit_and_string:
        digits = []
        for characters in string:
            if characters.isdigit():
                digits.append(int(characters))

        calculation = sum(digits)
        if sum(digits) > max_sum:
            max_sum = calculation
    return max_sum


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    arrayDigitAndString = ["dh7js4jf", "or2rjvn2w", "h1n36mfl", "a7e6fw", "vnd343jfj43"];
    print(return_largest_sum(arrayDigitAndString))

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
