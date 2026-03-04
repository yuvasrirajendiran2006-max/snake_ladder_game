
import random
end=100
def check_ladder(points):
    if points==8:
        print("Ladder")
        return 25
    elif points==13:
        print("Ladder")
        return 32
    elif points==21:
        print("Ladder")
        return 53
    elif points==33:
        print("Ladder")
        return 67
    elif points==39:
        print("Ladder")
        return 75
    elif points==55:
        print("Ladder")
        return 69
    elif points==63:
        print("Ladder")
        return 86
    elif points==77:
        print("Ladder")
        return 90
    elif points==88:
        print("Ladder")
        return 92
    else:
        return points
def check_snake(points):
    if points==17:
        print("Snake")
        return 3
    elif points==32:
        print("Snake")
        return 12
    elif points==51:
        print("Snake")
        return 21
    elif points==66:
        print("Snake")
        return 8
    elif points==71:
        print("Snake")
        return 25
    elif points==86:
        print("Snake")
        return 55
    elif points==90:
        print("Snake")
        return 81
    elif points==95:
        print("Snake")
        return 72
    else:
        return points
        
def play():
    p1=input("player1 please enter your name:")
    p2=input("player2 please enter your name:")
    pp1=0
    pp2=0
    turn=0
    while(1):
       if turn%2==0:
            print("player 1 is your choice")
            print("Do you want to continue means enter 1 or else enter 0 to quit")
            c=int(input("Enter Your choice:"))
            if c==0:
                print("Player 1 game over your score:",pp1)
                print("Player 2 game over your score:",pp2)
                break
            else:
               dice=random.randint(1,6)
               pp1=pp1+dice
               pp1=check_ladder(pp1)
               pp1=check_snake(pp1)
               print("player1's current score after facing ladder and snake:",pp1)
               if pp1>end:
                 pp1=end
                 print("player 1 You have won the game:")
                 break
       else:
            print("player 2 is your choice")
            print("Do you want to continue means enter 1 or else enter 0 to quit")
            c=int(input("Enter the value of c:"))
            if c==0:
              print("Player 1 game over your score:",pp1)
              print("Player 2 game over your score:",pp2)
              break
            else:
              dice=random.randint(1,6)
              pp2=pp2+dice
              pp2=check_ladder(pp2)
              pp2=check_snake(pp2)
              print("Player2's curent score after facing ladder and snake:",pp2)
              if pp2>end:
                pp2=end
                print("player 2 You have won the game:")
                break
            
       turn=turn+1
            
play()

                

