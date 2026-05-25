import sqlite3
import pandas as p
database="Database.sqlite"
connection=sqlite3.connect(database)
read=p.read_sql("""select * from sqlite_master where type='table';""",connection)
print(read)
read = p.read_sql("""select name from pragma_table_info('Match')""",connection)
print(read)
read1 = p.read_sql("""select name from pragma_table_info('Team')""",connection)
print(read1)

read2 = p.read_sql("""select name from pragma_table_info('Venue')""",connection)
print(read2)
read3 = p.read_sql("""select name from pragma_table_info('City')""",connection)
print(read3)
#Season ID, Match ID, Venue Name, City Name, and Winning Team
read4=p.read_sql("""select Match.Match_Id,Match.Season_Id,Venue.Venue_Id,City.City_Id,Team.Team_Name from Match M inner join Venue V on M.Venue_Id ==V.Venue_Id inner join  City on V.City_Id==City.City_Id inner join Team on M.Team_1==Team.Team_Name""",connection)
print(read4)
