import random
a = random.randint(0,1000)
count = int(input('도전 횟수'))


while count > 0:
    b = int(input('숫자는?= '))
    if b == a:
        print('정답은= ' + str(a) + '\n정답!')
        break
    elif b < a:
        print('업!')
        count -= 1
    elif b > a:
        print('다운!')
        count -= 1

if count == 0:
    print('실패!')