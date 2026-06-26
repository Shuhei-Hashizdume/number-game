print("数字当てゲームを開始します")
answer =7
user_answer = int(input("数字を入力してください"))
if user_answer == answer:
    print("正解です！")
elif user_answer > 7:
    print("入力が答えより大きです")
else:
    print("入力が答えより小さいです")      
