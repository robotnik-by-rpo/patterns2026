from datetime import datetime
from Src.Core.abstract_observation import abstract_observation
from Src.Logics.observer import observer
from Src.Logics.convert_factory import convert_factory
from json import dumps

class logger_observer(abstract_observation):
    __save_file: str = ""
    __convert_factory: convert_factory = None

    def __init__(self, user_save_file: str = "services.log"):
        self.__save_file = user_save_file
        self.__convert_factory = convert_factory()
        observer.add(self)

    def handler(self, event_types: str, params: object):
        dt = datetime.now().isoformat()
        info = f"[{dt}]\tevent={event_types}\tparams={self.__param_to_log(params)}"
        print(info)
        with open(self.__save_file, "a", encoding="utf-8") as file:
            file.write(info+"\n")

    def __param_to_log(self, params: object) -> str:
        if params is None:
            return "None"
        return dumps(self.__convert_factory.serialize(params), ensure_ascii=False)