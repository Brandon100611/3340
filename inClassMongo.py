'''Some in class pymongo stuff that I'm
doing with my students.
            author: Kyle Burke.'''
 
import pymongo
print("Successfully downloaded pymongo!")
client = pymongo.MongoClient()
database = client['in_class']
collection = database['movies']
 
#Test live connection
collection.delete_many({})
print("MongoDB is downloaded and running!")
 
movie = {
    "title": "Transformers: The Movie",
    "year" : 1986
}
collection.insert_one(movie)
 
movie = {
    "_id" : "JunoMovie2007",
    "title" : "Juno",
    "year" : 2007,
    "stars" : ["Michael Cera", "Elliot Page"]
}
collection.insert_one(movie)
 
movies = collection.find({
    "title" : "Juno"
})
print(movies)
#print(len(movies)) #Not a list!
for movie in movies:
    print(movie)
    print(movie['year'])
 
movie = collection.find_one({
    "title" : "Juno"
})
print(movie)
 
 
babysitterMovies = []
movie = {
    "title" : "The Babysitter",
    "year" : 1995,
    "stars" : ["Alicia Silverstone",
               "Jeremy London"]
}
babysitterMovies.append(movie)
 
movie = {
    "title" : "The Babysitter",
    "year" : 2017,
    "stars" : ["Bella Thorne",
               "Samara Weaving"]
}
babysitterMovies.append(movie)
collection.insert_many(babysitterMovies)
 
movies = collection.find({
    "title" : "The Babysitter"
})
for movie in movies:
    print(movie)
 
#let's try deleting!
deleteJunoDict = {
    "title" : "Juno"
}
collection.delete_one(deleteJunoDict)
 
movie = collection.find_one({"title" : "Juno"})
print(movie)
 
 
#Something is wrong with this one!
movie = {
    "title" : "Bill and Ted's Excellent Adventure",
    "year" : 1988,
    "stars" : ["Alex Winter", 'George Carlin']
}
 
collection.insert_one(movie)
 
print()
print("This is incorrect:", collection.find_one({
    "title" : "Bill and Ted's Excellent Adventure"
}))
 
print()
print("Fixing it...")
 
search_dict = {
    "title" : "Bill and Ted's Excellent Adventure",
    "year" : 1988
}
change_dict = {
    '$set' : { "year" : 1989 }
}
 
collection.update_one(search_dict, change_dict)
 
print()
print("Fixed? ", collection.find_one({
    "title" : "Bill and Ted's Excellent Adventure"
}))
 
 
movie = {
    "title" : "Bill and Ted's Bogus Journey",
    "year" : 1991,
    "stars" : ["Alex Winter", 'George Carlin']
}
 
collection.insert_one(movie)
 
 
movie = {
    "title" : "Bill and Ted Face the Music",
    "year" : 2020,
    "stars" : ["Alex Winter", 'George Carlin']
}
 
collection.insert_one(movie)
 
print()
print("The Bill and Ted movies are missing Ted as a star.")
movies = collection.find({
    'stars' : { '$elemMatch' : { '$eq' : 'Alex Winter' }}
})
for movie in movies:
    print(movie)
 
print()
print("Let's change them!")
search_dict = {
    'stars' : { '$elemMatch' : { '$eq' : 'Alex Winter' }}
}
change_dict = {
    '$push' : { 'stars' : 'Keanu Reeves' }
}
#update_many
collection.update_many(search_dict, change_dict)
print()
print("Here are the updated movies:")
movies = collection.find({
    'stars' : { '$elemMatch' : { '$eq' : 'Alex Winter' }}
})
for movie in movies:
    print(movie)
 
print()
print("Here are all our movies from before 2003:")
movies = collection.find({
    'year' : { '$lt' : 2003 }
})
for movie in movies:
    print(movie)
 
 
 
print()
print("Here are all our movies from 1986 and 1991:")
movies = collection.find({
    'year' : { '$in' : [1986, 1991] }
})
for movie in movies:
    print(movie)
 
 
movie = {
    "title" : "The Matrix",
    "year" : 1999,
    "stars" : ["Keanu Reeves",
               'Laurence Fishburne',
               'Carrie-Anne Moss']
}
collection.insert_one(movie)
 
 
movie = {
    "title" : "The Green Mile",
    "year" : 1999,
    "stars" : ["Tom Hanks",
               'Michael Clarke Duncan',
               'Sam Rockwell']
}
collection.insert_one(movie)
 
 
movie = {
    "title" : "Fight Club",
    "year" : 1999,
    "stars" : ["Brad Pitt",
               'Edward Norton',
               'Helena Bonham Carter',
               'Jared Leto']
}
collection.insert_one(movie)
 
 
movie = {
    "title" : "Transformers: Last Knight",
    "year" : 2017,
    "stars" : ["Mark Wahlberg",
               'Anthony Hopkins',
               'John Turturro',
               'Isabella Merced']
}
collection.insert_one(movie)
 
 
movie = {
    "title" : "Morbius",
    "year" : 2022,
    "stars" : ["Jared Leto",
               'Matt Smith',
               'Tyrese Gibson',
               'Michael Keaton']
}
collection.insert_one(movie)
 
