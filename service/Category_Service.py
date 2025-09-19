from domain.Category import Category
from repository.Category_Repository import Category_Repository


class Category_Service:


    def __init__(self):
        self.category = Category(None, None)
        self.category_repository = Category_Repository()

        def createCategoryService(self,):
            query = "INSERT INTO category (id, description) VALUES (%s,%s)"
            values = (
                self.category.id,
                self.category.description
            )
            self.db.execute_query(query, values)

   
        description = input("Ingrese el nombre de la categoria a crear")
        self.category.description = description

        def update_category(self, id_category):
            query = "UPDATE category SET description=%s WHERE id =%s"
            values = (category.description, category.id)
            self.db.execute_query(query, values)

        def delete_category(self, id_category):
            query = "DELETE FROM category WHERE id=%s"
            self.db.execute_query(query, [id])
            




    def create_category(self):
        self.category_repository.create_category_db(self.category)
