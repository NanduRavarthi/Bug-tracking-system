bugs = []

def add_bug():
    bug = input("Enter bug description: ")
    bugs.append(bug)
    print("Bug added!")

def view_bugs():
    for i, bug in enumerate(bugs):
        print(i+1, bug)

while True:
    print("\n1 Add Bug")
    print("2 View Bugs")
    print("3 Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_bug()
    elif choice == "2":
        view_bugs()
    elif choice == "3":
        break
