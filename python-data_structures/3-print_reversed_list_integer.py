#!/usr/bin/python3
def print_reversed_list_integer(my_list=[]):

    new_list = list(reversed(my_list))
    print("{} \n".format(new_list))
print_reversed_list_integer([14,27,35,2])