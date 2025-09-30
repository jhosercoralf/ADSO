menus=True
validador1=0
contlibros=0
#Datos libro
Codigobiblioteca=4
nombre_libro=""
nombre_autor="" 
numero_paginas=0
fecha_prestamo=[0,0,0]
libro={'Nombre_libro':nombre_libro,
        'Nombre_autor':nombre_autor,
        'Numero_pag':numero_paginas,
        'Fecha_prestamo':fecha_prestamo,
        'codigo_biblioteca':Codigobiblioteca}
libros_biblioteca1=[{'Nombre_libro':"libro1",
        'Nombre_autor':"autor1",
        'Numero_pag':.55,
        'Fecha_prestamo':fecha_prestamo,
        'codigo_biblioteca':4}]
#datos Director
director1={'Nombre':"Nombre_Director1",
         'Apellido':"Apellido_director1",
         'Cedula':1111}
director2={'Nombre':"Nombre_Director2",
         'Apellido':"Apellido_director2",
         'Cedula':2222}
director3={'Nombre':"Nombre_Director3",
         'Apellido':"Apellido_director3",
         'Cedula':3333}
#datos Biblioteca
biblioteca1={'Nombre':"Biblioteca1",
            'Direccion':"Calle 1",
            'Numero':"1-1",
            'Director':director1,
            'Libros':libros_biblioteca1}
biblioteca2={'Nombre':"Biblioteca2",
            'Direccion':"Calle 2",
            'Numero':"2-2",
            'Director':director2,
            'Libros':libros_biblioteca1}
biblioteca3={'Nombre':"Biblioteca3",
            'Direccion':"Calle 3",
            'Numero':"3-3",
            'Director':director3,
            'Libros':libros_biblioteca1}
bibliotecas=[biblioteca1,biblioteca2,biblioteca3]
while menus==True:
        print(" Menu \n 1. Añadir libro a biblioteca\n 2. Listar nombre delibros de una biblioteca\n" \
        " 3. Modificar nombre de un libro \n 4. Mostrar  nombre de libros con mas de 100 paginas\n 5. Mostrar libros" \
        "en prestamo\n 6. Prestar libro \n 7. Salir")
        menu=int(input("Seleccione una opcion "))
        if menu==1:
                while validador1<300:
                        print("Seleccione la Biblioteca")
                        for i in range(0,3):
                                print("Codigo ",i," ",bibliotecas[i].get('Nombre'))
                        Codigobiblioteca=int(input("Seleccione Codigo para añadir libro "))
                        nombre_libro=input("Digite Nombre del libro ")
                        nombre_autor=input("Digite Nombre del autor del libro ")
                        numero_paginas=input("Digite numero de paginas del libro ")
                        libros_biblioteca1.append({'Nombre_libro':nombre_libro,'Nombre_autor':nombre_autor,
                        'Numero_pag':numero_paginas, 'codigo_biblioteca':Codigobiblioteca})
                        for i in range(len(libros_biblioteca1)):
                                if libros_biblioteca1[i].get('codigo_biblioteca')==Codigobiblioteca:
                                        contlibros=contlibros+1
                                if contlibros>=2:
                                        libros_biblioteca1.pop()
                                        print("LIMITE DE LIBROS ALCANZADO PARA ESTA BIBLIOTECA")
                        validador=input("desea agregar otro libro? ")
                        if validador=="no" or validador=="No":
                                validador1=300
                        if validador=="si" or validador=="Si":
                                contlibros=0
                        validador1=validador1+1
        if menu==2:
                for m in range(0,3):
                        print("Codigo ",m," ",bibliotecas[m].get('Nombre'))
                Codigobiblioteca=int(input("Seleccione codigo de biblioteca de la que desea listar los libros "))
                for i in range(len(libros_biblioteca1)):
                        if libros_biblioteca1[i].get('codigo_biblioteca')==Codigobiblioteca:
                                print("Libros en la Bibliioteca :",libros_biblioteca1[i].get('Nombre_libro'))
        if menu ==3:
                pass
print(libros_biblioteca1)
print(contlibros)

