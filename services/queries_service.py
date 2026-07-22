from sqlalchemy import text
import pandas as pd


class QueriesService:
    def __init__(self, engine):
        self.engine = engine

    def get_associados(self):
        query = text(
            """
            SELECT
                A.NOM_ASSOCIADO AS NOME,
                A.DAT_NASCIMENTO AS DATA,
                A.NUM_CPF AS CPF,
                'SOCIAL' AS ORIGEM
            FROM
                SOC_ASSOCIADO A
            WHERE
                A.FLG_EXCLUSAO = 'N'
                AND A.IND_ASSOCIADO = 'S'
                AND EXTRACT(MONTH FROM A.DAT_NASCIMENTO) = EXTRACT(MONTH FROM ADD_MONTHS(SYSDATE, 1))
            """
        )
        df = pd.read_sql_query(query, self.engine).astype(str)
        return df

    def get_saude(self):
        query = text(
            """
            SELECT 
                USUA.CNOMEUSUA AS NOME,
                USUA.DNASCUSUA AS DATA,
                USUA.C_CPFUSUA AS CPF,
                'SAUDE' AS ORIGEM
            FROM 
                HSSUSUA USUA
            WHERE
                USUA.CSITUUSUA = 'A' 
                AND USUA.NNUMETITU = 4820 
                AND EXTRACT(MONTH FROM USUA.DNASCUSUA) = EXTRACT(MONTH FROM ADD_MONTHS(SYSDATE, 1))

            """
        )
        df = pd.read_sql_query(query, self.engine).astype(str)
        return df
    