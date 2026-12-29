from pydantic import ValidationError

from buzon.tiempo import RespuestaTiempo

recortada = '{"daily": {"temperature_2m_min": [-8.9]}}'
try:
    RespuestaTiempo.model_validate_json(recortada)
except ValidationError as error:
    print(error)
