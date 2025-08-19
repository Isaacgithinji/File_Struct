#Error Handling in Python
try: 
    with open("readme.md", "r", encoding = "utf-8", errors= "ignore") as file:
        data = file.read()
except FileNotFoundError: 
    print("File not found. Please check the file path.")   