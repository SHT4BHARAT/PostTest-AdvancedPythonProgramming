class FileRead:
    def __init__(self):
        self.filename = input("Enter the File Name: ")

    def openFile(self):
        try:
            with open(self.filename, "r") as f:
                lines = f.readlines()
            if not lines:
                print("File is empty!")
            else:
                print(len(lines))

        except FileNotFoundError:
            print("File does not exist!")
            
        finally:
            print("Operation complete!")

fr = FileRead()
fr.openFile()
