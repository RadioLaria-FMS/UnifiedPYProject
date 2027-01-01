def save_output(output):
    try:
        choice = input("Do you want to save the output? (y/n): ").strip().lower()
    except (EOFError, KeyboardInterrupt):
        print("\nSave cancelled.")
        return

    if choice == "y":
        try:
            filename = input("Enter file name: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nSave cancelled.")
            return
        if not filename:
            print("File name cannot be empty.")
            return
        if not filename.lower().endswith(".txt"):
            filename += ".txt"

        with open(filename, "w", encoding="utf-8") as file:
            file.write(str(output))

        print(filename, "Saved successfully!")