months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
    ]
def main():
    try:
        date = input("Date: ")
        if ", " in date:
            month, day, year = date.split(", ")
            Day = int(day)
            if Day > 31:
                return main() 
        else:
            month, day, year = date.split("/")
            Month = int(month)
            Day = int(day)
            if Day > 31 or Month > 12:
                return main() 
            if Month < 10:
                month_index = (f"0{Month}")
                print(year, month_index, Day, sep="-")
                return
           
        MONTH = check_months(month)

        print(year, MONTH, Day, sep="-")
    except (TypeError, ValueError):
        return main()

def check_months(m):
    try:
        month_index = (months.index(m) + 1)
        if month_index > 12:
            return main()
        if month_index < 10:
            return f"0{month_index}"
        else:
            return month_index
    except (NameError, ValueError):
        return main()

main()