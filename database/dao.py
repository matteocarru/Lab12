from database.DB_connect import DBConnect
from model.magazzino import Magazzino
from model.rotta import Rotta

class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    # TODO


    @staticmethod
    def get_all_magazzini() -> list[Magazzino] | None:

        conn = DBConnect.get_connection()
        if conn is None:
            print("❌ Errore di connessione al database.")
            return None
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                cursor.execute("SELECT * FROM magazzino")
                result = []
                for row in cursor:
                    magazzino = Magazzino(
                        id=row["id"],
                        nome=row["nome"],
                        citta=row["citta"],
                        superficie=float(row["superficie"]),
                        capienza=row["capienza"],
                        attivo=bool(row["attivo"])
                    )
                    result.append(magazzino)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()

    @staticmethod
    def get_all_rotte(year: int) -> list[Rotta] | None:

        conn = DBConnect.get_connection()
        if conn is None:
            print("❌ Errore di connessione al database.")
            return None
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                cursor.execute("SELECT * FROM rotta WHERE anno <= %s", (year,))
                result = []
                for row in cursor:
                    rotta = Rotta(
                        id=row["id"],
                        id_magazzino1=row["id_magazzino1"],
                        id_magazzino2=row["id_magazzino2"],
                        distanza=float(row["distanza"]),
                        tipo_strada=row["tipo_strada"],
                        durata=str(row["durata"]),
                        anno=row["anno"]
                    )
                    result.append(rotta)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()
