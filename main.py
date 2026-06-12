questions=[
    ["Who is Shah Rukh Khan?", "WWE wrestler", "Actor", "Astronaut", "Plumber", 2],
["What is the capital of France?", "Rome", "Paris", "London", "Berlin", 2],
["Which planet is known as the Red Planet?", "Earth", "Mars", "Venus", "Jupiter", 2],
["What is the largest mammal?", "Elephant", "Blue whale", "Giraffe", "Shark", 2],
["Who wrote 'Romeo and Juliet'?", "Charles Dickens", "William Shakespeare", "Jane Austen", "Homer", 2],
["What is the square root of 64?", "6", "8", "10", "12", 2],
["Which country is known as the Land of the Rising Sun?", "China", "Japan", "South Korea", "India", 2],
["Who painted the Mona Lisa?", "Vincent van Gogh", "Pablo Picasso", "Leonardo da Vinci", "Claude Monet", 2],
["What is the fastest land animal?", "Cheetah", "Lion", "Elephant", "Horse", 2],
["Which ocean is the largest?", "Atlantic Ocean", "Indian Ocean", "Arctic Ocean", "Pacific Ocean", 2],
["What is the smallest country in the world?", "Vatican City", "Monaco", "San Marino", "Liechtenstein", 2]
]
prize=[10000,20000,30000,40000,50000,60000,70000,80000,90000,100000,110000]
i=1
j=0
try :
    for question in questions:
       
       print(f"Q{i} {question[0]}")
       print("options:-")
       print(f"1. {question[1]}")
       print(f"2. {question[2]}")
       print(f"3. {question[3]}")
       print(f"4. {question[4]}")

       a= int(input("enter your answer: "))
       if (question[5]==a):
        print("correct answer")
        print(f"hey you won {prize[j]} rupees")
       else:
        print("wrong answer")
        print("better luck next time")
        print(f"correct answer is {question[5]}")
        print(f"you lost your {prize[j]} money")
        break
        i+=1
        j+=1
except Exception as e:
  print("invalid input given")   

 
    