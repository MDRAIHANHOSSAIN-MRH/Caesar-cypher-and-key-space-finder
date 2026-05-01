# write a program that takes from the user
# the length of the key
# the total number of combination in each slot of the key
# total number of combination in the whole key

import itertools

# key_length = input("Give me the length of the key")
number_of_key_combination = 26
key_combination = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
key_length = int(input("Give the secret key length"))
probable_key = ""


def total_no_keys():
    y = key_length
    x = number_of_key_combination
    return x ** y


def generate_probable_keys():
    probable_keys = []
    for combination in itertools.product(key_combination, repeat=key_length):
        probable_keys.append(''.join(combination))
    return probable_keys


print("This is the total key space size: ")
print(total_no_keys())
print("-------------------------------------------------------")

print("Total number of possible keys:", total_no_keys())
Probable_keys = generate_probable_keys()
print(Probable_keys)
print("Probable keys:")
for key in Probable_keys:
    print(key)
