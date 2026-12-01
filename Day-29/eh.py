'''
try:
    z='x'+1
except TypeError:
    print("We can't add diff datatypes")
else:
    print("No error",z)
finally:
    print("End of the program")
    '''
'''
try:
    a= a+10
    l=[2,3,3,12,21]
    print(l[10])
    a=10/0
    k={1:1,2:2,3:3}
    print(k[4])
    c=int(input("Enter the num: "))
    z='x'+1
except TypeError:
    print("We can't add diff datatypes")
except KeyError:
    print("The key is not present")
except ZeroDivisionError:
    print("We can't divide with zero")
except IndexError:
    print("Index is not present")
except NameError:
    print("Name is not defined")
except ValueError:
    print("give proper data types")
else:
    print("No error")
finally:
    print("End of the program")
    '''
'''
try:
    a= a+10
    l=[2,3,3,12,21]
    print(l[10])
    a=10/0
    k={1:1,2:2,3:3}
    print(k[4])
    c=int(input("Enter the num: "))
    z='x'+1
except (TypeError, KeyError,ZeroDivisionError,IndexError,NameError, ValueError) as e:
    print("Error Occured",e)
else:
    print("No error")
finally:
    print("End of the program")
    '''
'''
try:
    a= a+10
    l=[2,3,3,12,21]
    print(l[10])
    a=10/0
    k={1:1,2:2,3:3}
    print(k[4])
    c=int(input("Enter the num: "))
    z='x'+1
except Exception as e:
    print("Error Occured",e)
else:
    print("No error")
finally:
    print("End of the program")
    '''

try:
    a= int(input("Enter the amount: "))
    if a<0:
        raise Exception("Enter the proper amount")
except Exception as e:
    print("Error Occured",e)
else:
    print("No error")
finally:
    print("End of the program")