def accept_array(A): 
   n = int(input("Enter the total no. of student : "))
   print("Input Friends information  in sorted order of names ")
   for i in range(n):
      print("\tInput Details of Friend %d : "%(i+1))
      name  = input("\t\tEnter the  name : ")
      Mob  = input("\t\tEnter the  mobile number : ")
      x = [name, Mob]
      A.append(x)
   print("Friends Info accepted successfully\n\n")
   return n

def display_array(A,n): 
   if(n == 0) :
      print("\nNo records in the database")
   else :
      print("Friends Information : ")
      for i in range(n) :
         print("\tFriend %d  : %10s %s  "%((i+1),A[i][0],A[i][1]))
      print("\n");

def Recursive_Binary_Search(A,s,l,X) :
   if(s <= l ) :
      mid = int((s + l) / 2)
      if(A[mid][0] == X) :
         return mid      # Found
      else :
         if(X < A[mid][0] ) :
            return Recursive_Binary_Search(A,s,mid-1,X)
         else :
            return Recursive_Binary_Search(A,mid+1,l,X)
   return -1 # NOT FOUND
def Iterative_Binary_Search(A,n,X) :
   s = 0
   l = n-1
   while(s <= l ) :
      mid = int((s + l) / 2)
      if(A[mid][0] == X) :
         return mid       # Found
      else :
         if (X < A[mid][0] )  :
            l = mid-1
         else :
            s = mid+1
   return -1; #NOT FOUND

def Main():
   A=[]
   while True :
      print ("\t1 : Accept & Display Students info ")      
      print ("\t2 : Recursive Binary Search")
      print("\t3:Iterative_Binary_Search")
      print("\t3::exit")
      ch=int(input("enter the choice :"))
      if(ch==5):
         print("ended")
      elif(ch==1):
         A= []
         n=display_array(A,n);

      elif (ch==2):
         X = input("Enter the name of the friend to be searched : ")
         flag  = Recursive_Binary_Search(A,0,n-1,X)
         if(flag == -1) :
            print("\tFriend to be Searched not Found\n")
            #Insert_the_friend(A,n,X)
            n = n + 1
         else :
            print("\tFriend found at location %d"%(flag + 1))

      elif (ch==3):
         X = input("Enter the name of the friend to be searched : ")
         flag  = Iterative_Binary_Search(A,n,X)
         if(flag == -1) :
            print("\tFriend to be Searched not Found\n")
            #Insert_binary_search(A,n,X)
            n = n + 1
         else :
            print("\tFriend found at location %d"%(flag + 1)) 

      else:
         print("exit")

Main()

