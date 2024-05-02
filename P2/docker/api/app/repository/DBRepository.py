from abc import ABC, abstractmethod

class DBRepository(ABC):
  
    def __init__(self, cnx):
        self.cnx = cnx
        
    @abstractmethod
    def filter_by_title(self):
        pass

    @abstractmethod
    def filter_by_cast(self):
        pass
    
    @abstractmethod
    def filter_by_plot(self):
        pass
    
    @abstractmethod
    def filter_by_director(self):
        pass
    
    @abstractmethod
    def get_movies_by_actor_actor(self):
        pass
    
    @abstractmethod
    def get_movies_by_actor_director(self):
        pass
    
    @abstractmethod
    def get_movies_by_director(self):
        pass
    
    @abstractmethod
    def get_movies_by_director_actor(self):
        pass