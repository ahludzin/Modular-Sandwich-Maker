import data
from sandwich_maker import SandwichMaker
from cashier import Cashier


# Make an instance of other classes here
resources = data.resources
recipes = data.recipes
sandwich_maker_instance = sandwich_maker_instance = SandwichMaker(resources)
cashier_instance = cashier_instance = Cashier()

def main():
    ###  write the rest of the codes ###
    options = list(recipes.keys())
    while True:
        choice = input(f"What would you like? ({'/'.join(options)}): ").strip().lower()
        if choice == "off":
            break
        if choice == "report":
            for k, v in sandwich_maker_instance.machine_resources.items():
                print(f"{k}: {v}")
            continue
        if choice not in recipes:
            print("Invalid selection.")
            continue

        order = recipes[choice]
        if not sandwich_maker_instance.check_resources(order["ingredients"]):
            continue

        inserted = cashier_instance.process_coins()
        if cashier_instance.transaction_result(inserted, order["cost"]):
            sandwich_maker_instance.make_sandwich(choice, order["ingredients"])

if __name__=="__main__":
    main()