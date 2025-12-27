My_Dict = {'Name':'Daud', 'Age':14, 'Year':'Year_Nine'}
print(My_Dict['Name'])
print(My_Dict['Age'])
print(My_Dict['Year'])
My_Dict['Age']=13
My_Dict['Gender']='Male'
print("dictionary-",My_Dict)
print(My_Dict.pop('Year'))
print(My_Dict)
print(My_Dict.popitem())
print(My_Dict)
print(My_Dict.clear())
del My_Dict
print(My_Dict)