import random
print("数字当てゲームを開始します")
answer = random.randint(1,10)
count =0
while True:
    user_answer = int(input("数字を入力してください"))
    count += 1
    if user_answer == answer:
        print("正解です！")
        print(str(count)+"回で成功しました!!")
        break
    elif user_answer > answer:
        print("答えの方が小さい！")        
    else:
        print("答えの方が大きい！！")  
           
