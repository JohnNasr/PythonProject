import cafe_utils as cu
import cafe_classes as cc


def main():
    cafe = cc.Cafe()
    cafe.load("players.csv")
    current = None

    play = True
    while play:
        cu.display_options()
        choice = cu.get_players_choice()

        match choice:
            # case strings stop crashes when letters are typed
            case "1":       # Register
                name = input("Name: ")
                try:
                    credit = int(input("Add credits: "))
                    if credit <= 0:
                        raise ValueError("Please enter a valid number (>0)")
                    cafe.add_player(name, credit)
                    print("Registered")
                except ValueError as e:
                    print(e)

            case "2":       # Login
                name = input("Name: ")
                try:
                    current = cafe.find_player(name)
                    print(f"Welcome, {current.name}")
                except ValueError:
                    print("Please register first.")

            case "3":       # Add Credit
                if current is None:
                    print("Please Login first")
                else:
                    try:
                        amount = int(input("Amount: "))
                        if amount <= 0:
                            raise ValueError("Please enter a valid number >0")
                        current.add_credit(amount)
                        print(f"New Credit Balance: {current.balance}")
                    except ValueError as e:
                        print(e)

            case "4":       # Start Session
                if current is None:
                    print("Please login first.")
                elif current.name in cafe.sessions:
                    print("You can't start multiple sessions.")
                else:
                    try:
                        number = int(input("Please choose a station (1-5): "))
                        station = cafe.find_station(number)
                        hours = int(input("Hours: "))
                        if hours <= 0:
                            raise ValueError("Please enter valid hours")
                        session = cc.Session(current, station, hours)
                        if not session.is_affordable():
                            raise ValueError("Not enough credits")
                        station.start(current)
                        cafe.sessions[current.name] = session
                        print("Session started")
                    except ValueError as e:
                        print(e)

            case "5":       # End Session
                if current is None:
                    print("Please login first.")
                elif current.name not in cafe.sessions:
                    print("You don't have an active session.")
                else:
                    session = cafe.sessions.pop(current.name)
                    session.end()
                    print(session.receipt())

            case "6":       # Show Stations
                for station in cafe.stations:
                    print(station.status())

            case "7":       # End
                cafe.save("players.csv")
                print("Saved")
                play = False

            case _:     # Error prevention
                print("Unknown option.")


if __name__ == "__main__":
    main()