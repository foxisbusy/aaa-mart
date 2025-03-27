from pyinputplus import inputMenu, inputYesNo, inputInt, inputStr, inputFloat, inputCustom
from tabulate import tabulate
from art import tprint
from datetime import datetime
from math import floor
from json import dumps, load
from os.path import exists
from random import randint
from inspect import stack


password = 'i<3melvin'
back = ['Go back to main menu'], ['Go back to previous selection'], ['To go back to previous selection, enter "0"'], \
        ['To go back to previous selection (administrative management), enter "0"']
main = ['Buy groceries', 'View cart', 'Make payment', 'Administrative Management']
categories = ['Dairy', 'Packaged Goods', 'Canned Goods', 'Condiments/Sauces', 'Drinks & Beverages']
info = ['Category', 'Product', 'Amount', 'Price($)']
options = ['Add product', 'Remove product', 'Make payment']
table = ['Number', 'Product', 'Price($)']
choices = ['Add product', 'Remove product', 'Change price']
addition = []
header = ['Quantity', 'Item', 'Price($)']
entry_make_payment = ['']
products = {categories[0]: [['Milk', 2.30],
                            ['Butter', 4.50],
                            ['Eggs', 3.40],
                            ['Cheese Slices', 3.15],
                            ['Evaporated Milk Creamer', 1.40],
                            ['Milo', 12.50],
                            ['Biscuits', 5.30],
                            ['Yogurt', 0.95]],
            categories[1]: [['Bread', 2.70],
                            ['Cereal', 7.00],
                            ['Crackers', 3.10],
                            ['Chips', 2.60],
                            ['Raisin', 2.10],
                            ['Nuts', 2.00],
                            ['Green Bean', 1.05],
                            ['Barley', 1.05]],
            categories[2]: [['Tomato', 1.45],
                            ['Button Mushroom', 1.15],
                            ['Baking Bean', 1.35],
                            ['Tuna Fish', 1.45],
                            ['Kernel Corn', 1.25],
                            ['Sardine Fish', 1.10],
                            ['Chicken Luncheon Meat', 1.95],
                            ['Pickled Lettuce', 0.95]],
            categories[3]: [['Fine Salt', 0.80],
                            ['Sea Salt Flakes', 1.30],
                            ['Chicken Stock', 3.15],
                            ['Chilli Sauce', 2.65],
                            ['Oyster Sauce', 4.50],
                            ['Sweet Soy Sauce', 3.75],
                            ['Tomato Ketchup', 3.20],
                            ['Sesame Oil', 4.95]],
            categories[4]: [['Green Tea Canned 330ML', 15.00],
                            ['Blackcurrant Ribena 330ML', 31.00],
                            ['100 Plus 24 Cans', 15.00],
                            ['Orange Cordial 2Litre', 3.90],
                            ['Mineral Water 24 x 600ML', 7.00],
                            ['Pineapple Juice', 0.80],
                            ['Nescafe Coffee', 9.90],
                            ['Coke 24 Cans', 12.40]]
            }

cart = {info[0]: [],
        info[1]: [],
        info[2]: [],
        info[3]: []}

receipt_body = {header[0]: [],
                header[1]: [],
                header[2]: []}


def yes_no_back(action):
    action = action.lower()
    if action != 'yes' and action != 'no' and action != 'y' and action != 'n' and action != '0':
        raise Exception(f"'{action}' is not a valid yes/no/0 response.")
    return


def administrative_management():
    authorization = input(f'{back[2][0]}\nEnter the key:')
    if authorization == '0':
        loop()
    elif authorization == password:
        administrative_clearance(authorization)
    else:
        print('Invalid key.\nReturning to main menu...')
        loop()


