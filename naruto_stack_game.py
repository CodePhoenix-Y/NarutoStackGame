# Naruto Stack C# Naruto Stack Clone Game - by CodePhœnix Yathresh

stack = []

def summon_clone(clone_name):
    stack.append(clone_name)
    print(f"\n🌀 Naruto summons [ {clone_name} ]")
    print("Current clones:", stack)

def vanish_clone():
    try:
        peek = stack[-1]
        stack.pop()
        print(f"\n💨 Shadow {peek} vanished in smoke!")
    except IndexError:
        print("\n⚠️ Chakra Depleted: No clones left!")

def peek_clone():
    try:
        peek = stack[-1]
        print(f"\n👁️ Top clone is: {peek}")
    except IndexError:
        print("\n⚠️ No clones to peek at!")

def show_menu():
    print("\n=== Naruto Stack Clone Game ===")
    print("1. Summon Clone")
    print("2. Vanish Clone")
    print("3. Peek Clone")


stack = []

def summon_clone(clone_name):
    stack.append(clone_name)
    print(f"\n🌀 Naruto summons [ {clone_name} ]")
    print("Current clones:", stack)

def vanish_clone():
    try:
        peek = stack[-1]
        stack.pop()
        print(f"\n💨 Shadow {peek} vanished in smoke!")
    except IndexError:
        print("\n⚠️ Chakra Depleted: No clones left!")

def peek_clone():
    try:
        peek = stack[-1]
        print(f"\n👁️ Top clone is: {peek}")
    except IndexError:
        print("\n⚠️ No clones to peek at!")

def show_menu():
    print("\n=== Naruto Stack Clone Game ===")
    print("1. Summon Clone")
    print("2. Vanish Clone")
    print("3. Peek Clone")
