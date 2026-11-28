git config --global user.name "Akshay Budarapu"class FileManager:
    def __init__(self, filename):
        self.file = filename   # encapsulation

    def show(self):
        with open(self.file, "r") as f:
            print("\nFile Content:")
            print(f.read())

    def write(self):
        with open(self.file, "a") as f:   # FIXED
            data = input("Enter data: ")
            data2 = input("Enter more data: ")
            f.write(data + "\n")
            f.write(data2 + "\n")

    def append(self):
        with open(self.file, "a") as f:
            k = input("Enter new data: ")
            f.write(k + "\n")

    def tell(self):
        with open(self.file, "r+") as f:
            print("Cursor position:", f.tell())

    def action(self):
        with open(self.file, "r+") as f:
            data = f.read()
            print("Old Data:\n", data)
            f.seek(0, 2)
            k = input("Enter text: ")
            f.write("\n" + k)

    def delete(self):
        with open(self.file, "r") as f:
            lines = f.readlines()

        k = int(input("Enter line number to delete: ")) - 1

        if 0 <= k < len(lines):   # SAFE DELETE
            del lines[k]
        else:
            print("Invalid line number!")
            return

        with open(self.file, "w") as f:
            f.writelines(lines)

    def ar(self):
        with open(self.file, "a+") as f:
            k = input("Enter text: ")
            f.write("\n" + k)
            f.seek(0)
            print(f.read())

    def showline(self):
        with open(self.file, "r") as f:
            print(f.readlines())