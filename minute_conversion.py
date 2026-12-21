def convert_to_minutes(minutes):
    return minutes * 60

duration = int(input("Enter the number of minutes u wanna convert to seconds: "))
output = convert_to_minutes(duration)

print(f"{output} seconds")