def administrative_clearance(authorization):
    with open('products.txt') as products_file:
        unloaded_products = load(products_file)
        products_file.close()

    action = inputMenu(choices+back[0], numbered=True)
    if action == back[0][0]:
        loop()

    category_selection = inputMenu(categories+back[1], numbered=True, prompt='Please select one of the categories:\n')

    if category_selection == back[1][0]:
        administrative_clearance(authorization)

    if action == choices[0]:
        ids = [id + 1 for id in range(len(unloaded_products[category_selection]))]
        print(tabulate(unloaded_products[category_selection], showindex=ids, tablefmt="psql", headers=table, floatfmt=".2f"))

        new_item = inputStr(prompt=f'{back[3][0]}\nEnter product name: ')
        new_item = new_item.title()
        if new_item == '0':
            administrative_clearance(authorization)

        for existing_item in range(5):
            for a in unloaded_products[categories[existing_item]]:
                if new_item == a[0]:
                    print(f'{new_item} already exists in {categories[existing_item]}!')
                    print('Returning back to last save point...')

                    administrative_clearance(authorization)
        for existing_item in range(5):
            for a in unloaded_products[categories[existing_item]]:
                if new_item not in a[0]:

                    new_price = inputFloat(prompt=f'{back[3][0]}\nEnter product price: ')
                    if new_price == 0:
                        administrative_clearance(authorization)

                    addition_confirmation = inputYesNo(
                        prompt=f'The product you wish to add is {new_item}, priced at ${new_price:.2f}.\nEnter y to confirm.')

                    if addition_confirmation.startswith('y'):
                        addition.extend([new_item, new_price])

                        with open('products.txt') as retrieve:
                            unloaded = load(retrieve)
                            retrieve.close()

                        unloaded[category_selection].append(addition)

                        with open('log.txt', 'a') as update:
                            update.write(f'\n[{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}] {new_item} has been added at the price of ${new_price:.2f}.')
                            update.close()
                        with open('products.txt', 'w') as update:
                            update.write(dumps(unloaded))
                            update.close()
                        addition.clear()

                        administrative_clearance(authorization)

                    else:
                        print('Returning back to last save point...')
                        administrative_clearance(authorization)

    elif action == choices[1]:
        with open('products.txt') as retrieve:
            unloaded = load(retrieve)
            retrieve.close()

        ids = [id + 1 for id in range(len(unloaded_products[category_selection]))]
        print(tabulate(unloaded_products[category_selection], showindex=ids, tablefmt="psql", headers=table, floatfmt=".2f"))

        item = inputInt(prompt=f'{back[3][0]}\nSelect a product.', min=0, max=len(unloaded_products[category_selection])) - 1

        removed_index = unloaded_products[category_selection][item][0]

        if item == -1:
            administrative_clearance(authorization)

        subtraction_confirmation = inputYesNo(prompt='You are about to remove a product. Are you sure?')

        if subtraction_confirmation.startswith('y'):
            unloaded[category_selection].pop(item)
            with open('products.txt', 'w') as update:
                update.write(dumps(unloaded))
                update.close()

            with open('log.txt', 'a') as update:
                update.write(f'\n[{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}] {removed_index} has been removed.')
                update.close()
            administrative_clearance(authorization)
        else:
            print('Returning back to administrative management site...')
            administrative_clearance(authorization)

    elif action == choices[2]:
        while True:
            with open('products.txt') as retrieve:
                unloaded = load(retrieve)
                retrieve.close()

            ids = [id + 1 for id in range(len(unloaded_products[category_selection]))]
            category_selection = categories.index(category_selection)
            print(tabulate(unloaded_products[categories[category_selection]], showindex=ids, tablefmt="psql", headers=table, floatfmt=".2f"))

            item = inputInt(prompt=f'{back[3][0]}\nSelect a product.', min=0, max=len(unloaded[categories[category_selection]])) - 1
            if item == -1:
                administrative_clearance(authorization)
            while True:
                new_price = inputFloat(prompt=f'{back[2][0]}\nWhat price you want?')
                if new_price == 0:
                    break

                change_confirmation = inputYesNo(prompt='You are about to change a product price. Are you sure?')
                if change_confirmation.startswith('y'):
                    unloaded[categories[category_selection]][item][1] = new_price

                    with open('products.txt', 'w') as update:
                        update.write(dumps(unloaded))
                        update.close()
                    with open('log.txt', 'a') as update:
                        update.write(f'\n[{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}] Price of {unloaded[categories[category_selection]][item][0]} has been changed to ${new_price:.2f}.')
                        update.close()
                    administrative_clearance(authorization)
                else:
                    print('Returning back to administrative management site...')
                    administrative_clearance(authorization)



def existence():
    if not exists('products.txt'):
        with open('products.txt', 'w') as convert:
            convert.write(dumps(products))
            convert.close()

    if not exists('members.txt'):
        with open('members.txt', 'w') as members:
            members.write('{}')
            members.close()

    if not exists('log.txt'):
        with open('log.txt', 'w') as log:
            log.write(f'[{datetime.now().strftime("%Y-%m-%d %H:%M:%S")} The log has been created.]')
            log.close()


