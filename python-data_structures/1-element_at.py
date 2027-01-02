#!/usr/bin/python3
def element_at(my_list, idx):

    if idx < 0:
        return "Element at index {:d} is None".format(idx)
    elif idx >= len(my_list):
        return "Element at index {:d} is None".format(idx)
    else:
        return "Element at index {:d} is {}".format(idx, my_list[idx])
