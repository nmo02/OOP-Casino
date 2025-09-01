class CountUp():
    def up(self, num):
        self.count = num + 1
        return self.count

class CountDown():
    def down(self, num):
        self.count = num - 1
        return self.count

class NewCounter():
    def __init__(self, start = 0):
        self.counter = start
        self.up = CountUp()
        self.down  = CountDown()
     
    def increment(self):
        self.up.up(0)
        self.counter += self.up.count
        return self.counter   
     
    def decrement(self):
        self.down.down(0)
        self.counter += self.down.count
        return self.counter 

    def reset(self):
        self.counter = 0

    def getcount(self):
        return self.counter

###Test your code###
    
c = NewCounter()
c.increment()
c.increment()
print(c.getcount())   ### should print 2

c.decrement()
print(c.getcount())    ### should print 1
