# Implement a program that prompts the user for a date, anno Domini, in month-day-year order, formatted like 9/8/1636 or September 8, 1636, 
# and then outputs that same date in ISO 8601 format (year-month-day), formatted like 1636-09-08.
month_names = [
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

def convert_date():
    while True:
        try:

            date = input("Date: ").strip()

            # Check if the date is in month-day-year format
            if "/" in date:
                month, day, year = map(int, date.split("/"))
            else :

                # check for comma in the date string to ensure it's in "Month Day, Year" format
                if "," not in date:
                    raise ValueError
                
                # Check if the date is in "Month Day, Year" format
                month_name, day_year = date.split(" ", 1)
                day, year = map(int, day_year.replace(",", "").split())
                month = month_names.index(month_name) + 1

            # Validate the date
            if not (1 <= month <= 12):
                raise ValueError
            if not (1 <= day <= 31):
                raise ValueError
            if year < 1:
                raise ValueError
            

            break

        except (ValueError, IndexError):
            continue

    # Format the date in ISO 8601 format
    iso_date = f"{year:04d}-{month:02d}-{day:02d}"
    return iso_date

def main():
    
    iso_date = convert_date()
    print(iso_date)

if __name__ == "__main__":
    main()