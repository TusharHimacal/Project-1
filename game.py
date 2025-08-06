import random
numbers=[1,2,3]
random_ch=random.choice(numbers)
computer={
    1:"Stone",
    2:"Paper",
    3:"Scissor"
}
you={
    1:"Stone",
    2:"Paper",
    3:"Scissor"
}
n=int(input("Enter your choice (1,2 & 3): "))
print(f"You selected {you[n]} & computer selected {computer[random_ch]}")
if(n==random_ch):
    print("It's a draw")
elif(n==1 and random_ch==2):
    print("You win! ")
elif(random_ch==1 and n==2):
    print("You lose!")
elif(n==3 and random_ch==2):
    print("You win! ")
elif(random_ch==2 and n==3):
    print("You lose!")
elif(n==3 and random_ch==1):
    print("You win! ")
elif(random_ch==1 and n==3):
    print("You lose!")
else:
    print("Invalid input !!")