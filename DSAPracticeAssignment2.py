# Q.1 Stack Implementation using Linked List

# Creating a Node
class Node:
    def __init__(self, value):
        self.data = value       # Stores the value
        self.next = None        # Points to the next node


# Creating a Stack
class Stack:
    def __init__(self):
        self.top = None         # Initially stack is empty

    # Check whether stack is empty
    def isempty(self):
        return self.top is None

    # 1. Push: Add an element to the stack
    def push(self, value):
        new_node = Node(value)       # Create a new node
        new_node.next = self.top     # Link new node to previous top
        self.top = new_node          # Make new node the top
        print("Pushed:", value)

    # 2. Pop: Remove the top element
    def pop(self):
        if self.isempty():
            print("Stack is empty")
        else:
            temp = self.top
            print("Popped Element:", temp.data)
            self.top = self.top.next  # Move top to next node

    # 3. Display: Show all stack elements
    def display(self):
        if self.isempty():
            print("Stack is empty")
        else:
            temp = self.top
            print("Stack contains:")
            while temp:
                print(temp.data)
                temp = temp.next

    # Convert stack elements into a list
    def get_elements(self):
        elements = []
        temp = self.top
        while temp:
            elements.append(temp.data)
            temp = temp.next
        return elements

     # 4. Reverse a string using Stack
    def reverse_string(self, string):
        char_stack = Stack()
        # Push each character into the new stack
        for ch in string:
            char_stack.push(ch)
        result = ""
        # Pop characters to get the reverse string
        while not char_stack.isempty():
            result = result + char_stack.top.data
            char_stack.top = char_stack.top.next
        print("Reversed String:", result)

    # 5. Reverse stack using another Stack
    def reverse_stack(self):
        temp_stack = Stack()       # Create another stack
        # Move elements into temporary stack
        while not self.isempty():
            temp_stack.push(self.top.data)
            self.pop()
        # Move elements back to original stack
        while not temp_stack.isempty():
            self.push(temp_stack.top.data)
            temp_stack.pop()

        print("Stack reversed successfully")


# Main program
st = Stack()

st.push(10)
st.push(20)
st.push(30)
st.push(40)

print("\nOriginal Stack:")
st.display()

print("\nAfter Pop:")
st.pop()
st.display()

print("\nReverse String:")
st.reverse_string("HELLO")

print("\nReverse Stack:")
st.push(50)
st.push(60)
st.display()

st.reverse_stack()
st.display()







# Q.2 Linear Queue Implementation

class Queue:
    def __init__(self):
        self.queue = []       # Create an empty queue
        self.front = 0        # Points to the first element
        self.rear = -1        # Points to the last element

    # 1. Enqueue: Add an element into the queue
    def enqueue(self, value):
        self.queue.append(value)
        self.rear = self.rear + 1
        print("Inserted:", value)

    # 2. Dequeue: Remove an element from the queue
    def dequeue(self):
        if self.front > self.rear:
            print("Queue is empty")
        else:
            print("Deleted:", self.queue[self.front])
            self.front = self.front + 1

    # 3. Display: Show queue elements
    def display(self):
        if self.front > self.rear:
            print("Queue is empty")
        else:
            print("Queue elements:")
            for i in range(self.front, self.rear + 1):
                print(self.queue[i])

    # 4. Reverse queue using Stack
    def reverse_queue(self):
        stack = []
        # Insert queue elements into stack
        for i in range(self.front, self.rear + 1):
            stack.append(self.queue[i])
        # Remove all old elements from queue
        self.queue = []
        self.front = 0
        self.rear = -1
        # Pop elements from stack and insert into queue
        while len(stack) > 0:
            value = stack.pop()
            self.enqueue(value)
        print("Queue reversed successfully")

    # 5. Merge two queues into one
    def merge_queues(self, q2):
        new_queue = Queue()
        # Insert elements of first queue
        for i in range(self.front, self.rear + 1):
            new_queue.enqueue(self.queue[i])
        # Insert elements of second queue
        for i in range(q2.front, q2.rear + 1):
            new_queue.enqueue(q2.queue[i])
        return new_queue

    # 6. Check whether two queues are identical
    def identical(self, q2):
        q1_elements = self.queue[self.front:self.rear + 1]
        q2_elements = q2.queue[q2.front:q2.rear + 1]
        if q1_elements == q2_elements:
            print("Both queues are identical")
        else:
            print("Queues are not identical")


# Main program

q1 = Queue()

# Insert elements into first queue
q1.enqueue(10)
q1.enqueue(20)
q1.enqueue(30)

print("\nFirst Queue:")
q1.display()

# Delete an element
print("\nAfter Dequeue:")
q1.dequeue()
q1.display()

# Create second queue
q2 = Queue()
q2.enqueue(40)
q2.enqueue(50)

print("\nSecond Queue:")
q2.display()

# Reverse first queue
print("\nReverse First Queue:")
q1.reverse_queue()
q1.display()

# Merge two queues
print("\nMerged Queue:")
q3 = q1.merge_queues(q2)
q3.display()

# Check whether queues are identical
print("\nChecking Identical Queues:")
q1.identical(q2)
