from models.Clients import Client
from data.sql import (create_table_clients,
  get_all_clients,
  create_client,
  get_client_by_id)

create_table_clients()


def crear_cliente():
  name = input('Ingrese un nombre: ')
  address = input('Ingrese una direccion: ')
  age = int(input('Ingrese una edad: '))


  if name and address and age:
    if isinstance(name,str) and isinstance(address, str) and isinstance(age,int):
      client = Client(name,address,age)
      create_client(client)
    else:
      print('los datos no son del tipo deseado')
  else:
    print('debe ingresar todo los datos')



def listar_clientes():
  clients = get_all_clients()
  print('Lista de clientes registrados')
  for client in clients:
    print(client)



def obtener_cliente():
  uid = int(input('Ingrese un id: '))

  if uid and isinstance(uid,int):
    client = get_client_by_id(uid)
    if client:
      print(client)
    else:
      print('cliente no encontrado')
  else:
    print('id no valido')


def mostrar_menu():
  print('########################')
  print('##  Menu de opciones  ##')
  print('########################')
  print('# 1- Lista de clientes #')
  print('# 2- Crear un cliente  #')
  print('# 3- Buscar por ID     #')
  print('# 4- Salir             #')
  print('########################')
  op = int(input('Ingrese una opcion: '))

  if op == 4:
    print('################################')
    print('# Gracias por usar el programa #')
    print('################################')
  elif op == 1:
    listar_clientes()
  elif op == 2:
    crear_cliente()
  elif op == 3:
    obtener_cliente()
  else:
    print('opcion no valida')
    mostrar_menu()


mostrar_menu()