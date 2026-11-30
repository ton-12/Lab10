from database.DB_connect import DBConnect
from model.filiale import Filiale


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_all_filiali():
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Errore di connessione al database.")
            return result

        cursor = cnx.cursor(dictionary=True)
        query = """
                SELECT id, codice, nome, citta, provincia, latitudine, longitudine
                FROM filiale
                """
        cursor.execute(query)

        for row in cursor:
            result.append(Filiale(**row))

        cursor.close()
        cnx.close()
        return result

    @staticmethod
    def get_collegamenti():
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Errore di connessione al database.")
            return result

        cursor = cnx.cursor(dictionary=True)
        query = """
                SELECT LEAST(id_filiale_origine, id_filiale_destinazione)    AS id_f1,
                       GREATEST(id_filiale_origine, id_filiale_destinazione) AS id_f2,
                       AVG(importo)                                          AS importo_medio
                FROM bonifico
                WHERE id_filiale_origine <> id_filiale_destinazione
                GROUP BY id_f1, id_f2
                """
        cursor.execute(query)

        for row in cursor:
            result.append((row["id_f1"], row["id_f2"], float(row["importo_medio"])))

        cursor.close()
        cnx.close()
        return result
