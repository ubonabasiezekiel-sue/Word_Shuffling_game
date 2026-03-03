import random
# random.seed()
# number = random.random()

# number1 = random.randint(1, 100)

# number2 = random.randrange

# print(number)

name = ['gabriel', 'michael', 'ignatius', 'victory']

count = 0
for i in name:
    nam = list(i)
    random.shuffle(nam)
    new = ''.join(nam)
    print(f"{new}")
    answer = input('Guess the original answer: ')
    
    if answer == i:
        print('Correct')
        count = count + 1
    else:
        print('Incorrect')
print(count)