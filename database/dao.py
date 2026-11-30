from database.DB_connect import DBConnect
from model.bonifico import Bonifico
from model.filiale import Filiale

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def read_all_filiali():
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                cursor.execute("SELECT * FROM filiale ORDER BY id")
                result = []
                for row in cursor:
                    filiale = Filiale(**row)
                    result.append(filiale)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()

    @staticmethod
    def read_all_bonifici():
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                cursor.execute("SELECT * FROM bonifico")
                result = []
                for row in cursor:
                    bonifico = Bonifico(**row)
                    result.append(bonifico)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()


