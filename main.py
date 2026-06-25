question=[
    ["What is the capital of France?","1) Rome","2) Madrid","3) Paris","4) Berlin",3],
    ["Which planet is known as the Red Planet?","1) Earth","2) Venus","3) Jupiter","4) Mars",4],
    ["What do bees make?","1) Butter","2) Honey","3) Wax","4) Milk",2],
    ["Which animal is known as the king of the jungle?","1) Tiger","2) Lion","3) Elephant","4) Bear",2],
    ["What do you call a baby cat?","1) Pup","2) Calf","3) Kitten","4) Cub",3],
    ["Which fruit has its seeds on the outside?","1) Apple","2) Orange","3) Strawberry","4) Mango",3],
    ["How many hours are there in a day?","1) 10","2) 24 ","3) 30","4) 12",2],
    ["What color do you get by mixing red and white?","1) Pink ","2) Orange","3) Purple","4) Brown",1]
    ]
level=[1000,10000,100000,10000000,20000000,30000000,4000000,50000000]
money=0
for num in range(0, len(question)):
    questions=question[num]
    print(f"question for Rs.{level[num]}")
    print(questions[0])
    print(f"{questions[1]}      {questions[2]}")
    print(f"{questions[3]}      {questions[4]}")
    reply=int(input("answer: "))
    if reply==questions[-1]:
        print(f"you are right , you won {level[num]}") 
        if(num==(len(question)-1)):
            print("you are cover all level , congratulation...!")
   
    else:
        print("wrong answer!")
        print("you lost all rupees...!")
        print("TRY AGAIN....!")
        break

