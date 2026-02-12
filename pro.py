def quiz():
    print("Q1-Who wrote the national anthem of India?\n"
          "1)ravi 2)chandra gopal 3)rabindranath tagore\n\n",

          "Q2-Who is the current prime minister of india?\n"
          "1)gandhi 2)narendra modi 3)abdul kalam\n\n",

          "Q3-Which is the capatial city of India?\n"
          "1)haryana, 2) UP ,3)Delhi\n\n")
    print("NOTE : Enter options only")
    print("Negative -1 for each wrong answer attempted")

score = 0
total_score = 0
s1 = "3)rabindranath tagore"
s2 =  "2)narendra modi"
s3 = "3)Delhi"
while True:
    quiz()
    q1_ans = int(input("answer for Q1: "))
    if q1_ans == 3:
        print("you are right")
        score+=5
        print(f"your score {score}")

    else:
        print(f"correct ans: {s1}\n")
        score-=1


    q2_ans = int(input("answer for Q2: "))
    if q2_ans == 2:
        print("you are right")
        score+=5
        print(f"your score {score}")

    else:
        print(f"correct ans: {s2}\n")
        score -= 1
