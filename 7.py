name = input("Fayl nomi kiriting: ")

with open(name) as f:
    nums = f.read().split()

print(nums[0], nums[1], nums[-1], nums[-2])
