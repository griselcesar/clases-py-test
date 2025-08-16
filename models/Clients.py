class Client:

  def __init__(self,name:str='',address:str='',age:int=0):
    self.__name:str = name
    self.__address:str = address
    self.__age:int = age


  def __str__(self)->str:
    return f'name:{self.__name}, address:{self.__address}, age:{self.__age}'


  def get_tuple(self)->tuple:
    return (self.__name, self.__address, self.__age)


  def get_name(self)->str:
    return self.__name


  def get_address(self)->str:
    return self.__address


  def get_age(self)->int:
    return self.__age


  def set_name(self, name:str):
    if name and isinstance(name,str):
      self.__name:str = name
      return self.__name
    else:
      raise TypeError('el argumento debe ser de tipo str')


  def set_address(self, address:str):
    if address and isinstance(address,str):
      self.__address:str = address
      return self.__address
    else:
      raise TypeError('el argumento debe ser de tipo str')


  def set_age(self, age:int):
    if age and isinstance(age,int):
      self.__age:str = age
      return self.__age
    else:
      raise TypeError('el argumento debe ser de tipo int')