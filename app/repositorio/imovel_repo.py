from app.db import get_connection

class ImovelRepository:

    @staticmethod
    def create_imovel(data):
        conn = get_connection()
        cur = conn.cursor()

        query = """
        INSERT INTO imovel (endereco, tipo, valor_aluguel, qtd_quartos, area, disponibilidade)
        VALUES (%s, %s, %s, %s, %s, %s)
        RETURNING *;
        """

        cur.execute(query, (
            data["endereco"],
            data["tipo"],
            data["valor_aluguel"],
            data.get("qtd_quartos"),
            data.get("area"),
            data.get("disponibilidade", "Disponível")
        ))

        result = cur.fetchone()
        conn.commit()
        conn.close()
        return result

    @staticmethod
    def get_all():
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM imovel ORDER BY id_imovel;")
        result = cur.fetchall()
        conn.close()
        return result

    @staticmethod
    def get_by_id(id_imovel):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM imovel WHERE id_imovel=%s;", (id_imovel,))
        result = cur.fetchone()
        conn.close()
        return result

    @staticmethod
    def update(id_imovel, data):
        conn = get_connection()
        cur = conn.cursor()

        query = """
        UPDATE imovel
        SET endereco=%s, tipo=%s, valor_aluguel=%s, qtd_quartos=%s, area=%s, disponibilidade=%s
        WHERE id_imovel=%s
        RETURNING *;
        """

        cur.execute(query, (
            data["endereco"],
            data["tipo"],
            data["valor_aluguel"],
            data.get("qtd_quartos"),
            data.get("area"),
            data.get("disponibilidade", "Disponível"),
            id_imovel
        ))

        result = cur.fetchone()
        conn.commit()
        conn.close()
        return result

    @staticmethod
    def delete(id_imovel):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM imovel WHERE id_imovel=%s RETURNING id_imovel;", (id_imovel,))
        result = cur.fetchone()
        conn.commit()
        conn.close()
        return result
