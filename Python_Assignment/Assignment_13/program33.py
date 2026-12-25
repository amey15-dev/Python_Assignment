def Grade(Marks):

    if(Marks < 50):
        print("Fail")
    elif(Marks >= 50 and Marks<60 ):
        print("Second Class")
    elif(Marks >=60 and Marks<75 ):
        print("First Class") 
    else:
        print("Distinction")           
      


def main():
    No = int(input("Enter the number :"))
    Grade(No)

if __name__ == "__main__":
    main()