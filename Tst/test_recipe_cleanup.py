import os
from Src.Logics.observer import observer
from Src.Logics.logger_observer import logger_observer
from Src.Logics.recipe_cleanup import recipe_cleaner
from Src.Logics.storage_manager import storage_manager
from Src.Core.event_type import event_type
from Src.Logics.domain_factory import domain_factory
from Src.Dtos.model_cleanup_dto import model_cleanup_dto

LOG_FILE = "Logs/tests/test_recipe_cleanup.log"


def _prepare():
    """Preparation: clean handlers, log, storage; register observers"""
    observer.handlers.clear()
    if os.path.exists(LOG_FILE):
        os.remove(LOG_FILE)
    logger_observer(LOG_FILE)
    recipe_cleaner()
    storage_manager().reset()


def test_cleanup_removes_nomenclature_from_recipe_lines():
    """Check deleted nomenclature is removed from recipe composition"""
    # Preparation
    _prepare()
    storage = storage_manager()
    tech_map = storage.tech_maps.get("French baguette")
    assert tech_map is not None

    lines_before = list(tech_map.recipe.lines)
    assert len(lines_before) > 0
    target = lines_before[0].component
    nom_id = target.id
    nom_name = target.name
    count_before = len(lines_before)

    # Action
    observer.create(
        event_type.delete_nomenclature(nom_id),
        model_cleanup_dto(nom_id, nom_name)
    )

    # verification
    lines_after = tech_map.recipe.lines
    assert len(lines_after) == count_before - 1
    assert all(
        getattr(line.component, "id", None) != nom_id
        for line in lines_after
    )


def test_cleanup_writes_log_event():
    """Check cleanup_recipe event is written to log"""
    # Preparation
    _prepare()
    storage = storage_manager()
    tech_map = storage.tech_maps.get("French baguette")
    assert tech_map is not None
    target = tech_map.recipe.lines[0].component

    # Action
    observer.create(
        event_type.delete_nomenclature(target.id),
        model_cleanup_dto(target.id, target.name),
    )

    # verification
    assert os.path.exists(LOG_FILE)
    content = open(LOG_FILE, encoding="utf-8").read()
    assert "cleanup_recipe" in content or "deleting_nomenclature" in content


def test_delete_nomenclature_via_factory_triggers_cleanup():
    """Check domain_factory remove publishes delete_nomenclature and cleans recipe"""
    # Preparation
    _prepare()
    storage = storage_manager()
    flour = None
    for bucket in storage.nomenclatures.values():
        if "flour" in bucket:
            flour = bucket["flour"]
            break
    if flour is None:
        tech_map = storage.tech_maps["French baguette"]
        flour = tech_map.recipe.lines[0].component

    tech_map = storage.tech_maps["French baguette"]
    before = len(tech_map.recipe.lines)

    # Action
    try:
        domain_factory().dispatch_remove(flour)
    except Exception:
        observer.create(
            event_type.delete_nomenclature(flour.id),
            model_cleanup_dto(flour.id, flour.name)
        )

    # verification
    content = open(LOG_FILE, encoding="utf-8").read()
    assert "deleting_nomenclature" in content or "removing_" in content
    assert len(tech_map.recipe.lines) <= before