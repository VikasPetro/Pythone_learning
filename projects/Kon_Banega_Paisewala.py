try:
    questions = [
    ["What color is the sky on a clear day?","Blue","Green","Red","Yellow",1],
    ["How many days are there in a week?","5","6","7","8",3],
    ["Which animal barks?","Cat","Dog","Cow","Horse",2],
    ["What do bees make?","Milk","Honey","Bread","Water",2],
    ["Which planet do we live on?","Mars","Venus","Earth","Jupiter",3],
    ["What is the capital of India?","Mumbai","New Delhi","Kolkata","Chennai",2],
    ["Which gas do humans need to breathe?","Carbon Dioxide","Nitrogen","Oxygen","Helium",3],
    ["Who invented the telephone?","Alexander Graham Bell","Thomas Edison","Nikola Tesla","Isaac Newton",1],
    ["Which is the largest ocean on Earth?","Indian Ocean","Atlantic Ocean","Pacific Ocean","Arctic Ocean",3],
    ["Which programming language is widely used for web development?","Python","JavaScript","C","Assembly",2],
    ["What is the square root of 144?","10","11","12","13",3],
    ["Which scientist proposed the theory of relativity?","Isaac Newton","Albert Einstein","Galileo Galilei","Nikola Tesla",2],
    ["Which data structure uses FIFO order?","Stack","Queue","Tree","Graph",2],
    ["Which planet has the most moons in the solar system?","Earth","Mars","Jupiter","Mercury",3],
    ["What does CPU stand for?","Central Power Unit","Central Processing Unit","Computer Personal Unit","Control Processing Utility",2]
    ];
    prizes = [
    100, 200, 300, 500, 1000,
    2000, 4000, 8000, 16000, 32000,
    64000, 125000, 250000, 500000, 1000000
    ];
    i = 0;
    for question in questions:
        print(question[0]);
        print(f"a. {question[1]}");
        print(f"b. {question[2]}");
        print(f"c. {question[3]}");
        print(f"d. {question[4]}");
        a= int(input("enter your answer.1 for a, 2 for b, 3 for c,4 for d\n: "));
        if(question[-1]==a):
            print("correct ans !");
        else:
            print(f"Incorrect, the correct ans was {question[-1]}");
            print(f"better luck next time !");
            break;
        print(f"You Won {prizes[i]}")
        i += 1;
    if i == len(questions):
        print("\nCongratulations! You won the grand prize!")
except Exception as e:
 print("somthing went wrong please try again !");