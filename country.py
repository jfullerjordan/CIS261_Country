# Jordan Fuller
# CIS261 Object Oriented Computer Programming I
# Week 4 Lab 2: Country

def display_menu():
    print("The Country List Program\n")
    print("COMMAND MENU")
    print("view - View a country")
    print("add  - Add a country")
    print("del  - Delete a country")
    print("exit - Exit program")

def seed_countries():
    # Prepopulate dictionary with at least three countries
    return {
        "US": "United States",
        "CA": "Canada",
        "MX": "Mexico"
    }

def view_country(countries):
    for code in countries:
        print(code)
    code = input("\nEnter country code: ").upper()
    if code in countries:
        print(f"Country name: {countries[code]}")
    else:
        print("There is no country with that code.")

def add_country(countries):
    code = input("Enter country code: ").upper()
    if code in countries:
        print("That country code already exists.")
    else:
        name = input("Enter country name: ")
        countries[code] = name
        print(f"{name} was added.")

def delete_country(countries):
    code = input("Enter country code: ").upper()
    if code in countries:
        name = countries.pop(code)
        print(f"{name} was deleted.")
    else:
        print("There is no country with that code.")

def main():
    countries = seed_countries()
    display_menu()

    while True:
        print()
        command = input("Command: ").lower()
        if command == "view":
            view_country(countries)
        elif command == "add":
            add_country(countries)
        elif command == "del":
            delete_country(countries)
        elif command == "exit":
            print("Bye!")
            break
        else:
            print("Not a valid command. Please try again.")

if __name__ == "__main__":
    main()
