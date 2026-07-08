# with open("file.txt") as file:
#     file.read()\

# try:
#     file = open("file.txt")
#     dictionary = {"key": "value"}
# except FileNotFoundError:
#     open("file.txt", mode = "w")
# except TypeError:
#     print("I don't think that's right")
# except KeyError as error_message:
#     print(f"The key {error_message} does not exist.")
# else:
#     content = file.read()
# # finally:
# #     file.close()
# finally:
#     raise KeyError("This is an error I made up")

height = float(input("What is your height? "))
weight = int(input("What is your weight? "))

if height > 3:
    raise ValueError("Human height should not be over 3 meters.")
bmi = weight/(height*height)
print(bmi)

