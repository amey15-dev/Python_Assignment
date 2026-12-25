def Count(X):
    Data =["a","e","i","o","u"]

    for i in Data:
        if(X == i ):
           return True
        
    return False

def main():
    char = input("Enter the character :")
    Answer = Count(char)
    if(Answer == True):
        print("It is vowel")
    else:
        print("It is constant")    
      


if __name__ == "__main__":
    main()