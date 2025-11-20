import mysql.connector

class CConexion:

    def ConexcionBaseDatos():
        try:
            miConexion= mysql.connector.connect(host='127.0.0.1',database='clinica',user='root',password='root')
            print("ok conexion")
            return miConexion
        except mysql.connector.Error as error:
            print("Error al conectar a la base {}".format(error))
            return miConexion


#cur= miConexion.cursor()
#cur.execute(sql)
#registro=cur.fetchall()
#for nombre, matricula in cur.fetchall():
 #   print(nombre, " -- ",matricula)

#miConexion.close()