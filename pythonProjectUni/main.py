from datetime import date
import classes as cl

def main():
    print("Library Application")
    x = cl.Books("Harry Potter" , "JK Rowling" , "2000")
    print(x)

if __name__ == "__main__":
    main()

def days_overdue(due_date, return_date):
    """
    This is to track how many days the book return date was overdue
    """

    from datetime import date

    due = date.fromisoformat(str(due_date))
    returned = date.fromisoformat(str(return_date))


    late = (returned - due).days
    return max(late, 0)


# if __name__ == "__main__":
    # print(days_overdue(date(2026, 11, 12), date(2026, 11, 14)))