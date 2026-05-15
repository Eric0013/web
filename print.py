import turtle

# 設定畫布
screen = turtle.Screen()
screen.title("簡單畫圖程式")
screen.bgcolor("white")

# 設定畫筆
pen = turtle.Turtle()
pen.shape("turtle")
pen.speed(5)

# 畫一個正方形
for _ in range(4):
    pen.forward(100)  # 向前移動 100 單位
    pen.right(90)     # 右轉 90 度

# 畫一個圓形
pen.penup()
pen.goto(150, 0)  # 移動到新位置
pen.pendown()
pen.circle(50)    # 畫一個半徑為 50 的圓

# 結束
pen.penup()
pen.goto(0, -150)
pen.write("畫圖完成！", align="center", font=("Arial", 16, "bold"))

# 點擊畫布關閉視窗
screen.mainloop()