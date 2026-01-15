try:
    # NameError
    print(x)
    num = int("abc")  
    lst = [10, 20, 30]
    print(lst[5])    
    d = {"name": "Akshat"}
    print(d["age"])   
    f = open("abc.txt", "r") 

except NameError:
    print("Handle NameError : Variable not defined")

except ValueError:
    print("Handle ValueError : Invalid value")

except IndexError:
    print("Handle IndexError : List index out of range")

except KeyError:
    print("Handle KeyError : Key not found in dictionary")

except IOError:
    print("Handle IOError : Input/Output error occurred")
