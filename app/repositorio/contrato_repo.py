from app.db import get_connection

class ContratoRepository:

    @staticmethod
    def create(data):
        conn = get_connection()
        cur = conn.cursor()

        query = """
        INSERT INTO contrato (data_inicio, data_fim, valor_mensal, dia_vencimento, status, inquilino_cpf, imovel_id)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        RETURNING *;
        """

        cur.execute(query, (
            data["data_inicio"],
            data["data_fim"],
            data["valor_mensal"],
            data["dia_vencimento"],
            data.get("status", "Ativo"),
            data["inquilino_cpf"],
            data["imovel_id"]
        ))

        result = cur.fetchone()
        conn.commit()
        conn.close()
        return result

    @staticmethod
    def get_all():
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM contrato ORDER BY id_contrato;")
        result = cur.fetchall()
        conn.close()
        return result

    @staticmethod
    def get_by_id(id_contrato):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM contrato WHERE id_contrato=%s;", (id_contrato,))
        result = cur.fetchone()
        conn.close()
        return result

    @staticmethod
    def update(id_contrato, data):
        conn = get_connection()
        cur = conn.cursor()

        query = """
        UPDATE contrato
        SET data_inicio=%s, data_fim=%s, valor_mensal=%s, dia_vencimento=%s, status=%s,
            inquilino_cpf=%s, imovel_id=%s
        WHERE id_contrato=%s
        RETURNING *;
        """

        cur.execute(query, (
            data["data_inicio"],
            data["data_fim"],
            data["valor_mensal"],
            data["dia_vencimento"],
            data.get("status", "Ativo"),
            data["inquilino_cpf"],
            data["imovel_id"],
            id_contrato
        ))

        result = cur.fetchone()
        conn.commit()
        conn.close()
        return result

    @staticmethod
    def delete(id_contrato):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM contrato WHERE id_contrato=%s RETURNING id_contrato;", (id_contrato,))
        result = cur.fetchone()
        conn.commit()
        conn.close()
        return result

    # -------- PROCEDURE --------
    @staticmethod
    def encerrar_contrato(id_contrato):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("CALL prc_encerrar_contrato(%s);", (id_contrato,))
        conn.commit()
        conn.close()
        return {"mensagem": "Contrato encerrado com sucesso"}

    # -------- FUNÇÃO --------
    @staticmethod
    def qtd_contratos_ativos():
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT fn_qtd_contratos_ativos();")
        result = cur.fetchone()
        conn.close()
        return result
