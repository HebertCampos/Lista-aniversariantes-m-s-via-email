import os

import cx_Oracle
from sqlalchemy import create_engine


class BancoDados:
    _client_initialized = False

    def __init__(self, user, password, host, port, service_name, lib_dir=None):
        self.user = user
        self.password = password
        self.host = host
        self.port = int(port)
        self.service_name = service_name
        self.lib_dir = lib_dir or os.getenv("ORACLE_CLIENT_LIB_DIR")
        self.engine = self.create_engine()

    def create_engine(self):
        if self.lib_dir and not self.__class__._client_initialized:
            cx_Oracle.init_oracle_client(lib_dir=self.lib_dir)
            self.__class__._client_initialized = True

        url = (
            f"oracle+cx_oracle://{self.user}:{self.password}@"
            f"{self.host}:{self.port}/?service_name={self.service_name}"
        )
        # print(f"Tentando conectar com: {url}")
        return create_engine(url, future=True, pool_pre_ping=True)
