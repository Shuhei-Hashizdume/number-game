print("数字当てゲームを開始します")
answer =7
count =1
while True:
    user_answer = int(input("数字を入力してください"))
    count += 1
    if user_answer == answer:
        print("正解です！")
        print(str(count)+"回で成功しました!!")
        break
    elif user_answer > answer:
        print("入力が答えより大きです")  
        
    else:
        print("入力が答えより小さいです")  
           
