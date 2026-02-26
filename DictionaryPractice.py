import pprint
dictionary = {}

class Style():
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    RESET = '\033[0m'

def search_dictionary(key):
    if key in dictionary:
        print(f'{key} found with a value of {dictionary[key]}')
    else: 
        print(f'{key} not found in the dictionary.')


def add_to_dictionary():
    print('Enter the key to add to the dictionary')
    key_to_add = input()
    print('Enter the value of the key')
    value_to_add = input()
    dictionary[key_to_add] = value_to_add
    print(f'Added {key_to_add} with value {value_to_add} to the dictionary.')

def remove_from_dictionary():
    print('Enter the key you wish to remove from the dictionary')
    key_to_remove = input()
    if key_to_remove in dictionary:
        del dictionary[key_to_remove]
        print(f'Removed {key_to_remove} from the dictionary.')
    else:
        print(f'{key_to_remove} not found in the dictionary. Cannot remove.')


while True:
    print('1. Search Dictionary')
    print('2. Add to Dictionary')
    print('3. Remove from Dictionary')
    print('4. Display Dictionary')
    print('5. Exit')
    choice = input('Enter your choice: ')

    if choice == '1':
        print('Enter the key to search here:')
        key_to_search = input()
        search_dictionary(key_to_search)

    elif choice == '2':
        add_to_dictionary()

    elif choice == '3':
        remove_from_dictionary()

    elif choice == '4':
        print('Displaying the Dictionary:')
        print("\n".join(f"{Style.RED}{k}{Style.RESET}: {Style.YELLOW}{v}{Style.RESET}" for k, v in dictionary.items()))
        #pprint.pprint(dictionary, indent=4)

    elif choice == '5':
        print('Exiting the program. Goodbye!')
        break
    else:
        print('Invalid choice. Please try again.')