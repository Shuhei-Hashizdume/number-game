import random
print("数字当てゲームを開始します")
answer = random.randint(1,10)
count =0
while True:
    try:
        user_answer = int(input("1~10の数字を入力してください"))
    except ValueError:
        print("数字を入力してくだい！")  
        continue   
    count += 1
    if user_answer == answer:
        print("正解です！")
        print(str(count)+"回で成功しました!!")
        break
    elif user_answer > answer:
        print("入力した数字が大きいです！")        
    else:
        print("入力した数字が小さいです！")  
           
