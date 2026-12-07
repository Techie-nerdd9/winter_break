TOTAL_SLOTS = 50
TOTAL_SLOTS = 50
slots = [None] * TOTAL_SLOTS


def free_count():
    return slots.count(None)


def enter(car):
    if free_count() == 0:
        print("Parking is full.")
        return
    spot = slots.index(None)
    slots[spot] = car
    print(f"Parked {car} at slot {spot + 1}. Free slots: {free_count()}")


def exit_car(car):
    if car not in slots:
        print("Vehicle not found.")
        return
    spot = slots.index(car)
    slots[spot] = None
    print(f"{car} exited slot {spot + 1}. Free slots: {free_count()}")


def show_free():
    print(f"Free slots: {free_count()}/{TOTAL_SLOTS}")


if __name__ == "__main__":
    while True:
        print("\n1. Enter  2. Exit  3. Free slots  4. Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            enter(input("Vehicle number: ").strip())
        elif choice == "2":
            exit_car(input("Vehicle number: ").strip())
        elif choice == "3":
            show_free()
        elif choice == "4":
            break
        else:
            print("Invalid choice.")

