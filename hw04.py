# ------------------------------------------------------
#        Name: Letha Pierson
#       Peers: N/A
#  References: N/A
# ------------------------------------------------------
import sys

secret_word = "food"

# Task 1
def check_text():
    """ Reads user text to check three conditions """
    while True:
        user = input("Give me a sentence:")

        if secret_word in user:
            print("You used the secret word!")
            return

        elif "dog" in user or "Dog" in user:
            print('You used the word "dog" or the word "Dog"!')
            return

        else:
            print("Try again")
    
    


# Task 2
def check_greater():
    """ Compare 2 integers from user"""
 
   
    while True:
        a = int(input("Enter a number:"))
        b = int(input("Enter a number:"))
    
    
        if a > b:
            print("First is Greater")
            return
    

        elif a < b:
            print("Second is Greater")
            return
            
    
        else:
            print("Try again");



# Task 3
def get_special_numbers():
    """ Categorizing numbers 1-40 """
    #range(1,40)
    
    for num in range(1,41):
    
        if num % 2 == 0:
            continue
    
        elif num % 3 != 0:
            continue;
        elif num % 5 == 0:
            continue
    
        else:
            print(num);


# Task 4.a
def my_for_loop():
    """ Checks input and identifies vowels and consonants """

    user = input("Give me a string:")

    if len(user) < 2 or len(user) > 5 or " " in user:
        print("bad word")
        return

    for let in user:
        if let in "AEIOUaeiou":
            print(f"letter {let} is a vowel")
        else:
            print(f"letter {let} is a consonant")   
   

# Task 4.b
def my_while_loop():
    """ Displays a menu until the user leaves"""
    while True:
        choice = input("Choose one option: a, b, or c:")
        
        if choice == "a":
            continue
        
        elif choice == "b":
            print("Goodbye")
            return
        
        elif choice == "c":
            sys.exit()
            
        else:
            print("try again")

# ---------------------------------------
# Do not modify anything below this line
# ---------------------------------------

def main():

    # Task 1 calls
    check_text()

    # Task 2 calls
    check_greater()

    # Task 3 calls
    get_special_numbers()

    # Task 4 calls
    my_for_loop()
    my_while_loop()

if __name__ == "__main__":
    main()
    print("The End")