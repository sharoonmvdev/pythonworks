
#Movie [id,title,genre,language,run_time]
#add_movie
#list_movie
#update
#delete


class Movie:

    def __init__(self):

        self.films = []

    def add_movie(self,**kwargs):  #**kwargs take data as dictionary

        self.films.append(kwargs)

        print("Movie has to been added")

    def list_movie(self):

        print(self.films)

    def retrieve_movie(self,id=None):

        data = [m   for m in self.films  if m["id"]==id ][0]

        print(data)

    def update_movie(self,id=None,**kwargs):

        movie = [m   for m in self.films  if m["id"]==id][0]

        movie.update(kwargs)

        print("Movie has been updated...")

    def destroy_movie(self,id=None):

        movie = [m   for m in self.films   if m["id"]==id][0]

        self.films.remove(movie)

        print("Movie has been deleted..")

movie_instance = Movie()

movie_instance.add_movie(id=1,title="kgf",genre="action",language="telungu",runtime =160)
movie_instance.add_movie(id=2,title="kgf2",genre="action",language="telungu",runtime =190)
movie_instance.add_movie(id=3,title="RRR",genre="action",language="telungu",runtime =170)

movie_instance.update_movie(id=3,genre="drama",runtime=195)

movie_instance.retrieve_movie(id=2)

movie_instance.destroy_movie(id=1)

movie_instance.list_movie()



