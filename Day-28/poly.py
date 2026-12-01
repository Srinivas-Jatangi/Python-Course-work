# ----------------------------------------- method over riding---------------------------------------

# class Hotstar:
#     def __init__(self):
#         print("Welcome to Hotstar".center(50,'-'))

#     def login(self):
#         print("You can login now")

#     def search(self):
#         print("Search what you want")

#     def history(self):
#         print("Your history")

#     def settings(self):
#         print("Your settings")

#     def dashboard(self):
#         print("Your dashboard")
    
#     def ads(self):
#         print("Ads won't run")

#     def quality(self):
#         print("Quality will be low")
    
#     def videos(self):
#         print("You have limited access")
    
#     def devices(self):
#         print("Limited devices")
    
# class PremiumHotstar(Hotstar):                  # method over-riding
#     def __init__(self):
#         print("Welcome to Premium Hotstar".center(50,'-'))

#     def ads(self):
#         print("Ads will run")

#     def quality(self):
#         print("Quality will be high")
    
#     def videos(self):
#         print("You have access for all")
    
#     def devices(self):
#         print("Multiple devices are allowed") 

# user1 = Hotstar()
# user1.login()
# user1.search()
# user1.history()
# user1.settings()
# user1.dashboard()
# user1.ads()
# user1.quality()
# user1.videos()
# user1.devices()


# user2 = PremiumHotstar()

# user2.login()
# user2.search()
# user2.history()
# user2.settings()
# user2.dashboard()
# user2.ads()
# user2.quality()
# user2.videos()
# user2.devices()



# ------------------- Operator over loading----------------------


class number:
    def __init__(self, n):
        self.n = n
    def __add__(self,other):
        return self.n+other.n
    def __sub__(self,other):
        return self.n-other.n
    def __mul__(self,other):
        return self.n*other.n
    def __truediv__(self,other):
        return self.n/other.n
    def __lt__(self,other):
        return self.n<other.n
    def __gt__(self,other):
        return self.n>other.n
    def __eq__(self,other):
        return self.n==other.n
    def __ne__(self, other):
        return self.n != other.n
    def __str__(self):
        return str(self.n)

n1=number(10)
n2=number(20)

print(n1+n2)
print(n1-n2)
print(n1*n2)
print(n1/n2)
print(n1<n2)
print(n1>n2)
print(n1==n2)
print(n1!=n2)