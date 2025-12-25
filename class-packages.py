class Package:
    def __init__(self, number, sender, recipient, weight):
        self.number = number
        self.sender = sender
        self.recipient = recipient
        self.weight = weight


def main():
    print()
    user_input = int(input("How many packages do you want to create? ").strip())
    print()
    output = create_packages(user_input)

    print("-----------------------------------------------------")
    for package in output:
        print(f"Package {package.number} is from {package.sender} to {package.recipient} and it weighs {package.weight}")
    print("-----------------------------------------------------")
    print()


def create_packages(user_input):
    packages = []              

    for item_number in range(1, user_input + 1):
        sender = input(f"Package {item_number} sender: ").strip()
        recipient = input(f"Package {item_number} recipient: ").strip()
        weight = float(input(f"Package {item_number} weight: ").strip())
        package = Package(number=item_number, sender=sender, recipient=recipient, weight=weight)
        packages.append(package)

        print()  # just a blank line after each package is entered

    return packages


if __name__ == "__main__":
    main()
