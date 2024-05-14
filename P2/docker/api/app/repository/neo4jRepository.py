from DBRepository import DBRepository

class Neo4jRepository(DBRepository):
    def __init__(self, driver):
        self.driver = driver

    '''
    Recopila los datos de las peliculas encontradas para que este en el formato de un json
    Devuelve una lista de json
    '''
    def recopilarDatosPeliculas(self, resultados):
        devolver = []
        for resultado in resultados.records:
            devolver.append ({'title' :resultado['m.title'], 'tagline':resultado['m.tagline'],
                    'released':resultado['m.released'],'votes':resultado['m.votes']})
        return devolver

    '''
    Recopila los datos de las personas encontradas para que este en el formato de un json
    Devuelve una lista de json
    '''
    def recopilarDatosPersonas(self, resultados):
        devolver = []
        for resultado in resultados.records:
            devolver.append ({'born' :resultado['p.born'], 'name':resultado['p.name']})
        return devolver

    '''
    obtiene los datos de todas las peliculas existentes
    '''
    def getPeliculas(self):
        resultados = self.driver.execute_query("MATCH (m:Movie) RETURN m.title, m.tagline, m.released, m.votes")
        datos = self.recopilarDatosPeliculas(resultados)
        return datos

    '''
    Obtiene los datos de una pelicula especifica
    '''
    def getPelicula(self, titulo):
        devolver = None
        resultados = self.driver.execute_query("MATCH (m:Movie {title: $title}) RETURN m.title, m.tagline, m.released, m.votes",title=titulo)
        for resultado in resultados.records:
            devolver = {'title' :resultado['m.title'], 'tagline':resultado['m.tagline'],
                    'released':resultado['m.released'],'votes':resultado['m.votes']}
        return devolver

    '''
    Consigue los datos de los directores que trabajaron en la pelicula con el nombre exacto al indicado
    ''' 
    def getDirectoresDePelicula(self, titulo):
        resultados = self.driver.execute_query("MATCH (p:Person)-[d:DIRECTED]-(m:Movie {title: $title}) RETURN p.born,p.name",title=titulo)
        datos = self.recopilarDatosPersonas(resultados)
        return datos

    '''
    Consigue los datos de los actores que trabajaron en la pelicula con el nombre exacto al indicado
    ''' 
    def getActoresDePelicula(self, titulo):
        resultados = self.driver.execute_query("MATCH (p:Person)-[r:ACTED_IN]-(m:Movie {title: $title}) RETURN p.born,p.name",title=titulo)
        datos = self.recopilarDatosPersonas(resultados)
        return datos

    '''
    Busca Las peliculas en el que la persona indicada es actor
    ''' 
    def getPeliculasActuadas(self, nombre):
        resultados = self.driver.execute_query("MATCH (p:Person {name: $name})-[r:ACTED_IN]-(m:Movie) RETURN m.title, m.tagline, m.released, m.votes",name=nombre)
        datos = self.recopilarDatosPeliculas(resultados)
        return datos
          
    '''
    Busca Las peliculas en el que la persona indicada es director
    '''    
    def getPeliculasDirigidas(self, nombre):
        resultados = self.driver.execute_query("MATCH (p:Person {name: $name})-[d:DIRECTED]-(m:Movie) RETURN m.title, m.tagline, m.released, m.votes",name=nombre)
        datos = self.recopilarDatosPeliculas(resultados)
        return datos



    '''
    Busca coincidencias con el titulo que se le indica y devuelve las peliculas con toda su informacion
    '''
    def buscarPeliculas(self, titulo):
        resultados = self.driver.execute_query("MATCH (m:Movie) WHERE m.title =~ '(?i).*{}.*' RETURN m.title, m.tagline, m.released, m.votes".format(titulo))
        datos = self.recopilarDatosPeliculas(resultados)
        return datos

    '''
    Busca coincidencias con el tagline que se le indica y devuelve las peliculas con toda su informacion
    '''
    def buscarPeliculasxTagline(self, tagline):
        resultados = self.driver.execute_query("MATCH (m:Movie) WHERE m.tagline =~ '(?i).*{}.*' RETURN m.title, m.tagline, m.released, m.votes".format(tagline))
        datos = self.recopilarDatosPeliculas(resultados)
        return datos

    '''
    Busca coincidencias basandose en el titulo, tagline, actor y director,  devuelve las peliculas con toda su informacion
    '''
    def buscarPeliculasTodosLosFiltros(self, titulo,tagline, actor, director):
        resultados = self.driver.execute_query("MATCH (m:Movie) WHERE m.title =~ '(?i).*{}.*'"
                                                "MATCH (m) WHERE m.tagline =~ '(?i).*{}.*'"
                                                "MATCH (p:Person)-[d:DIRECTED]-(m) where p.name = $name1 "  
                                                "MATCH (p2:Person)-[r:ACTED_IN]-(m) where p2.name = $name2 "
                                                "RETURN m.title, m.tagline, m.released, m.votes".format(titulo,tagline), name1 = director,name2 = actor
                                                )
        datos = self.recopilarDatosPeliculas(resultados)
        return datos
    '''
    Busca coincidencias basandose en el titulo, tagline y actor,  devuelve las peliculas con toda su informacion
    '''
    def buscarPeliculasxTituloTaglineActor(self, titulo,tagline, actor):
        resultados = self.driver.execute_query("MATCH (m:Movie) WHERE m.title =~ '(?i).*{}.*'"
                                                "MATCH (m) WHERE m.tagline =~ '(?i).*{}.*'" 
                                                "MATCH (p:Person)-[r:ACTED_IN]-(m) where p.name = $name "
                                                "RETURN m.title, m.tagline, m.released, m.votes".format(titulo,tagline),name = actor
                                                )
        datos = self.recopilarDatosPeliculas(resultados)
        return datos

    '''
    Busca coincidencias basandose en el titulo, tagline y director,  devuelve las peliculas con toda su informacion
    '''
    def buscarPeliculasxTituloTaglineDirector(self, titulo,tagline, director):
        resultados = self.driver.execute_query("MATCH (m:Movie) WHERE m.title =~ '(?i).*{}.*'"
                                                "MATCH (m) WHERE m.tagline =~ '(?i).*{}.*'" 
                                                "MATCH (p:Person)-[d:DIRECTED]-(m) where p.name = $name "
                                                "RETURN m.title, m.tagline, m.released, m.votes".format(titulo,tagline),name = director
                                                )
        datos = self.recopilarDatosPeliculas(resultados)
        return datos

    '''
    Busca coincidencias basandose en el tagline, actor y director,  devuelve las peliculas con toda su informacion
    '''
    def buscarPeliculasxTaglineActorDirector(self, tagline,actor, director):
        resultados = self.driver.execute_query("MATCH (m:Movie) WHERE m.tagline =~ '(?i).*{}.*'" 
                                        "MATCH (p:Person)-[d:DIRECTED]-(m) where p.name = $name1 "  
                                                "MATCH (p2:Person)-[r:ACTED_IN]-(m) where p2.name = $name2 "
                                                "RETURN m.title, m.tagline, m.released, m.votes".format(tagline), name1 = director,name2 = actor
                                            
                                                )
        datos = self.recopilarDatosPeliculas(resultados)
        return datos
    '''
    Busca coincidencias basandose en el titulo, actor y director,  devuelve las peliculas con toda su informacion
    '''
    def buscarPeliculasxTituloActorDirector(self, titulo,actor, director):
        resultados = self.driver.execute_query("MATCH (m:Movie) WHERE m.title =~ '(?i).*{}.*'"
                                                "MATCH (p:Person)-[d:DIRECTED]-(m) where p.name = $name1 "  
                                                "MATCH (p2:Person)-[r:ACTED_IN]-(m) where p2.name = $name2 "
                                                "RETURN m.title, m.tagline, m.released, m.votes".format(titulo), name1 = director,name2 = actor
                                                )
        datos = self.recopilarDatosPeliculas(resultados)
        return datos


    '''
    Busca coincidencias basandose en el titulo y  tagline,  devuelve las peliculas con toda su informacion
    '''
    def buscarPeliculasxTituloTagline(self, titulo,tagline):
        resultados = self.driver.execute_query("MATCH (m:Movie) WHERE m.title =~ '(?i).*{}.*'"
                                                "MATCH (m) WHERE m.tagline =~ '(?i).*{}.*'" 
                                                "RETURN m.title, m.tagline, m.released, m.votes".format(titulo,tagline)
                                                )
        datos = self.recopilarDatosPeliculas(resultados)
        return datos

    '''
    Busca coincidencias basandose en el tagline y actor,  devuelve las peliculas con toda su informacion
    '''
    def buscarPeliculasxTaglineActor(self, tagline, actor):
        resultados = self.driver.execute_query("MATCH (m:Movie) WHERE m.tagline =~ '(?i).*{}.*'" 
                                                "MATCH (p:Person)-[r:ACTED_IN]-(m) where p.name = $name "
                                                "RETURN m.title, m.tagline, m.released, m.votes".format(tagline),name = actor
                                                )
        datos = self.recopilarDatosPeliculas(resultados)
        return datos

    '''
    Busca coincidencias basandose en el titulo y actor,  devuelve las peliculas con toda su informacion
    '''
    def buscarPeliculasxTituloActor(self, titulo, actor):
        resultados = self.driver.execute_query("MATCH (m:Movie) WHERE m.title =~ '(?i).*{}.*'"
                                                "MATCH (p:Person)-[r:ACTED_IN]-(m) where p.name = $name "
                                                "RETURN m.title, m.tagline, m.released, m.votes".format(titulo),name = actor
                                                )
        datos = self.recopilarDatosPeliculas(resultados)
        return datos
    '''
    Busca coincidencias basandose en el titulo y director,  devuelve las peliculas con toda su informacion
    '''
    def buscarPeliculasxTituloDirector(self, title, director):
        resultados = self.driver.execute_query("MATCH (m:Movie) WHERE m.title =~ '(?i).*{}.*'" 
                                        "MATCH (p:Person)-[d:DIRECTED]-(m) where p.name = $name "
                                                "RETURN m.title, m.tagline, m.released, m.votes".format(title), name = director 
                                                )
        datos = self.recopilarDatosPeliculas(resultados)
        return datos
    '''
    Busca coincidencias basandose en el actor y director,  devuelve las peliculas con toda su informacion
    '''
    def buscarPeliculasxActorDirector(self, actor, director):
        resultados = self.driver.execute_query(
                                        "MATCH (p:Person)-[d:DIRECTED]-(m:Movie) where p.name = $name1 "  
                                                "MATCH (p2:Person)-[r:ACTED_IN]-(m) where p2.name = $name2 "
                                                "RETURN m.title, m.tagline, m.released, m.votes", name1 = director,name2 = actor
                                            
                                                )
        datos = self.recopilarDatosPeliculas(resultados)
        return datos
    '''
    Busca coincidencias basandose en el tagline y director,  devuelve las peliculas con toda su informacion
    '''
    def buscarPeliculasxTaglineDirector(self, tagline, director):
        resultados = self.driver.execute_query("MATCH (m:Movie) WHERE m.tagline =~ '(?i).*{}.*'" 
                                                "MATCH (p:Person)-[d:DIRECTED]-(m) where p.name = $name "
                                                "RETURN m.title, m.tagline, m.released, m.votes".format(tagline),name = director
                                                )
        datos = self.recopilarDatosPeliculas(resultados)
        return datos
