def main():
    months = [ 
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]

    while True:
        date = input("Date: ").strip()

        if "/" in date:
            try:
                month, day, year = date.split("/")
                month = int(month)
                day = int(day)
                year = int(year)

                if 1 <= month <= 12 and 1 <= day <= 31:
                    print(f"{year}-{month:02}-{day:02}")
                    break
            except ValueError:
                pass

        elif "," in date:
            try:
                month_day, year = date.split(",")
                year = int(year.strip())

                month_name, day = month_day.split()
                day = int(day)

                if month_name in months and 1 <= day <= 31:
                    month = months.index(month_name) + 1
                    print(f"{year}-{month:02}-{day:02}")
                    break
            except ValueError:
                pass

if __name__ == "__main__":
    main()


