from DBRepository import DBRepository

class Neo4jRepository(DBRepository):
    def __init__(self, cnx):
        super().__init__(cnx)
  
    def filter_by_title(self):
        pass
    
    def filter_by_cast(self):
        pass
        
    def filter_by_plot(self):
        pass
    
    def filter_by_director(self):
        pass
    
    def get_movies_by_actor_actor(self):
        pass
    
    def get_movies_by_actor_director(self):
        pass
    
    def get_movies_by_director(self):
        pass

    def get_movies_by_director_actor(self):
        pass