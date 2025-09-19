
from domain.Category import Category



class Category:


    def __init__(self, id_category, description):
        self.id_category = id_category
        self.description = description
        self.db= conexion(host='localhost', port=3306, user='root', password="", database='book_app')
        self.db.connect()

    def create_category_db(self,category):
        
        query =   "INSER INTO category (description) VALUES (%s)"
        values = (category.description,)
        self.db.execute_query(query, values)

    def update_category_db(self, id_category):
        query = "UPDATE category SET description=%s WHERE id =%s"
        values = (category.description, category.id)
        self.db.execute_query(query, values)

    def delete_category_db(self, id_category):
        query = "DELETE FROM category WHERE id=%s"
        self.db.execute_query(query, [id])






    @staticmethod
    def from_row(row):
        return Category(row[0], row[1])

    def __str__(self):
        return f"Categoria: {self._id_category}, Descripción:  {self._description}"

    def __repr__(self):
        return self.__str__()

    @property
    def category(self):
        return self.id_category

    @category.setter
    def category(self, category):
        self.category = category


    @property
    def description(self):
        return self.description

    @description.setter
    def description(self, description):
        self.description = description


