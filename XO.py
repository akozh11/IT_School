#первая цифра - строка
# вторая - колонка
# треть - фигурка
row_0 = [0,0,0]
row_1 = [0,0,0]
row_2 = [0,0,0]

while True:
    user_input = input('enter a number   ')
    row = int(user_input[0])
    col = int(user_input[1])
    figura = int(user_input[2])
    if row == 0 and  col == 0:
        row_0[0] = figura
    elif row == 0 and col == 1:
        row_0[1] = figura
    elif row == 0 and col == 2:
        row_0[2] = figura
    elif row == 1 and col == 0:
        row_1[0] = figura
    elif row == 1 and col == 1:
        row_1[1] = figura
    elif row == 1 and col == 2:
        row_1[2] = figura
    elif row == 2 and col == 0:
        row_2[0] = figura
    elif row == 2 and col == 1:
        row_2[1] = figura
    elif row == 2 and col == 2:
        row_2[2] = figura
    else:
        print('invalid input')
    print(row_0)
    print(row_1)
    print(row_2)