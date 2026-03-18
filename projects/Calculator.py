try:
    a = int(input("Enter first Number: ")); 
    b = int(input("Enter second Number: "));

    print("""What kind of operation do you want to perform.
        press + for Addition
        press - for subtraction
        press / for division
        press * for Multiplication""");
    o = input("Enter Operation: ");
    match o:
        case "+":
         print(f"The result is: {a+b}")
        case "+":
         print(f"The result is: {a-b}")
        case "+":
         print(f"The result is: {a*b}")
        case "+":
         print(f"The result is: {a/b}")
        case default:
         print("There was an Error");

except Exception as e:
 print("Something went wrong please try again !",e)
   
