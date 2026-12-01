class whatsappv1:
    def messages(self):
        print("You can send messages ")

class whatsappv2(whatsappv1):
    def audiocalls(self):
        print("You can call to people")

class whatsappv3(whatsappv2):
    def videocalls(self):
        print("You can now video call to people")
print("----------------user-1---------------")
user1=whatsappv1()
user1.messages()

print("----------------user-2---------------")
user2=whatsappv2()
user2.messages()
user2.audiocalls()

print("----------------user-3---------------")
user3=whatsappv3()
user3.messages()
user3.audiocalls()
user3.videocalls()
