class PrintQueue():
    def __init__(self):
        self.instack = []
        self.outstack = []
        
    def enqueue(self, print_job):
        self.instack.append(print_job)
        print("The job has been added.")
    
    def dequeue(self):
        if not self.outstack:
            while self.instack:
                self.outstack.append(self.instack.pop())
        
        if self.outstack:
            task = self.outstack.pop()
            print("{} has been printed.".format(task))
        else:
            print("There is nothing to be printed.")
    
    def show(self):
        print("In tasks: {}.\nOut tasks: {}.".format(self.instack, self.outstack))
    
    def front(self):
        if not self.outstack:
            while self.instack:
                self.outstack.append(self.instack.pop())
                
        if self.outstack:
            print("At the front of the print jobs is {}.".format(self.outstack[-1]))
        else:
            print("There is nothing to be printed.")
    
    def rear(self):
        if self.instack:
            print("The most recent print job added is {}.".format(self.instack[-1]))
        else:
            print("There is nothing to be printed.")
    
    def is_empty(self):
        if not self.instack and not self.outstack:
            print("There are no jobs to be printed.")
        else:
            print("There are jobs to be printed.")

printer = PrintQueue()

printer.enqueue("Cheeseburger")
printer.enqueue("Back to school!")
printer.show()           
printer.front()
printer.rear()
printer.dequeue()
printer.show()