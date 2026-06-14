
def pyramid(rows):
 for i in range(1,rows+1):
   res=""
   for sp in range(1,rows-i+1):
    res+=" "
   for j in range(1,i+1):
    res+="* "
   print(res)
pyramid(int(input("enter a num :")))    



# def pattern_count(string,pattern):
#     count=0
#     for i in range(len(string)-len(pattern)+1):
          
          
          

def checker_board(size):
 for row in range(size):
   for j in range(size):
     if (row+j)% 2 == 0:
        print("X",end=" ")
     else:
       print("O", end=" ") 
   print( )
size=int(input("enter a number :"))
checker_board(size)  
           