print()
print("Here are all movies with Keanu Reeves:")
movies = collection.find({
    'stars' : { '$elemMatch' : { '$eq' : 'Keanu Reeves' }}
})
for movie in movies:
    print(movie)
 
 
star = {
    '_id' : 'Keanu Reeves',
    'birth date' : '09/02/1964'
}
collection.insert_one(star)
star = {
    '_id' : 'Adam Sandler',
    'birth date' : '09/09/1966'
}
collection.insert_one(star)
 
print()
print("Here are all actors:")
movies = collection.find({
    'birth date' : { '$exists' : True }
})
for movie in movies:
    print(movie)
 
print()
print("Here are all movies:")
movies = collection.find({
    'birth date' : { '$exists' : False }
})
for movie in movies:
    print(movie)
 
print()
print("Here are all movies without Keanu Reeves (this doesn't work):")
movies = collection.find({
    'stars' : {'$elemMatch' :
                 { '$not' : {'$eq' : 'Keanu Reeves'}}}
})
for movie in movies:
    print(movie)
 
print()
print("Here are all movies (better query):")
movies = collection.find({
    'birth date' : { '$exists' : False },
    'title' : { '$exists' : True },
    'year' : { '$exists' : True}
})
for movie in movies:
    print(movie)
 
print()
print("Here are all movies with Jeremy London or Samara Weaving:")
search_dict = {
    'stars' : { '$elemMatch' :
                { '$in' : ['Samara Weaving',
                           'Jeremy London']}}
}
print(search_dict)
movies = collection.find(search_dict)
for movie in movies:
    print(movie)
 
#TODO: Kyle needs to fix this
print()
print("Here are all movies with Jeremy London or Samara Weaving:")
search_dict = {
    'stars' : { '$elemMatch' :
                  { '$or' :
                    [ { '$eq' : 'Samara Weaving'},
                      { '$eq' : 'Jeremy London'}]}}
}
print(search_dict)
##movies = collection.find(search_dict)
##for movie in movies:
##    print(movie)
 
print()
print("Here are all movies named The Babysitter or The Matrix:")
search_dict = {
    '$or' : [ { 'title' : 'The Matrix' },
              { 'title' : 'The Babysitter' }]
}
print(search_dict)
movies = collection.find(search_dict)
for movie in movies:
    print(movie)
 
print()
print("Here are all movies with two stars:")
search_dict = {
    'stars' : { '$size' : 2 }
}
print(search_dict)
movies = collection.find(search_dict)
for movie in movies:
    print(movie)
 
print()
print("Here are all movies with Keanu Reeves and Alex Winter:")
search_dict = {
    'stars' : { '$all' : [ 'Keanu Reeves', 'Alex Winter'] }
}
print(search_dict)
movies = collection.find(search_dict)
for movie in movies:
    print(movie)
 
print()
print("Here are all movies from an even year:")
search_dict = {
    'year' : { '$mod' : [ 2, 0] }
}
print(search_dict)
movies = collection.find(search_dict)
for movie in movies:
    print(movie)
 
print()
print("Using aggregation to get all movies, sorted:")
results = collection.aggregate([
    { '$match' : {
        'stars' : { '$type' : 'array' },
        'title' : { '$type' : 'string' },
        'year' : { '$type' : 'int' } }
    },
    { '$sort' : { 
                  'year' : pymongo.DESCENDING,
                  'title' : pymongo.ASCENDING}}
])
 
for result in results:
    print(result)
 
print()
print("Using aggregation to get all movies, group by year:")
results = collection.aggregate([
    { '$match' : {
        'stars' : { '$type' : 'array' },
        'title' : { '$type' : 'string' },
        'year' : { '$type' : 'int' } }
    },
    { '$group' : {
        '_id' : '$year',
        'num movies' : { '$sum' : 1 },
        'max stars' : { '$max' : { '$size' : '$stars' } }}
    },
    { '$sort' : { 
                  'num movies' : pymongo.DESCENDING}}
])
 
for result in results:
    print(result)
 
print()
print("Using project to show the number of actors:")
results = collection.aggregate([
    { '$match' : {
        'stars' : { '$type' : 'array' },
        'title' : { '$type' : 'string' },
        'year' : { '$type' : 'int' } }
    },
    { '$project' : {
        'title' : 1,
        '_id' : '$title',
        'num stars' : { '$size' : '$stars' }}
    },
    { '$sort' : { 
                  'num stars' : pymongo.DESCENDING}}
])
 
for result in results:
    print(result)
 
 
print()
print("Creating an index (you won't see anything, but okay.)")
 
 
 
 