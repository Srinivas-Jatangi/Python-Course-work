class whatsappv1:
    def messages(self):
        print("You can send messages ")

class whatsappv2(whatsappv1):
    def audiocalls(self):
        print("You can call to people")

class whatsappv3(whatsappv2):
    def videocalls(self):
        print("You can now video call to people")


class whatsappt1:
    def groups(self):
        print("You can create groups")

class whatsappt2:
    def communities(self):
        print("You can create communities")
        
class whatsappv4(whatsappt1,whatsappt2,whatsappv3):
    def status(self):
        print("You can upload status for 24hrs")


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

print("----------------user-4---------------")
user4=whatsappv4()
user4.messages()
user4.audiocalls()
user4.videocalls()  
user4.groups()
user4.communities()
user4.status()
