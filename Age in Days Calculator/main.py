print("---Age in Days Calculator---")

age_years = int(input("Enter your age in years: "))

age_days = age_years * 365
age_months = age_years * 12
age_weeks = age_years * 52
age_hours = age_years * 8760

print(f"You are {age_months} months old")
print(f"You are {age_weeks} weeks old")
print(f"You are {age_days} days old")
print(f"You are {age_hours} hours old")


