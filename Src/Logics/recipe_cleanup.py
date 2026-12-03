from Src.Core.abstract_observation import abstract_observation
from Src.Logics.observer import observer
from Src.Logics.storage_manager import storage_manager
from Src.Core.event_type import event_type
from Src.Dtos.recipe_cleanup_dto import recipe_cleanup_dto

"""
Class observer subscriber for tracking technical maps and nomenclatures
"""
class recipe_cleaner(abstract_observation):
    def __init__(self):
        observer.add(self)

    def handler(self, event_types: str, params: object):
        if not event_types.startswith("deleting_nomenclature_"):
            return
        if params is None:
            return

        if isinstance(params, dict):
            nom_id = params.get("id")
            nom_name = params.get("name")
        else:
            nom_id = getattr(params, "id", None)
            nom_name = getattr(params, "name", None)


        if not nom_id and not nom_name:
            return

        storage = storage_manager()
        for tech_map in storage.tech_maps.values():
            recipe = getattr(tech_map, "recipe", None)
            if recipe is None or not recipe.lines:
                continue

            before = len(recipe.lines)
            recipe.lines = [
                line for line in recipe.lines
                if not self.__is_same_nomenclature(line.component, nom_id, nom_name)
            ]
            removed = before - len(recipe.lines)
            if removed > 0:
                observer.create(
                    event_type.cleanup_recipe(tech_map.name),
                    recipe_cleanup_dto(tech_map.name,
                                       nom_id,
                                       nom_name,
                                       removed)
                )

    @staticmethod
    def __is_same_nomenclature(component, nom_id, nom_name) -> bool:
        """Method for comparisons component and deleted nomenclature"""
        if component is None:
            return False
        if nom_id and getattr(component, "id", None) == nom_id:
            return True
        if nom_name and getattr(component, "name", None) == nom_name:
            return True
        return False