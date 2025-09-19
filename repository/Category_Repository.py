from repository.Conexion import conexion

class Category_Repository:


    def __init__(self,):
        self.db = conexion(host='localhost', port=3306, user='root', password="", database='book_app')
        self.db.connect()


    def create_category_db(self,category):

        query =   "INSER INTO category (description) VALUES (%s)"
        values = (category.description,)
        self.db.execute_query(query, values)

        
        description = input("Ingrese el nombre de la categoria a crear")
        self.category.description = description

        def update_category_db(self, id_category):
            query = "UPDATE category SET description=%s WHERE id =%s"
            values = (category.description, category.id)
            self.db.execute_query(query, values)

        def delete_category_db(self, id_category):
            query = "DELETE FROM category WHERE id=%s"
            self.db.execute_query(query, [id])
            




    def create_category(self):
        self.category_repository.create_category_db(self.category)


