import random
list=["apple","mango","orange"]
print("random element",list,"is",random.choice(list))
random.shuffle(list)
print("shuffing of list",list)
print("random element in range",random.randint(50,100))
random.random(3)
print("random element ",random.random(3))
