from constantes import (
    LOCAL_ORACLE_CLIENT,
    HOST_BD_SAUDE,
    PASSWORD_BD_SAUDE,
    PORT_BD_SAUDE,
    SERVICE_NAME_BD_SAUDE,
    USER_BD_SAUDE,
    HOST_BD_SOCIAL,
    PASSWORD_BD_SOCIAL,
    PORT_BD_SOCIAL,
    SERVICE_NAME_BD_SOCIAL,
    USER_BD_SOCIAL,
    RECIEVER_EMAIL,
    SENDER_EMAIL,
    SENDER_EMAIL,
    PASS_EMAIL

)
from models.bd_models import BancoDados
from models.emial_model import EmailModel
from services.queries_service import QueriesService
from controls.aniversariantes import gerar_csv_aniversariantes, get_aniversariantes
from controls.data import nome_mes_posterior


if __name__ == '__main__':
    try:
        banco_social = BancoDados(
            user=USER_BD_SOCIAL,
            password=PASSWORD_BD_SOCIAL,
            host=HOST_BD_SOCIAL,
            port=PORT_BD_SOCIAL,
            service_name=SERVICE_NAME_BD_SOCIAL,
            lib_dir=LOCAL_ORACLE_CLIENT,
        )
        banco_saude = BancoDados(
            user=USER_BD_SAUDE,
            password=PASSWORD_BD_SAUDE,
            host=HOST_BD_SAUDE,
            port=PORT_BD_SAUDE,
            service_name=SERVICE_NAME_BD_SAUDE,
            lib_dir=LOCAL_ORACLE_CLIENT,
        )

        service_social = QueriesService(banco_social.engine)
        service_saude = QueriesService(banco_saude.engine)
        associados = service_social.get_associados()
        saude = service_saude.get_saude()

        aniversariantes = get_aniversariantes(associados, saude)
        gerar_csv_aniversariantes(aniversariantes)

        email = EmailModel(
            smtp_server="smtp.gmail.com",
            smtp_port=465,
            username=SENDER_EMAIL,
            password=PASS_EMAIL,
        )

        email.send_email(
            subject=f"Aniversariantes do mês - {nome_mes_posterior()}",
            body=f"Segue o arquivo em anexo os aniversariantes do mês de {nome_mes_posterior()}.",
            to_email=RECIEVER_EMAIL,
            attachment_path="aniversariantes.csv",
        )


    except Exception as exc:
        print("Erro ao conectar com o banco:")
        print(exc)
        raise
