from Src.Core.exception import arguments_exception
from Src.Core.validate import validate

"""
DTO class for store id and name domain classes
"""
class model_cleanup_dto:
    __id: str = ""
    __name: str = ""

    def __init__(self, id_dto: str, name: str):
        self.id = id_dto
        self.name = name

    @property
    def id(self) -> str:
        """Getter for id"""
        return self.__id
    
    @id.setter
    def id(self, new_id: str) -> None:
        """Setter for id"""
        self.__id = validate.validated_null_empty_obj(new_id,
                                                      "new id",
                                                      "new id must be str",
                                                      arguments_exception)
        
    @property
    def name(self) -> str:
        """Getter for name"""
        return self.__name
    
    @name.setter
    def name(self, new_name: str) -> None:
        """Setter for name"""
        self.__name = validate.validated_null_empty_obj(new_name,
                                                      "new id",
                                                      "new id must be str",
                                                      arguments_exception)