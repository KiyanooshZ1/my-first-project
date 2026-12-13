import random

#جدول بازی
table = [['    ','    ','    ','    '],
         ['    ','    ','    ','    '],
         ['    ','    ','    ','    '],
         ['    ','    ','    ','    ']]


#تابع چاپ جدول
def print_table():    
    for k in table:
        print(' | '.join(k))

#شروع بازی با دو عدد
for _ in range(2):
    column = random.choice(range(4))
    row = random.choice(range(4))
    while table[row][column] != '    ':
        column = random.choice(range(4))
        row = random.choice(range(4))
    table[row][column] = '   2'
print_table()

#تابع عدد جدید
def throw_num():
    empty = [(i,j) for i in range(4) for j in range(4) if table[i][j] == "    "]

    if not empty:
        return

    row , column = random.choice(empty)
    if random.random() < 0.9:
        table[row][column] = "   2"
    else:
        table[row][column] = "   4"


#حرکت جدول به بالا
def move_up():
    for j in range(4):
        column = [table[i][j] for i in range(4) if table[i][j] != '    ']
        updated_column = []
        x = 0
        while x < len(column):
            if x+1 < len(column) and column[x] == column[x+1]:
                num = int(column[x].strip()) * 2
                updated_column.append(f'{num:4d}')
                x += 2
            else:
                updated_column.append(column[x])
                x += 1
        updated_column += ['    '] * (4 - len(updated_column))
        for i in range(4):
            table[i][j] = updated_column[i]

#حرکت جدول به پایین
def move_down():
    for j in range(4):
        column = [table[i][j] for i in [3,2,1,0] if table[i][j] != '    ']
        updated_column = []
        x = 0
        while x < len(column):
            if x+1 < len(column) and column[x] == column[x+1]:
                num = int(column[x].strip()) * 2
                updated_column.append(f'{num:4d}')
                x += 2
            else:
                updated_column.append(column[x])
                x += 1
        updated_column += ['    '] * (4 - len(updated_column))
        for i in range(4):
            table[3-i][j] = updated_column[i]

#حرکت جدول به چپ
def move_left():
    for i in range(4):
        row = [x for x in table[i] if x != '    ']
        updated_row = []
        y = 0
        while y < len(row):
            if y+1 < len(row) and row[y] == row[y+1]:
                num = int(row[y].strip()) * 2
                updated_row.append(f'{num:4d}')
                y += 2
            else:
                updated_row.append(row[y])
                y += 1
        updated_row += ['    '] * (4 - len(updated_row))
        table[i] = updated_row

#حرکت جدول به راست
def move_right():
    for i in range(4):
        row = [x for x in table[i] if x != '    '][::-1]
        updated_row = []
        y = 0
        while y < len(row):
            if y+1 < len(row) and row[y] == row[y+1]:
                num = int(row[y].strip()) * 2
                updated_row.append(f'{num:4d}')
                y += 2
            else:
                updated_row.append(row[y])
                y += 1
        updated_row += ['    '] * (4 - len(updated_row))
        table[i] = updated_row[::-1]

#بررسی بردن
def check_win():
    for row in table:
        for cell in row:
            if cell.strip() == '2048':
                print('You won!!')
                return True
    return False

#بررسی باختن
def check_lose():
    for row in table:
        if '    ' in row:
            return False

    for i in range(4):
        for j in range(3):
            if table[i][j].strip() == table[i][j+1].strip():
                return False

    for i in range(3):
        for j in range(4):
            if table[i][j].strip() == table[i+1][j].strip():
                return False

    print('You lose!!')
    return True

#حلقه اصلی بازی
running = True
while running:
    old_table = [row[:] for row in table]

    movement = input('Move (w/a/s/d) _ q: ').lower()
    while movement not in ['w', 'a', 's', 'd' , 'q']:
        movement = input('Invalid Move! (w/a/s/d) - q: ').lower()

    if movement == 'q':
        print("you left the game!!")
        break

    if movement == 'w':
        move_up()
    elif movement == 's':
        move_down()
    elif movement == 'a':
        move_left()
    elif movement == 'd':
        move_right()


    if old_table == table:
        print('Invalid move!')
        continue       

    
    throw_num()
    print_table()

    if check_win() or check_lose():
        running = False






                    
        


