# # Super method

# class whatsappv1:
#     def status(self):
#         print("You can upload your images, videos, text as status for 24hrs")

# class whatsappv2(whatsappv1):
#     def status(self):
#         super().status()
#         print("You can now react to the status")

# class whatsappv3(whatsappv2):
#     def status(self):
#         super().status()
#         print("You can now add songs to the status")

# print("----------------user-1---------------")
# user1=whatsappv1()
# user1.status()

# print("----------------user-2---------------")
# user2=whatsappv2()
# user2.status()

# print("----------------user-3---------------")
# user3=whatsappv3()
# user3.status()







# Super method

class whatsappv1:
    def status(self):
        print("You can upload your images, videos, text as status for 24hrs")

class whatsappv2:
    def status(self):
        print("You can now react to the status")

class whatsappv3(whatsappv1,whatsappv2):
    def status(self):
        whatsappv1.status(self)
        whatsappv2.status(self)
        print("You can now add songs to the status")

print("----------------user-1---------------")
user1=whatsappv1()
user1.status()

print("----------------user-2---------------")
user2=whatsappv2()
user2.status()

print("----------------user-3---------------")
user3=whatsappv3()
user3.status()