def main_menu():
    existence()
    tprint('AAA     MART', 'big')
    loop()


def loop():
    while True:
        menu = inputMenu(main, numbered=True, prompt='Select an option: \n')
        if menu == main[0]:
            buy_groceries()
        elif menu == main[1]:
            view_cart()
        elif menu == main[2]:
            make_payment()
        else:
            administrative_management()

        leave = inputYesNo(prompt='You have reached the end, would you like to exit?')
        if leave.startswith('y'):
            print('Thank you for shopping with us!')
            break


def buy_groceries():
    with open('products.txt') as products_file:
        unloaded_products = load(products_file)
        products_file.close()

    while True:
        category_selection = 0
        if stack()[1].function == 'loop':
            category_selection = inputMenu(categories + back[0], numbered=True, prompt='Select one of the categories: \n')

        elif stack()[1].function == 'view_cart':
            category_selection = inputMenu(categories + back[1], numbered=True, prompt='Select one of the categories: \n')

        if category_selection == back[0][0]:
            loop()

        elif category_selection == back[1][0]:
            view_cart()

        while True:
            sorting_selection = inputInt(prompt=f'Select a viewing order of grocery list: \n1. Alphabetical\n2. Ascending\n3. {back[1][0]}\n', min=1, max=3)
            if sorting_selection == 3:
                break

            sort = sorted(unloaded_products[category_selection], key=lambda alphabetical: alphabetical[sorting_selection - 1])
            ids = [id + 1 for id in range(len(sort))]
            print(tabulate(sort, showindex=ids, headers=table, tablefmt="psql", floatfmt=".2f"))

            while True:
                item = inputInt(prompt=f'{back[2][0]}\nSelect a product to add to cart: ', min=0, max=len(sort)) - 1
                if item == -1:
                    break

                while True:
                    quantity = inputInt(prompt=f'{back[2][0]}\nSelect a quantity for {sort[item][0]}: ', min=0)
                    if quantity == 0:
                        break

                    product = sort[item][0]
                    price = round((float(sort[item][1]) * quantity), 2)

                    print(f'{quantity} {product} has been added to cart!')

                    if product in cart[info[1]]:

                        position = cart[info[1]].index(product)
                        cart[info[2]][position] = cart[info[2]][position] + quantity
                        cart[info[3]][position] = round(cart[info[3]][position] + price, 2)

                    else:
                        cart[info[0]].append(category_selection)
                        cart[info[1]].append(product)
                        cart[info[2]].append(quantity)
                        cart[info[3]].append(price)

                    view_cart()


def view_cart():
    ids = [id + 1 for id in range(len(cart[info[0]]))]
    print(tabulate(cart, headers=cart.keys(), showindex=ids, tablefmt="psql", floatfmt=".2f"))

    if not cart[info[2]]:
        if stack()[1].function == 'loop':
            print('There is nothing in cart!\nReturning back to last save point...\n')
            loop()
        elif stack()[1].function == 'view_cart':
            print('There is nothing in cart!\n')
            pass

    option = inputMenu(options+back[0], numbered=True)

    if option == options[0]:
        buy_groceries()

    elif option == options[1]:
        while True:
            values = list(cart.values())[0]
            remove = inputInt(prompt=f'{back[2][0]}\nSelect a product that you wish to remove: ', max=len(values), min=0) - 1
            if remove == -1:
                view_cart()

            while True:
                if cart[info[2]][remove] > 1:
                    amount = inputInt(prompt=f'{back[2][0]}\nSelect a quantity to remove for {cart[info[1]][remove]}: ', max=cart[info[2]][remove], min=0)
                    if amount == 0:
                        break

                    if (cart[info[2]][remove] - amount) == 0:
                        print(f'{amount} {cart[info[1]][remove]} has been removed from cart!\n')
                        for number in range(4):
                            cart[info[number]].pop(remove)

                    else:
                        cart[info[3]][remove] = round(cart[info[3]][remove] - (amount * (cart[info[3]][remove] /
                                                                                             cart[info[2]][remove])), 2)
                        cart[info[2]][remove] -= amount
                        print(f'{amount} {cart[info[1]][remove]} has been removed from cart!\n')


                else:
                    print(f'1 {cart[info[1]][remove]} has been removed from cart!\n')
                    for number in range(4):
                        cart[info[number]].pop(remove)

                view_cart()

    elif option == options[2]:
        make_payment()

    elif option == back[0][0]:
        loop()