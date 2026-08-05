import sqlite3

class Database():
    def __init__(self):
        self.connection = sqlite3.connect("instagram.db")
        self.cursor = self.connection.cursor()

        self.cursor.execute("create table if not exists users (id text primary key, fullname text, username text, picture text, private bool, verified bool)")
        self.cursor.execute("create table if not exists followings(source text, destination text, primary key (source,destination))")
        self.cursor.execute("create table if not exists queue(id text unique)")
        self.cursor.execute("create table if not exists visited(id text primary key, visit integer, revisit integer, count integer default 1)")
        self.cursor.execute("create table if not exists dead(id text unique)")

        self.cursor.execute("create index if not exists idx_followings_source on followings(source)");
        self.cursor.execute("create index if not exists idx_fullname_users on users(fullname)");
        self.cursor.execute("create index if not exists idx_username_users on users(username)");

    def save_users(self, users):
        self.cursor.executemany("insert into users values(?,?,?,?,?,?) on conflict(id) do update set fullname=excluded.fullname, username=excluded.username, picture=excluded.picture, private=excluded.private, verified=excluded.verified", users)
        self.connection.commit()

    def get_user(self, id):
        response = self.cursor.execute("select * from users where id=?", (id,))
        return response.fetchone()

    def get_user_by_username(self, username):
        response = self.cursor.execute("select * from users where username=?", (username,))
        return response.fetchone()

    def save_followings(self, followings):
        self.cursor.executemany("insert or ignore into followings values(?,?)", followings)
        self.connection.commit()

    def get_followings(self, source):
        response = self.cursor.execute("select destination from followings where source=?", (source,))
        response = [resp[0] for resp in response]
        return response

    def save_visited(self, visited):
        self.cursor.execute("insert into visited values(?, ?, ?, ?) on conflict(id) do update set revisit=excluded.revisit, count=visited.count+1", visited)
        self.connection.commit()
    
    def is_visited(self, id):
        result = self.cursor.execute("select * from visited where id=? limit 1", (id,))
        return True if result.fetchone() else False

    def save_queue(self, queue):
        self.cursor.executemany("insert or ignore into queue values(?)", queue)
        self.connection.commit()

    def get_next_id(self):
        result = self.cursor.execute("select id from queue limit 1")
        return result.fetchone()[0]

    def detele_next_id(self):
        id = (self.get_next_id(),)
        self.cursor.execute("delete from queue where id = ?", id)
        self.connection.commit()

    def save_dead(self, id):
        self.cursor.execute("insert or replace into dead values(?)", (id,))
        self.connection.commit()

    def get_deads(self): # 7777 892         7749 920
        result = self.cursor.execute("select id from dead")
        result = [result[0] for result in result.fetchall()]
        return result

    def delete_dead(self, id):
        self.cursor.execute("delete from dead where id=?", (id,))
        self.connection.commit()