from domain.Friend import Friend
from service.FriendService import FriendService

class TestFriend:


    def __init__(self,):
        self.db = conexion(host='localhost', port=3306, user='root', password="", database='book_app')
        self.db.connect()


        def create_test_friend(self, friend):
            query = "INSERT INTO friend (id, name, phone, mail, adress , rol) VALUES (%s,%s,%s,%s,%s,%s)"
            values = (
                friend.id,
                friend.name,
                friend.phone,
                friend.mail,
                friend.adress,
                friend.rol
            )
            self.db.execute_query(query, values)

        def update_test_friend(self, friend):
            query = "UPDATE friend SET name=%s, phone=%s,mail=%s, adress=%s  WHERE id =%s"
            values = (friend.name , friend.phone , friend.mail, friend.adress, friend.id)
            self.db.execute_query(query, values)

        def delete_test_friend(self, id):
            query = "DELETE FROM friend WHERE id=%s"
            self.db.execute_query(query, [id])

            



friend = Friend(None,None,None,None,None,None)
friendService = FriendService()


show_friend= friendService.select_friend_by_id(70100100)
print(f"amigo{show_friend}")



