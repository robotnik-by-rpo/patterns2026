from Src.Models.technical_map_model import technical_map_model
from Src.Core.validate import validate
from Src.Core.exception import arguments_exception

"""
DTO class for store information about deleted tech map
"""
class recipe_cleanup_dto:
    __tech_map_name: str = ""
    __removed_nomenclature_id: str = ""
    __removed_nomenclature_name: str = ""
    __removed_lines: int = 0

    def __init__(self, 
                 tech_map_name: technical_map_model, 
                 removed_nomenclature_id: str, 
                 removed_nomenclature_name: str, 
                 removed_lines: int): 

        self.tech_map_name = tech_map_name
        self.removed_nomenclature_id = removed_nomenclature_id
        self.removed_nomenclature_name = removed_nomenclature_name
        self.removed_lines = removed_lines


    @property
    def tech_map_name(self) -> str:
        """Getter for tech map name"""
        return self.__tech_map_name
    
    @tech_map_name.setter
    def tech_map_name(self, new_tech_map_name: str) -> None:
        """Setter for tech map name"""
        self.__tech_map_name = validate.validated_null_empty_obj(new_tech_map_name,
                                "new tech map name",
                                "new tech_map_name must be not None value or empty object",
                                arguments_exception)

    @property
    def removed_nomenclature_id(self) -> str:
        """Getter fot removed nomenclature id"""
        return self.__removed_nomenclature_id
    
    @removed_nomenclature_id.setter
    def removed_nomenclature_id(self, new_id: str):
        """Setter for removed nomenclature id"""
        self.__removed_nomenclature_id = validate.validated_null_empty_obj(new_id,
                                        "new id",
                                        "new id must be not None value or empty object",
                                        arguments_exception)
        
    @property
    def removed_nomenclature_name(self) -> str:
        """Getter for removed nomenclature name"""
        return self.__removed_nomenclature_name
    
    @removed_nomenclature_name.setter
    def removed_nomenclature_name(self, new_name: str) -> None:
        """Setter for removed nomenclature name"""
        self.__removed_nomenclature_name = validate.validated_null_empty_obj(new_name,
                                            "new name",
                                            "new name must be not None value or empty object",
                                            arguments_exception)

    @property
    def removed_lines(self) -> int:
        """Getter for removed lines"""
        return self.__removed_lines

    @removed_lines.setter
    def removed_lines(self, new_lines: int) -> None:
        """Setter for removed lines"""
        self.__removed_lines = validate.validated_null_and_zero_value(new_lines,
                                "new lines",
                                "new lines must be not None value or less than zero",
                                arguments_exception)
                