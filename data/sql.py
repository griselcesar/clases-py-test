import sqlite3 as sql
from models.Clients import Client


def create_con():
  con = sql.connect('database.db')
  return con

def close_con(con):
  con.commit()
  con.close()


def create_table_clients():

  con = create_con()
  
  query = ''' CREATE TABLE IF NOT EXISTS clients(
    uid INTEGER NOT NULL,
    name TEXT NOT NULL,
    address TEXT NOT NULL,
    age INTEGER NOT NULL,
    PRIMARY KEY('uid' AUTOINCREMENT)
    )'''

  cur = con.cursor()
  cur.execute(query)

  close_con(con)


def get_all_clients():

  con = create_con()

  query = 'SELECT * FROM clients'

  cur = con.cursor()
  cur.execute(query)

  clients = cur.fetchall()

  return clients

  close_con(con)


def create_client(client:Client):

  if client and isinstance(client,Client):

    con = create_con()
    query = 'INSERT INTO clients(name, address, age) VALUES(?,?,?)'

    cur = con.cursor()
    cur.execute(query,client.get_tuple())

    close_con(con)
  else:
    raise TypeError('los datos no son de un objeto de clase client')


def get_client_by_id(uid):

  con = create_con()

  query = 'SELECT * FROM clients WHERE uid=?'

  cur = con.cursor()
  cur.execute(query,(uid,))
  client = cur.fetchone()
  return client
  close_con(con)