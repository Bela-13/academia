from typing import Annotated

from pydantic import UUID4, Field
from workout_api.contrib.schemas import BaseSchema


class CentroTreinamentoIn(BaseSchema):
    nome: Annotated[str, Field(description='Nome do centro de treinamento', example='CT King', max_length=20)]
    endereço: Annotated[str, Field(description='Endereço do centro de treimamento', example='Rua das Garças, 110', max_length=60)]
    proprietario: Annotated[str, Field(description='Proprietario do centro de treinamento', example='Jose da Silva', max_length=30)]

class CentroTreinamentoAtleta(BaseSchema):
    nome: Annotated[str, Field(description='Nome do centro de treinamento', example='CT King', max_length=20)]

class CentroTreinamentoOut(CentroTreinamentoIn):
    id: Annotated [UUID4, Field(description= 'Identificador do centro de treinamento')]