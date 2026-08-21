def check_battery_data(data):
    required_fields = [
        "product_name",
        "manufacturer",
        "model",
        "capacity_kwh",
        "battery_type",
    ]

    missing = []

    for field in required_fields:
        if not data.get(field):
            missing.append(field)

    return missing


def main():
    print("=== SmithFlow Battery Compliance Assistant ===")
    print()

    battery = {
        "product_name": input("Product name: "),
        "manufacturer": input("Manufacturer: "),
        "model": input("Model: "),
        "capacity_kwh": input("Capacity (kWh): "),
        "battery_type": input("Battery type: "),
    }

    missing = check_battery_data(battery)

    print()
    print("=== Compliance Check ===")

    if missing:
        print("Status: INCOMPLETE")
        print("Missing information:")

        for field in missing:
            print(f"- {field}")
    else:
        print("Status: COMPLETE")
        print("All required fields are present.")


if __name__ == "__main__":
    main()
