# Simple Keyboard Logger (safe version)
# Logs keys typed in this program and saves them to a file

log_file = "key_log.txt"

print("Keyboard logger started.")
print("Type something (type 'exit' to stop).")

with open(log_file, "a") as file:
    while True:
        text = input("Enter text: ")

        if text.lower() == "exit":
            print("Logging stopped.")
            break

        file.write(text + "\n")

print("Keystrokes saved to", log_file)