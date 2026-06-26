print("数字当てゲームを開始します")
answer =7

while True:
    user_answer = int(input("数字を入力してください"))
    if user_answer == answer:
        print("正解です！")
        break
    elif user_answer > answer:
        print("入力が答えより大きです")  
    else:
        print("入力が答えより小さいです")       
