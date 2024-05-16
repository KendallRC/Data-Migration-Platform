from config.mongo_connector import get_mongo_connector
from repository.mongoDBRepository import MongoDBRepository
from config.neo4j_connector import get_neo4j_connector
from repository.neo4jRepository import Neo4jRepository

cnx = get_mongo_connector()
NEO4J_PASSWORD = "movies"
NEO4J_USERNAME = "movies"
NEO4J_URL = "neo4j+s://demo.neo4jlabs.com:7687"
neo4jRepository = Neo4jRepository(get_neo4j_connector(NEO4J_USERNAME,NEO4J_PASSWORD,NEO4J_URL),MongoDBRepository(cnx))

director = "Lana Wachowski"
user = "Brandon"

print(neo4jRepository.getPeliculasDirigidas(director,user))

