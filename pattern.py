def mirrored_right_triangle(rows):

    for i in range(1, rows + 1):
        
        num_spaces = rows - i
        print(" " * num_spaces, end="") 

        Star = i
        print("*" * Star)
        

try:
    N = int(input("ENTER YOUR NUMBER FOR THE TRIANGLE: "))
    
    if N > 0:
        print()
        mirrored_right_triangle(N)
    else:
        print("PLZ GIVE A POSITIVE NUM")

except ValueError:
    print()
    print("YOUR OUTPUT IS WRONG.TRY AGAIN :( ")