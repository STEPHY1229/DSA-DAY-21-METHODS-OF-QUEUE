#                      QUEUE

# IT IS A LINEAR DATA STRUCTURE WHICH FOLLOWS FIFO ORDER 
# INSERTING DATA ==> ENQUEUE() REAR
# DELETING DATA ==> DEQUEUE() FRONT
# INDEX() ==> SEARCH ELEEMNT INDEX VALUE
# COUNT() ==> OCCURENCES COUNT
# CLAER() ==> FLUSH OUT ALL ELEMENTS
# REVERSE() ==> DEQUE REVERSE
# ROTATAE() ==> CLOCK-WISE POSITIVE/RIGHT ROTATE
# MAXLEN() ==> ANTI-CLOCKWISE NEGATIVE/LEFT ROTATE




# write a code to illustrate QUEUE OPERATIONS using class INSERT an element from REAR
# write a code to DELETE AN ELEMENT FROM FRONT using QUEUE OPERATIONS
# write a code to PEEK AN ELEMENT FROM FRONT, and print the size of QUEUE using QUEUE OPERATIONS
# write a code to INSERT A VALUE IN QUEUE AT REAR USING DEQUE
# write a code to LEFT-SIDE INSERT A VALUE IN QUEUE AT REAR USING DEQUE
# write a code to POP using DEQUE
# write a code to POSITION INDEX VALUE using DEQUE
#  write a code to CLEAR
# write a code to REVERSE
# write a code to ROTATE LEFT AND RIGHT
# wite a code to perform MAXLEN()(size of queue)



# write a code to illustrate QUEUE OPERATIONS using class INSERT an element from REAR

'''class Queue():
    def __init__(self):
        self.queue=[]
    def enqueue(self,value):
        self.queue.append(value)
        print("Value Inserted is:",value)
        
q=Queue()
value=int(input("Enter a value to be inserted:"))
q.enqueue(value)
print("Queued Element is:",q.queue)'''


# write a code to DELETE AN ELEMENT FROM FRONT using QUEUE OPERATIONS

'''class Queue():
    def __init__(self):
        self.queue=[10,20,30] #ready-to remove element is 10
    def dequeue(self):
        if len(self.queue)==0:
            print("Queue Empty!!!")
        else:
            deleted=self.queue.pop(0)
            print("Removed from Queue is:",deleted)
            
q=Queue()
print("Queue before Delete:",q.queue)
q.dequeue()
print("Queue after Deletion:",q.queue)'''


# write a code to PEEK AN ELEMENT FROM FRONT, and print the size of QUEUE using QUEUE OPERATIONS

'''class Queue():
    def __init__(self):
        self.queue=[10,20,30] 
    def peek(self):
        if len(self.queue)==0:
            print("Queue Empty!!!")
        else:
            print("Front Eelemnt:",self.queue[0])# 0 INDEX VALUE == 10
            print("Size of Queue:",len(self.queue))# 3
            
q=Queue()
q.peek()'''


# write a code to INSERT A VALUE IN QUEUE AT REAR USING DEQUE

'''from collections import deque 
d=deque()
value=int(input("Enter a value to be inserted:"))
d.append(value)
print("Dequed value insertion is:",d)''' 


# write a code to LEFT-SIDE INSERT A VALUE IN QUEUE AT REAR USING DEQUE
#READY TO BE DELETED ELEMENT WILL BE REPLACED BY LATEST INSERTED ELEMENT

'''from collections import deque  #import of collectionds is must and should
d=deque([20,30,40,50])
value=int(input("Enter a value to be inserted:"))
print("Dequed before:",d)
d.appendleft(value)
print("Dequed after:",d)'''


# write a code to POP using DEQUE

'''from collections import deque  #import of collections is must and should
d=deque([10,20,30,40,50])
print("Dequed:",d)
removed=d.pop()
print("Removed Element:",removed)
print("Dequed after Popping:",d)
left_removed=d.popleft()
print("LEFT Removed Element:",left_removed)
print("Dequed after left_eleemnt removed:",d)'''


# write a code to POSITION INDEX VALUE using DEQUE

'''from collections import deque 
d=deque([10,20,30,40,50])
value=int(input("Enter a value to be searched:"))
if value in d:
    print("Index:",d.index(value))
else:
    print("Not Found!!!!!")
    
print("Count:",d.count(value))'''


# write a code to CLEAR

'''from collections import deque 
d=deque([10,20,30])
print("Deque:",d)
d.clear()
print("Deque after clear:",d)'''


# write a code to REVERSE

'''from collections import deque 
d=deque([10,20,30])
print("Deque:",d)
d.reverse()
print("Deque after reverse:",d)'''


# write a code to ROTATE LEFT AND RIGHT

'''from collections import deque 
d=deque([11,22,33,44,55])
d.rotate(1)
print("Righty Rotate:",d)
d.rotate(-2) # values should be from -1 to infinity
print("Left Rotate:",d)'''


# wite a code to perform MAXLEN()(size of queue)

'''from collections import deque 
d=deque(maxlen=5)
d.append(1)
d.append(2)
d.append(3)
d.append(4)
d.append(5)
d.append(6)
d.append(7)
d.append(8)
print(d)'''