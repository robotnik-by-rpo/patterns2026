# Отчёт очистки муки

- **Дата:** 2026-12-03T22:47:57+08:00
- **Base URL:** `http://localhost:8080`
- **Nomenclature ID:** `flour`

---

## 1) storage manager before cleaning

```json
{
  "__class__": "storage_manager",
  "groups_nomenclature": {
    "order": {
      "__class__": "group_nomenclature_model",
      "id": "b95ae1fdeea8458c8ef8c46ace18ac39",
      "name": "order"
    },
    "ingredients": {
      "__class__": "group_nomenclature_model",
      "id": "c563a3d40fc74899a214fb1f91f54d99",
      "name": "ingredients"
    },
    "blanks": {
      "__class__": "group_nomenclature_model",
      "id": "5487642ec8804367bc5285fcdf64243a",
      "name": "blanks"
    },
    "prepack": {
      "__class__": "group_nomenclature_model",
      "id": "046d5fdf95dd47138e0cab827ba696f8",
      "name": "prepack"
    },
    "finished products": {
      "__class__": "group_nomenclature_model",
      "id": "dbde202484d646d5864aa4bde5a25b7d",
      "name": "finished products"
    },
    "consumables": {
      "__class__": "group_nomenclature_model",
      "id": "7f92d222a99447c7911f8b8e7dc07f2e",
      "name": "consumables"
    }
  },
  "nomenclatures": {
    "ingredients": {
      "salt": {
        "__class__": "nomenclature_model",
        "full_name": "salt Tchaikovsky",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "19f65b097864408cb4e92df07a158b66",
        "type_of_pos": "crude",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "c563a3d40fc74899a214fb1f91f54d99",
          "name": "ingredients"
        },
        "name": "salt"
      },
      "yeast": {
        "__class__": "nomenclature_model",
        "full_name": "water Baical",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "a6be672712b74cf187658cd123de4e39",
        "type_of_pos": "crude",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "c563a3d40fc74899a214fb1f91f54d99",
          "name": "ingredients"
        },
        "name": "yeast"
      },
      "water": {
        "__class__": "nomenclature_model",
        "full_name": "yeast Saf-Levure",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "ee73ed2ce3a149199356858c8d0b40a2",
        "type_of_pos": "crude",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "c563a3d40fc74899a214fb1f91f54d99",
          "name": "ingredients"
        },
        "name": "water"
      }
    },
    "blanks": {
      "potato cubes": {
        "__class__": "nomenclature_model",
        "full_name": "potato Gala",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "3c8724893f7944fab16b774e1e9fbefc",
        "type_of_pos": "crude",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "5487642ec8804367bc5285fcdf64243a",
          "name": "blanks"
        },
        "name": "potato cubes"
      },
      "potato slices": {
        "__class__": "nomenclature_model",
        "full_name": "potato Red Scarlet",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "a0d7ea0403ce4948b122cda86caa6099",
        "type_of_pos": "crude",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "5487642ec8804367bc5285fcdf64243a",
          "name": "blanks"
        },
        "name": "potato slices"
      }
    },
    "prepack": {
      "dumpligs": {
        "__class__": "nomenclature_model",
        "full_name": "dumpligs We sculpt and cook",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "98e4333461e642de9473878df25a36cb",
        "type_of_pos": "prepack",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "046d5fdf95dd47138e0cab827ba696f8",
          "name": "prepack"
        },
        "name": "dumpligs"
      },
      "nuggets": {
        "__class__": "nomenclature_model",
        "full_name": "nuggets The Golden Cockerel",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "4eb7dc39987e4df9a4f004c4ce8aa509",
        "type_of_pos": "prepack",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "046d5fdf95dd47138e0cab827ba696f8",
          "name": "prepack"
        },
        "name": "nuggets"
      }
    },
    "order": {},
    "finished products": {
      "baguette": {
        "__class__": "nomenclature_model",
        "full_name": "baguette in French",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "91047f2908854631907329880e399b0b",
        "type_of_pos": "dish",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "dbde202484d646d5864aa4bde5a25b7d",
          "name": "finished products"
        },
        "name": "baguette"
      },
      "homemade bun": {
        "__class__": "nomenclature_model",
        "full_name": "homemade bun in Russian",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "1e5c2c86ce5e4d7b9340269c796a635c",
        "type_of_pos": "dish",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "dbde202484d646d5864aa4bde5a25b7d",
          "name": "finished products"
        },
        "name": "homemade bun"
      }
    },
    "consumables": {
      "package": {
        "__class__": "nomenclature_model",
        "full_name": "package Europlast",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "8b683bc203384bd2824143ece8635264",
        "type_of_pos": "dish",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "7f92d222a99447c7911f8b8e7dc07f2e",
          "name": "consumables"
        },
        "name": "package"
      },
      "box": {
        "__class__": "nomenclature_model",
        "full_name": "box L-PAK",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "c3651209ea5146c6915ae07c4566307c",
        "type_of_pos": "dish",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "7f92d222a99447c7911f8b8e7dc07f2e",
          "name": "consumables"
        },
        "name": "box"
      }
    }
  },
  "units_of_measurement": {
    "weight": {
      "gram": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1,
        "id": "769f790e8ce4410b99159c45dea74dff",
        "base": null,
        "coef": 1,
        "name": "gram"
      },
      "kilogram": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1000,
        "id": "2df7b09fb3884ad6bd28cdd77276c488",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1,
          "id": "769f790e8ce4410b99159c45dea74dff",
          "base": null,
          "coef": 1,
          "name": "gram"
        },
        "coef": 1000,
        "name": "kilogram"
      },
      "ton": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1000000,
        "id": "1745ca94c6264b3b9494cca36e0c093f",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "coef": 1000,
        "name": "ton"
      }
    },
    "volume": {
      "milliliter": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1,
        "id": "ec49cdc5e80548a3b3df7de3b7748c50",
        "base": null,
        "coef": 1,
        "name": "milliliter"
      },
      "liter": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1000,
        "id": "0cb905e8599f419d983a95ddea66749f",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1,
          "id": "ec49cdc5e80548a3b3df7de3b7748c50",
          "base": null,
          "coef": 1,
          "name": "milliliter"
        },
        "coef": 1000,
        "name": "liter"
      },
      "cubic meter": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1000000,
        "id": "7437d027779b40ea930a95657f421d87",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "0cb905e8599f419d983a95ddea66749f",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "ec49cdc5e80548a3b3df7de3b7748c50",
            "base": null,
            "coef": 1,
            "name": "milliliter"
          },
          "coef": 1000,
          "name": "liter"
        },
        "coef": 1000,
        "name": "cubic meter"
      }
    },
    "square": {
      "square millimeter": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1,
        "id": "bd3f67ac65a64221b77f4593b3754ebb",
        "base": null,
        "coef": 1,
        "name": "square millimeter"
      },
      "square centimeter": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 100,
        "id": "80e802a699384622a2e7379115f9924d",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1,
          "id": "bd3f67ac65a64221b77f4593b3754ebb",
          "base": null,
          "coef": 1,
          "name": "square millimeter"
        },
        "coef": 100,
        "name": "square centimeter"
      },
      "square meter": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1000000,
        "id": "fd0dff5ee8254d92a14d92aed0b84386",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 100,
          "id": "80e802a699384622a2e7379115f9924d",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "bd3f67ac65a64221b77f4593b3754ebb",
            "base": null,
            "coef": 1,
            "name": "square millimeter"
          },
          "coef": 100,
          "name": "square centimeter"
        },
        "coef": 10000,
        "name": "square meter"
      }
    }
  },
  "is_first": false,
  "tech_maps": {
    "French baguette": {
      "__class__": "technical_map_model",
      "package": {
        "__class__": "package_model",
        "unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2c0c75c2b0b542739157ec295f47141a",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "027913a3f5b04bb8be28be1427c7f461",
            "base": null,
            "coef": 1,
            "name": "milliliter"
          },
          "coef": 1000,
          "name": "liter"
        },
        "netto": 3.5,
        "id": "a6cfa7c40be94d97b7fefa7dd90b59c0",
        "waste": 0.0,
        "measure": 3.5,
        "brand": "package",
        "brutto": 3.5,
        "name": "paper"
      },
      "source": "M. P. Mogilny 2nd edition DeLi plus, 2016, - 888 p.",
      "unit": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1,
        "id": "1b8519aceaae406a9407776f5f8323bf",
        "base": null,
        "coef": 1,
        "name": "gram"
      },
      "netto": 160.0,
      "id": "7ca638ff3e1249f49e4204949555464a",
      "general_manager": "Lavrenov O.S.",
      "date_of_approval": {
        "datetime": "2025-09-08T00:00:00",
        "day": 8,
        "month": 9,
        "year": 2025,
        "hour": 0,
        "minute": 0,
        "second": 0,
        "microsecond": 0
      },
      "company": {
        "__class__": "organization_model",
        "inn": "1350791749",
        "id": "27d651fcfb8944b6a10d2e22c60674ca",
        "form_of_ownership": "ООО",
        "bic": "782189947",
        "current_account": "78328490185897461647",
        "name": "Ромашка"
      },
      "waste": 0.0,
      "recipe": {
        "__class__": "recipe_model",
        "netto": 160.0,
        "instruction": [
          "Отмеряем 300 мл воды и слегка подогреваем ее в микроволновке (прям чуть теплая должна быть, не выше 40С). Высыпаем пакетик сухих дрожжей (в США расфасовка в 7 гр., поэтому округлил для удобства. В оригинале 6 гр. сухих дрожжей или 12 гр. свежих). Хорошо размешиваем дрожжи в воде и оставляем на 5 минут.",
          "В эту же миску насыпаем 375 гр. муки и 7 гр. соли. Все это очень удобно делать с кухонными весами. Надеюсь, вы ими уже давно обзавелись.",
          "Осторожно вымешиваем тесто лопаточкой от краев к центру минут пять, больше не надо. Тесто получается очень липкое.",
          "Закрываем миску с тестом пищевой пленкой, делаем несколько наколов в пленке для циркуляции воздуха и ставим в теплое место на 1,5/2 часа. Тесто сильно увеличится в объеме.\nМожно дольше. Можно тесто подержать в тепле это время, затем убрать в холодильник на ночь, например, чтобы испечь багет с утра к завтраку.",
          "Включаем духовку на 240°С (465°F). На разделочный стол, припудренный мукой, вываливаем наше тесто. Аккуратно, не обминая, чтобы сохранить объем.\nНебольшое хауту: чтобы не пачкать мебель мукой и жиром, я всегда использую вощеную бумагу для работы с тестом. Просто отрываю пару полосок, провожу мокрой губкой по поверхности стола и кладу сверху вощеную бумагу. Бумага тогда не двигается и очень удобно раскатывать и вымешивать любое тесто. Потом эта бумага просто выкидывается и уборки на кухне на порядок меньше!",
          "Делим тесто пополам, стараясь не мять его. Аккуратно выкладываем в форму для багетов и распределяем вдоль ложбинок. Накрываем чистым полотенцем и оставляем до момента полного разогрева духовки (минут двадцать) - тесто за это время еще поднимется.",
          "Как только духовка разогрелась, ставим в самый ее низ поддон с ГОРЯЧЕЙ водой (ЭТО НЕОБХОДИМО!). Закрываем духовку на минут пять, чтобы она наполнилась паром. В это время обычными ножницами, бритвенным лезвием или острым ножом делаем косые надрезы на наших батончиках.\nСтавим форму с багетами в духовку на 25-35 минут, в зависимости от желаемой степени поджаристости корочки.",
          "Достаем форму из печи, перекладываем батоны на решетку для остывания. Оставляем их ничем не прикрывая минимум на 20 минут - багет должен дозреть."
        ],
        "id": "c0aedfad6a9448b2b2fcb74c65c078c9",
        "lines": [
          {
            "__class__": "recipe_line_model",
            "netto": 150.0,
            "quantity": 150.0,
            "share": 1.0,
            "id": "9a3af28898cf459a8c532ba0b20f0435",
            "component": {
              "__class__": "ingredient_model",
              "unit": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd698172e0564a9dad33a1fd8ab9ba95",
                "base": null,
                "coef": 1,
                "name": "milliliter"
              },
              "netto": 150.0,
              "id": "44e2b0f3813c420ba0da68e493b7ee95",
              "waste": 0,
              "brand": "Baical",
              "brutto": 150,
              "name": "water"
            },
            "brutto": 150.0,
            "name": ""
          },
          {
            "__class__": "recipe_line_model",
            "netto": 3.0,
            "quantity": 3.0,
            "share": 1.0,
            "id": "010da26e420a4f8080a1d502fcf8a418",
            "component": {
              "__class__": "ingredient_model",
              "unit": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "3564f01eb34e44358d06a47997196eb1",
                "base": null,
                "coef": 1,
                "name": "gram"
              },
              "netto": 3.0,
              "id": "5ab64b1c273b413484e108e2b6ec3537",
              "waste": 0,
              "brand": "Saf-Levure",
              "brutto": 3,
              "name": "yeast"
            },
            "brutto": 3.0,
            "name": ""
          },
          {
            "__class__": "recipe_line_model",
            "netto": 3.5,
            "quantity": 3.5,
            "share": 1.0,
            "id": "710efa7d9f744d869e3f12b59dd74893",
            "component": {
              "__class__": "ingredient_model",
              "unit": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "3564f01eb34e44358d06a47997196eb1",
                "base": null,
                "coef": 1,
                "name": "gram"
              },
              "netto": 3.5,
              "id": "b5b8849546e3449aa4f2f4b16f53dcce",
              "waste": 0,
              "brand": "Tchaikovsky",
              "brutto": 3.5,
              "name": "salt"
            },
            "brutto": 3.5,
            "name": ""
          },
          {
            "__class__": "recipe_line_model",
            "netto": 3.5,
            "quantity": 1.0,
            "share": 1.0,
            "id": "27d07a34992842ccb9f67403e681cc81",
            "component": {
              "__class__": "package_model",
              "unit": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1000,
                "id": "2b0895c0833b4ddfbdd8027028d3ba85",
                "base": {
                  "__class__": "unit_of_measurement_model",
                  "common_coef": 1,
                  "id": "08b9f2a4f45c4fda83eb1a472feb7731",
                  "base": null,
                  "coef": 1,
                  "name": "milliliter"
                },
                "coef": 1000,
                "name": "liter"
              },
              "netto": 3.5,
              "id": "877e1c7cd3794c39baf1b7b11ba58375",
              "waste": 0.0,
              "measure": 3.5,
              "brand": "package",
              "brutto": 3.5,
              "name": "paper"
            },
            "brutto": 3.5,
            "name": ""
          }
        ],
        "brutto": 160.0,
        "name": "French baguette"
      },
      "brand": "tech_map",
      "brutto": 160.0,
      "name": "French baguette"
    }
  },
  "data": {},
  "is_loaded": false,
  "company": {
    "__class__": "organization_model",
    "inn": "1350791749",
    "id": "4ddf13da709c4789a9c4eac446c6357d",
    "form_of_ownership": "ООО",
    "bic": "782189947",
    "current_account": "78328490185897461647",
    "name": "Ромашка"
  },
  "transactions": {
    "e24ed8287e5f491f8f41160fa4fd5c72": {
      "__class__": "transaction_model",
      "unit": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1000,
        "id": "2df7b09fb3884ad6bd28cdd77276c488",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1,
          "id": "769f790e8ce4410b99159c45dea74dff",
          "base": null,
          "coef": 1,
          "name": "gram"
        },
        "coef": 1000,
        "name": "kilogram"
      },
      "id": "e24ed8287e5f491f8f41160fa4fd5c72",
      "nomenclature": {
        "__class__": "nomenclature_model",
        "full_name": "flour MAKFA",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "4d03bdf9bfbd455b83dbdf27fde248a0",
        "type_of_pos": "crude",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "c563a3d40fc74899a214fb1f91f54d99",
          "name": "ingredients"
        },
        "name": "flour"
      },
      "period": {
        "datetime": "2025-01-01T00:00:00",
        "day": 1,
        "month": 1,
        "year": 2025,
        "hour": 0,
        "minute": 0,
        "second": 0,
        "microsecond": 0
      },
      "value": 100.0,
      "name": "Приход муки"
    },
    "7d0d3d661ae0406d89855a8ec2eb0ce7": {
      "__class__": "transaction_model",
      "unit": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1000,
        "id": "2df7b09fb3884ad6bd28cdd77276c488",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1,
          "id": "769f790e8ce4410b99159c45dea74dff",
          "base": null,
          "coef": 1,
          "name": "gram"
        },
        "coef": 1000,
        "name": "kilogram"
      },
      "id": "7d0d3d661ae0406d89855a8ec2eb0ce7",
      "nomenclature": {
        "__class__": "nomenclature_model",
        "full_name": "flour MAKFA",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "4d03bdf9bfbd455b83dbdf27fde248a0",
        "type_of_pos": "crude",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "c563a3d40fc74899a214fb1f91f54d99",
          "name": "ingredients"
        },
        "name": "flour"
      },
      "period": {
        "datetime": "2025-02-01T00:00:00",
        "day": 1,
        "month": 2,
        "year": 2025,
        "hour": 0,
        "minute": 0,
        "second": 0,
        "microsecond": 0
      },
      "value": 50.0,
      "name": "Приход муки"
    },
    "58b628b124dc43faab201e3152a0b556": {
      "__class__": "transaction_model",
      "unit": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1000,
        "id": "2df7b09fb3884ad6bd28cdd77276c488",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1,
          "id": "769f790e8ce4410b99159c45dea74dff",
          "base": null,
          "coef": 1,
          "name": "gram"
        },
        "coef": 1000,
        "name": "kilogram"
      },
      "id": "58b628b124dc43faab201e3152a0b556",
      "nomenclature": {
        "__class__": "nomenclature_model",
        "full_name": "flour MAKFA",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "4d03bdf9bfbd455b83dbdf27fde248a0",
        "type_of_pos": "crude",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "c563a3d40fc74899a214fb1f91f54d99",
          "name": "ingredients"
        },
        "name": "flour"
      },
      "period": {
        "datetime": "2025-03-01T00:00:00",
        "day": 1,
        "month": 3,
        "year": 2025,
        "hour": 0,
        "minute": 0,
        "second": 0,
        "microsecond": 0
      },
      "value": -30.0,
      "name": "Расход муки"
    },
    "1d0c086d569646308734ad5c14a417bf": {
      "__class__": "transaction_model",
      "unit": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1000,
        "id": "2df7b09fb3884ad6bd28cdd77276c488",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1,
          "id": "769f790e8ce4410b99159c45dea74dff",
          "base": null,
          "coef": 1,
          "name": "gram"
        },
        "coef": 1000,
        "name": "kilogram"
      },
      "id": "1d0c086d569646308734ad5c14a417bf",
      "nomenclature": {
        "__class__": "nomenclature_model",
        "full_name": "salt Tchaikovsky",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "19f65b097864408cb4e92df07a158b66",
        "type_of_pos": "crude",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "c563a3d40fc74899a214fb1f91f54d99",
          "name": "ingredients"
        },
        "name": "salt"
      },
      "period": {
        "datetime": "2025-01-01T00:00:00",
        "day": 1,
        "month": 1,
        "year": 2025,
        "hour": 0,
        "minute": 0,
        "second": 0,
        "microsecond": 0
      },
      "value": 10.0,
      "name": "Приход соли"
    },
    "09cd66a838514073bb58ec5c2f4628dd": {
      "__class__": "transaction_model",
      "unit": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1000,
        "id": "2df7b09fb3884ad6bd28cdd77276c488",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1,
          "id": "769f790e8ce4410b99159c45dea74dff",
          "base": null,
          "coef": 1,
          "name": "gram"
        },
        "coef": 1000,
        "name": "kilogram"
      },
      "id": "09cd66a838514073bb58ec5c2f4628dd",
      "nomenclature": {
        "__class__": "nomenclature_model",
        "full_name": "salt Tchaikovsky",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "19f65b097864408cb4e92df07a158b66",
        "type_of_pos": "crude",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "c563a3d40fc74899a214fb1f91f54d99",
          "name": "ingredients"
        },
        "name": "salt"
      },
      "period": {
        "datetime": "2025-02-01T00:00:00",
        "day": 1,
        "month": 2,
        "year": 2025,
        "hour": 0,
        "minute": 0,
        "second": 0,
        "microsecond": 0
      },
      "value": -5.0,
      "name": "Расход соли"
    }
  },
  "warehouses": {
    "A": [
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "9f2f50773bd841639c766492610f7863",
          "address": "Moscow, Pushkina St. 35",
          "square": 183.0,
          "name": "warehouse"
        },
        "id": "6423a8f0e7c44f55bdd3fbb08f9afd14",
        "name": "A01"
      },
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "a066b014a31042faa6c4fcbf303ef175",
          "address": "Saint Petersburg, Repina St. 75",
          "square": 1891.0,
          "name": "warehouse"
        },
        "id": "73d411bfbce5442fa1ae9035ed0515be",
        "name": "A02"
      }
    ],
    "A+": [
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "6b6d693ee4c3458da85f55a6ca22c4e9",
          "address": "Saint Petersburg, Sofia St. 92",
          "square": 889.0,
          "name": "warehouse"
        },
        "id": "0d0e958a4697417d973e85f7d8f33bf2",
        "name": "A+03"
      },
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "2d67d2f3911748f3b02dc014bbb02415",
          "address": "Moscow, Volkhonka St. 24",
          "square": 712.0,
          "name": "warehouse"
        },
        "id": "860ac19ac96e4e89a59a4a84a424d22c",
        "name": "A+07"
      },
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "c9117c4e006646ba816b830395f80759",
          "address": "Voronezh, 25th October St. 45",
          "square": 142.0,
          "name": "warehouse"
        },
        "id": "9f57ad5759484cb4a9300d77f690d21a",
        "name": "A+10"
      }
    ],
    "B": [
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "cf9a9c56b55c40c8b2e35c7d5fc10db9",
          "address": "Saint Petersburg, Sofia St. 12",
          "square": 81289.0,
          "name": "warehouse"
        },
        "id": "67ab7841913e46ed96c6679b76f0bdb3",
        "name": "B03"
      },
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "4a4dfcbc27fc4e0ab5df24936ca93fdd",
          "address": "Moscow, Volkhonka St. 10",
          "square": 71241.0,
          "name": "warehouse"
        },
        "id": "d5d2cf69948440b6966ae3f0afb9908d",
        "name": "B09"
      },
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "f2a3a1de27cc4574a4f9e1f4af70c5b1",
          "address": "Voronezh, 25th October St. 15",
          "square": 14224.0,
          "name": "warehouse"
        },
        "id": "b5cff3df0f494b5bbe84ee1329d3bcdd",
        "name": "B11"
      }
    ],
    "B+": [
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "196079fb808a42c088023ec9aa5ca2b1",
          "address": "Saint Petersburg, Sofia St. 12",
          "square": 889.0,
          "name": "warehouse"
        },
        "id": "6095489eda6b4fdea4b41f675566ddd2",
        "name": "B+01"
      },
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "922124465bdb41e0b7348b507f7d396d",
          "address": "Moscow, Volkhonka St. 24A",
          "square": 712.0,
          "name": "warehouse"
        },
        "id": "961c482ca0794ae78f666bee063b97e7",
        "name": "B+02"
      },
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "b80ed7868412464c8448d7cba4219445",
          "address": "Voronezh, 25th October St. 5",
          "square": 142.0,
          "name": "warehouse"
        },
        "id": "ad81f734177840c98ca424de48b8b94d",
        "name": "B+11"
      }
    ],
    "C": [
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "29a305e9c284474a9c96131fde31e4b3",
          "address": "Saint Petersburg, Sofia St. 92",
          "square": 889.0,
          "name": "warehouse"
        },
        "id": "e732a9bc1423495d95d20060f3921b65",
        "name": "C01"
      },
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "65c292bb8638430b96da6234c9a8ff67",
          "address": "Moscow, Volkhonka St. 24",
          "square": 712.0,
          "name": "warehouse"
        },
        "id": "83b934baafaa411fab085af0ad8690ee",
        "name": "C02"
      }
    ],
    "D": [
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "41d1ede6196440eebd44ae9b5459e3ec",
          "address": "Saint Petersburg, Sofia St. 192",
          "square": 81.0,
          "name": "warehouse"
        },
        "id": "f6aba13202684c6f9faecaf1e9a1a042",
        "name": "D03"
      },
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "32fd8ddd83c94e8ca93d6d85d67bad60",
          "address": "Moscow, Volkhonka St. 14",
          "square": 712.0,
          "name": "warehouse"
        },
        "id": "a4e4b5b61e774d1ebf8f023bedf4dd60",
        "name": "D07"
      },
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "288352655493429c93696726f1b96e42",
          "address": "Voronezh, 25th October St. 25",
          "square": 119.0,
          "name": "warehouse"
        },
        "id": "fac61bc3d71e4d4aa88c3e49f0fd573a",
        "name": "D10"
      }
    ]
  }
}
```

## 2) cleaning flour

```json
{"detail":"Error: It doesn't exist domain\nnot found: flour\n"}
404
```

## 3) storage manager after cleaning

```json
{
  "__class__": "storage_manager",
  "groups_nomenclature": {
    "order": {
      "__class__": "group_nomenclature_model",
      "id": "b95ae1fdeea8458c8ef8c46ace18ac39",
      "name": "order"
    },
    "ingredients": {
      "__class__": "group_nomenclature_model",
      "id": "c563a3d40fc74899a214fb1f91f54d99",
      "name": "ingredients"
    },
    "blanks": {
      "__class__": "group_nomenclature_model",
      "id": "5487642ec8804367bc5285fcdf64243a",
      "name": "blanks"
    },
    "prepack": {
      "__class__": "group_nomenclature_model",
      "id": "046d5fdf95dd47138e0cab827ba696f8",
      "name": "prepack"
    },
    "finished products": {
      "__class__": "group_nomenclature_model",
      "id": "dbde202484d646d5864aa4bde5a25b7d",
      "name": "finished products"
    },
    "consumables": {
      "__class__": "group_nomenclature_model",
      "id": "7f92d222a99447c7911f8b8e7dc07f2e",
      "name": "consumables"
    }
  },
  "nomenclatures": {
    "ingredients": {
      "salt": {
        "__class__": "nomenclature_model",
        "full_name": "salt Tchaikovsky",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "19f65b097864408cb4e92df07a158b66",
        "type_of_pos": "crude",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "c563a3d40fc74899a214fb1f91f54d99",
          "name": "ingredients"
        },
        "name": "salt"
      },
      "yeast": {
        "__class__": "nomenclature_model",
        "full_name": "water Baical",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "a6be672712b74cf187658cd123de4e39",
        "type_of_pos": "crude",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "c563a3d40fc74899a214fb1f91f54d99",
          "name": "ingredients"
        },
        "name": "yeast"
      },
      "water": {
        "__class__": "nomenclature_model",
        "full_name": "yeast Saf-Levure",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "ee73ed2ce3a149199356858c8d0b40a2",
        "type_of_pos": "crude",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "c563a3d40fc74899a214fb1f91f54d99",
          "name": "ingredients"
        },
        "name": "water"
      }
    },
    "blanks": {
      "potato cubes": {
        "__class__": "nomenclature_model",
        "full_name": "potato Gala",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "3c8724893f7944fab16b774e1e9fbefc",
        "type_of_pos": "crude",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "5487642ec8804367bc5285fcdf64243a",
          "name": "blanks"
        },
        "name": "potato cubes"
      },
      "potato slices": {
        "__class__": "nomenclature_model",
        "full_name": "potato Red Scarlet",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "a0d7ea0403ce4948b122cda86caa6099",
        "type_of_pos": "crude",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "5487642ec8804367bc5285fcdf64243a",
          "name": "blanks"
        },
        "name": "potato slices"
      }
    },
    "prepack": {
      "dumpligs": {
        "__class__": "nomenclature_model",
        "full_name": "dumpligs We sculpt and cook",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "98e4333461e642de9473878df25a36cb",
        "type_of_pos": "prepack",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "046d5fdf95dd47138e0cab827ba696f8",
          "name": "prepack"
        },
        "name": "dumpligs"
      },
      "nuggets": {
        "__class__": "nomenclature_model",
        "full_name": "nuggets The Golden Cockerel",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "4eb7dc39987e4df9a4f004c4ce8aa509",
        "type_of_pos": "prepack",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "046d5fdf95dd47138e0cab827ba696f8",
          "name": "prepack"
        },
        "name": "nuggets"
      }
    },
    "order": {},
    "finished products": {
      "baguette": {
        "__class__": "nomenclature_model",
        "full_name": "baguette in French",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "91047f2908854631907329880e399b0b",
        "type_of_pos": "dish",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "dbde202484d646d5864aa4bde5a25b7d",
          "name": "finished products"
        },
        "name": "baguette"
      },
      "homemade bun": {
        "__class__": "nomenclature_model",
        "full_name": "homemade bun in Russian",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "1e5c2c86ce5e4d7b9340269c796a635c",
        "type_of_pos": "dish",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "dbde202484d646d5864aa4bde5a25b7d",
          "name": "finished products"
        },
        "name": "homemade bun"
      }
    },
    "consumables": {
      "package": {
        "__class__": "nomenclature_model",
        "full_name": "package Europlast",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "8b683bc203384bd2824143ece8635264",
        "type_of_pos": "dish",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "7f92d222a99447c7911f8b8e7dc07f2e",
          "name": "consumables"
        },
        "name": "package"
      },
      "box": {
        "__class__": "nomenclature_model",
        "full_name": "box L-PAK",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "c3651209ea5146c6915ae07c4566307c",
        "type_of_pos": "dish",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "7f92d222a99447c7911f8b8e7dc07f2e",
          "name": "consumables"
        },
        "name": "box"
      }
    }
  },
  "units_of_measurement": {
    "weight": {
      "gram": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1,
        "id": "769f790e8ce4410b99159c45dea74dff",
        "base": null,
        "coef": 1,
        "name": "gram"
      },
      "kilogram": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1000,
        "id": "2df7b09fb3884ad6bd28cdd77276c488",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1,
          "id": "769f790e8ce4410b99159c45dea74dff",
          "base": null,
          "coef": 1,
          "name": "gram"
        },
        "coef": 1000,
        "name": "kilogram"
      },
      "ton": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1000000,
        "id": "1745ca94c6264b3b9494cca36e0c093f",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "coef": 1000,
        "name": "ton"
      }
    },
    "volume": {
      "milliliter": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1,
        "id": "ec49cdc5e80548a3b3df7de3b7748c50",
        "base": null,
        "coef": 1,
        "name": "milliliter"
      },
      "liter": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1000,
        "id": "0cb905e8599f419d983a95ddea66749f",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1,
          "id": "ec49cdc5e80548a3b3df7de3b7748c50",
          "base": null,
          "coef": 1,
          "name": "milliliter"
        },
        "coef": 1000,
        "name": "liter"
      },
      "cubic meter": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1000000,
        "id": "7437d027779b40ea930a95657f421d87",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "0cb905e8599f419d983a95ddea66749f",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "ec49cdc5e80548a3b3df7de3b7748c50",
            "base": null,
            "coef": 1,
            "name": "milliliter"
          },
          "coef": 1000,
          "name": "liter"
        },
        "coef": 1000,
        "name": "cubic meter"
      }
    },
    "square": {
      "square millimeter": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1,
        "id": "bd3f67ac65a64221b77f4593b3754ebb",
        "base": null,
        "coef": 1,
        "name": "square millimeter"
      },
      "square centimeter": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 100,
        "id": "80e802a699384622a2e7379115f9924d",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1,
          "id": "bd3f67ac65a64221b77f4593b3754ebb",
          "base": null,
          "coef": 1,
          "name": "square millimeter"
        },
        "coef": 100,
        "name": "square centimeter"
      },
      "square meter": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1000000,
        "id": "fd0dff5ee8254d92a14d92aed0b84386",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 100,
          "id": "80e802a699384622a2e7379115f9924d",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "bd3f67ac65a64221b77f4593b3754ebb",
            "base": null,
            "coef": 1,
            "name": "square millimeter"
          },
          "coef": 100,
          "name": "square centimeter"
        },
        "coef": 10000,
        "name": "square meter"
      }
    }
  },
  "is_first": false,
  "tech_maps": {
    "French baguette": {
      "__class__": "technical_map_model",
      "package": {
        "__class__": "package_model",
        "unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2c0c75c2b0b542739157ec295f47141a",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "027913a3f5b04bb8be28be1427c7f461",
            "base": null,
            "coef": 1,
            "name": "milliliter"
          },
          "coef": 1000,
          "name": "liter"
        },
        "netto": 3.5,
        "id": "a6cfa7c40be94d97b7fefa7dd90b59c0",
        "waste": 0.0,
        "measure": 3.5,
        "brand": "package",
        "brutto": 3.5,
        "name": "paper"
      },
      "source": "M. P. Mogilny 2nd edition DeLi plus, 2016, - 888 p.",
      "unit": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1,
        "id": "1b8519aceaae406a9407776f5f8323bf",
        "base": null,
        "coef": 1,
        "name": "gram"
      },
      "netto": 160.0,
      "id": "7ca638ff3e1249f49e4204949555464a",
      "general_manager": "Lavrenov O.S.",
      "date_of_approval": {
        "datetime": "2025-09-08T00:00:00",
        "day": 8,
        "month": 9,
        "year": 2025,
        "hour": 0,
        "minute": 0,
        "second": 0,
        "microsecond": 0
      },
      "company": {
        "__class__": "organization_model",
        "inn": "1350791749",
        "id": "27d651fcfb8944b6a10d2e22c60674ca",
        "form_of_ownership": "ООО",
        "bic": "782189947",
        "current_account": "78328490185897461647",
        "name": "Ромашка"
      },
      "waste": 0.0,
      "recipe": {
        "__class__": "recipe_model",
        "netto": 160.0,
        "instruction": [
          "Отмеряем 300 мл воды и слегка подогреваем ее в микроволновке (прям чуть теплая должна быть, не выше 40С). Высыпаем пакетик сухих дрожжей (в США расфасовка в 7 гр., поэтому округлил для удобства. В оригинале 6 гр. сухих дрожжей или 12 гр. свежих). Хорошо размешиваем дрожжи в воде и оставляем на 5 минут.",
          "В эту же миску насыпаем 375 гр. муки и 7 гр. соли. Все это очень удобно делать с кухонными весами. Надеюсь, вы ими уже давно обзавелись.",
          "Осторожно вымешиваем тесто лопаточкой от краев к центру минут пять, больше не надо. Тесто получается очень липкое.",
          "Закрываем миску с тестом пищевой пленкой, делаем несколько наколов в пленке для циркуляции воздуха и ставим в теплое место на 1,5/2 часа. Тесто сильно увеличится в объеме.\nМожно дольше. Можно тесто подержать в тепле это время, затем убрать в холодильник на ночь, например, чтобы испечь багет с утра к завтраку.",
          "Включаем духовку на 240°С (465°F). На разделочный стол, припудренный мукой, вываливаем наше тесто. Аккуратно, не обминая, чтобы сохранить объем.\nНебольшое хауту: чтобы не пачкать мебель мукой и жиром, я всегда использую вощеную бумагу для работы с тестом. Просто отрываю пару полосок, провожу мокрой губкой по поверхности стола и кладу сверху вощеную бумагу. Бумага тогда не двигается и очень удобно раскатывать и вымешивать любое тесто. Потом эта бумага просто выкидывается и уборки на кухне на порядок меньше!",
          "Делим тесто пополам, стараясь не мять его. Аккуратно выкладываем в форму для багетов и распределяем вдоль ложбинок. Накрываем чистым полотенцем и оставляем до момента полного разогрева духовки (минут двадцать) - тесто за это время еще поднимется.",
          "Как только духовка разогрелась, ставим в самый ее низ поддон с ГОРЯЧЕЙ водой (ЭТО НЕОБХОДИМО!). Закрываем духовку на минут пять, чтобы она наполнилась паром. В это время обычными ножницами, бритвенным лезвием или острым ножом делаем косые надрезы на наших батончиках.\nСтавим форму с багетами в духовку на 25-35 минут, в зависимости от желаемой степени поджаристости корочки.",
          "Достаем форму из печи, перекладываем батоны на решетку для остывания. Оставляем их ничем не прикрывая минимум на 20 минут - багет должен дозреть."
        ],
        "id": "c0aedfad6a9448b2b2fcb74c65c078c9",
        "lines": [
          {
            "__class__": "recipe_line_model",
            "netto": 150.0,
            "quantity": 150.0,
            "share": 1.0,
            "id": "9a3af28898cf459a8c532ba0b20f0435",
            "component": {
              "__class__": "ingredient_model",
              "unit": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd698172e0564a9dad33a1fd8ab9ba95",
                "base": null,
                "coef": 1,
                "name": "milliliter"
              },
              "netto": 150.0,
              "id": "44e2b0f3813c420ba0da68e493b7ee95",
              "waste": 0,
              "brand": "Baical",
              "brutto": 150,
              "name": "water"
            },
            "brutto": 150.0,
            "name": ""
          },
          {
            "__class__": "recipe_line_model",
            "netto": 3.0,
            "quantity": 3.0,
            "share": 1.0,
            "id": "010da26e420a4f8080a1d502fcf8a418",
            "component": {
              "__class__": "ingredient_model",
              "unit": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "3564f01eb34e44358d06a47997196eb1",
                "base": null,
                "coef": 1,
                "name": "gram"
              },
              "netto": 3.0,
              "id": "5ab64b1c273b413484e108e2b6ec3537",
              "waste": 0,
              "brand": "Saf-Levure",
              "brutto": 3,
              "name": "yeast"
            },
            "brutto": 3.0,
            "name": ""
          },
          {
            "__class__": "recipe_line_model",
            "netto": 3.5,
            "quantity": 3.5,
            "share": 1.0,
            "id": "710efa7d9f744d869e3f12b59dd74893",
            "component": {
              "__class__": "ingredient_model",
              "unit": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "3564f01eb34e44358d06a47997196eb1",
                "base": null,
                "coef": 1,
                "name": "gram"
              },
              "netto": 3.5,
              "id": "b5b8849546e3449aa4f2f4b16f53dcce",
              "waste": 0,
              "brand": "Tchaikovsky",
              "brutto": 3.5,
              "name": "salt"
            },
            "brutto": 3.5,
            "name": ""
          },
          {
            "__class__": "recipe_line_model",
            "netto": 3.5,
            "quantity": 1.0,
            "share": 1.0,
            "id": "27d07a34992842ccb9f67403e681cc81",
            "component": {
              "__class__": "package_model",
              "unit": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1000,
                "id": "2b0895c0833b4ddfbdd8027028d3ba85",
                "base": {
                  "__class__": "unit_of_measurement_model",
                  "common_coef": 1,
                  "id": "08b9f2a4f45c4fda83eb1a472feb7731",
                  "base": null,
                  "coef": 1,
                  "name": "milliliter"
                },
                "coef": 1000,
                "name": "liter"
              },
              "netto": 3.5,
              "id": "877e1c7cd3794c39baf1b7b11ba58375",
              "waste": 0.0,
              "measure": 3.5,
              "brand": "package",
              "brutto": 3.5,
              "name": "paper"
            },
            "brutto": 3.5,
            "name": ""
          }
        ],
        "brutto": 160.0,
        "name": "French baguette"
      },
      "brand": "tech_map",
      "brutto": 160.0,
      "name": "French baguette"
    }
  },
  "data": {},
  "is_loaded": false,
  "company": {
    "__class__": "organization_model",
    "inn": "1350791749",
    "id": "4ddf13da709c4789a9c4eac446c6357d",
    "form_of_ownership": "ООО",
    "bic": "782189947",
    "current_account": "78328490185897461647",
    "name": "Ромашка"
  },
  "transactions": {
    "e24ed8287e5f491f8f41160fa4fd5c72": {
      "__class__": "transaction_model",
      "unit": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1000,
        "id": "2df7b09fb3884ad6bd28cdd77276c488",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1,
          "id": "769f790e8ce4410b99159c45dea74dff",
          "base": null,
          "coef": 1,
          "name": "gram"
        },
        "coef": 1000,
        "name": "kilogram"
      },
      "id": "e24ed8287e5f491f8f41160fa4fd5c72",
      "nomenclature": {
        "__class__": "nomenclature_model",
        "full_name": "flour MAKFA",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "4d03bdf9bfbd455b83dbdf27fde248a0",
        "type_of_pos": "crude",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "c563a3d40fc74899a214fb1f91f54d99",
          "name": "ingredients"
        },
        "name": "flour"
      },
      "period": {
        "datetime": "2025-01-01T00:00:00",
        "day": 1,
        "month": 1,
        "year": 2025,
        "hour": 0,
        "minute": 0,
        "second": 0,
        "microsecond": 0
      },
      "value": 100.0,
      "name": "Приход муки"
    },
    "7d0d3d661ae0406d89855a8ec2eb0ce7": {
      "__class__": "transaction_model",
      "unit": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1000,
        "id": "2df7b09fb3884ad6bd28cdd77276c488",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1,
          "id": "769f790e8ce4410b99159c45dea74dff",
          "base": null,
          "coef": 1,
          "name": "gram"
        },
        "coef": 1000,
        "name": "kilogram"
      },
      "id": "7d0d3d661ae0406d89855a8ec2eb0ce7",
      "nomenclature": {
        "__class__": "nomenclature_model",
        "full_name": "flour MAKFA",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "4d03bdf9bfbd455b83dbdf27fde248a0",
        "type_of_pos": "crude",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "c563a3d40fc74899a214fb1f91f54d99",
          "name": "ingredients"
        },
        "name": "flour"
      },
      "period": {
        "datetime": "2025-02-01T00:00:00",
        "day": 1,
        "month": 2,
        "year": 2025,
        "hour": 0,
        "minute": 0,
        "second": 0,
        "microsecond": 0
      },
      "value": 50.0,
      "name": "Приход муки"
    },
    "58b628b124dc43faab201e3152a0b556": {
      "__class__": "transaction_model",
      "unit": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1000,
        "id": "2df7b09fb3884ad6bd28cdd77276c488",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1,
          "id": "769f790e8ce4410b99159c45dea74dff",
          "base": null,
          "coef": 1,
          "name": "gram"
        },
        "coef": 1000,
        "name": "kilogram"
      },
      "id": "58b628b124dc43faab201e3152a0b556",
      "nomenclature": {
        "__class__": "nomenclature_model",
        "full_name": "flour MAKFA",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "4d03bdf9bfbd455b83dbdf27fde248a0",
        "type_of_pos": "crude",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "c563a3d40fc74899a214fb1f91f54d99",
          "name": "ingredients"
        },
        "name": "flour"
      },
      "period": {
        "datetime": "2025-03-01T00:00:00",
        "day": 1,
        "month": 3,
        "year": 2025,
        "hour": 0,
        "minute": 0,
        "second": 0,
        "microsecond": 0
      },
      "value": -30.0,
      "name": "Расход муки"
    },
    "1d0c086d569646308734ad5c14a417bf": {
      "__class__": "transaction_model",
      "unit": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1000,
        "id": "2df7b09fb3884ad6bd28cdd77276c488",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1,
          "id": "769f790e8ce4410b99159c45dea74dff",
          "base": null,
          "coef": 1,
          "name": "gram"
        },
        "coef": 1000,
        "name": "kilogram"
      },
      "id": "1d0c086d569646308734ad5c14a417bf",
      "nomenclature": {
        "__class__": "nomenclature_model",
        "full_name": "salt Tchaikovsky",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "19f65b097864408cb4e92df07a158b66",
        "type_of_pos": "crude",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "c563a3d40fc74899a214fb1f91f54d99",
          "name": "ingredients"
        },
        "name": "salt"
      },
      "period": {
        "datetime": "2025-01-01T00:00:00",
        "day": 1,
        "month": 1,
        "year": 2025,
        "hour": 0,
        "minute": 0,
        "second": 0,
        "microsecond": 0
      },
      "value": 10.0,
      "name": "Приход соли"
    },
    "09cd66a838514073bb58ec5c2f4628dd": {
      "__class__": "transaction_model",
      "unit": {
        "__class__": "unit_of_measurement_model",
        "common_coef": 1000,
        "id": "2df7b09fb3884ad6bd28cdd77276c488",
        "base": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1,
          "id": "769f790e8ce4410b99159c45dea74dff",
          "base": null,
          "coef": 1,
          "name": "gram"
        },
        "coef": 1000,
        "name": "kilogram"
      },
      "id": "09cd66a838514073bb58ec5c2f4628dd",
      "nomenclature": {
        "__class__": "nomenclature_model",
        "full_name": "salt Tchaikovsky",
        "base_unit": {
          "__class__": "unit_of_measurement_model",
          "common_coef": 1000,
          "id": "2df7b09fb3884ad6bd28cdd77276c488",
          "base": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1,
            "id": "769f790e8ce4410b99159c45dea74dff",
            "base": null,
            "coef": 1,
            "name": "gram"
          },
          "coef": 1000,
          "name": "kilogram"
        },
        "id": "19f65b097864408cb4e92df07a158b66",
        "type_of_pos": "crude",
        "group_of_nomenclature": {
          "__class__": "group_nomenclature_model",
          "id": "c563a3d40fc74899a214fb1f91f54d99",
          "name": "ingredients"
        },
        "name": "salt"
      },
      "period": {
        "datetime": "2025-02-01T00:00:00",
        "day": 1,
        "month": 2,
        "year": 2025,
        "hour": 0,
        "minute": 0,
        "second": 0,
        "microsecond": 0
      },
      "value": -5.0,
      "name": "Расход соли"
    }
  },
  "warehouses": {
    "A": [
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "9f2f50773bd841639c766492610f7863",
          "address": "Moscow, Pushkina St. 35",
          "square": 183.0,
          "name": "warehouse"
        },
        "id": "6423a8f0e7c44f55bdd3fbb08f9afd14",
        "name": "A01"
      },
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "a066b014a31042faa6c4fcbf303ef175",
          "address": "Saint Petersburg, Repina St. 75",
          "square": 1891.0,
          "name": "warehouse"
        },
        "id": "73d411bfbce5442fa1ae9035ed0515be",
        "name": "A02"
      }
    ],
    "A+": [
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "6b6d693ee4c3458da85f55a6ca22c4e9",
          "address": "Saint Petersburg, Sofia St. 92",
          "square": 889.0,
          "name": "warehouse"
        },
        "id": "0d0e958a4697417d973e85f7d8f33bf2",
        "name": "A+03"
      },
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "2d67d2f3911748f3b02dc014bbb02415",
          "address": "Moscow, Volkhonka St. 24",
          "square": 712.0,
          "name": "warehouse"
        },
        "id": "860ac19ac96e4e89a59a4a84a424d22c",
        "name": "A+07"
      },
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "c9117c4e006646ba816b830395f80759",
          "address": "Voronezh, 25th October St. 45",
          "square": 142.0,
          "name": "warehouse"
        },
        "id": "9f57ad5759484cb4a9300d77f690d21a",
        "name": "A+10"
      }
    ],
    "B": [
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "cf9a9c56b55c40c8b2e35c7d5fc10db9",
          "address": "Saint Petersburg, Sofia St. 12",
          "square": 81289.0,
          "name": "warehouse"
        },
        "id": "67ab7841913e46ed96c6679b76f0bdb3",
        "name": "B03"
      },
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "4a4dfcbc27fc4e0ab5df24936ca93fdd",
          "address": "Moscow, Volkhonka St. 10",
          "square": 71241.0,
          "name": "warehouse"
        },
        "id": "d5d2cf69948440b6966ae3f0afb9908d",
        "name": "B09"
      },
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "f2a3a1de27cc4574a4f9e1f4af70c5b1",
          "address": "Voronezh, 25th October St. 15",
          "square": 14224.0,
          "name": "warehouse"
        },
        "id": "b5cff3df0f494b5bbe84ee1329d3bcdd",
        "name": "B11"
      }
    ],
    "B+": [
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "196079fb808a42c088023ec9aa5ca2b1",
          "address": "Saint Petersburg, Sofia St. 12",
          "square": 889.0,
          "name": "warehouse"
        },
        "id": "6095489eda6b4fdea4b41f675566ddd2",
        "name": "B+01"
      },
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "922124465bdb41e0b7348b507f7d396d",
          "address": "Moscow, Volkhonka St. 24A",
          "square": 712.0,
          "name": "warehouse"
        },
        "id": "961c482ca0794ae78f666bee063b97e7",
        "name": "B+02"
      },
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "b80ed7868412464c8448d7cba4219445",
          "address": "Voronezh, 25th October St. 5",
          "square": 142.0,
          "name": "warehouse"
        },
        "id": "ad81f734177840c98ca424de48b8b94d",
        "name": "B+11"
      }
    ],
    "C": [
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "29a305e9c284474a9c96131fde31e4b3",
          "address": "Saint Petersburg, Sofia St. 92",
          "square": 889.0,
          "name": "warehouse"
        },
        "id": "e732a9bc1423495d95d20060f3921b65",
        "name": "C01"
      },
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "65c292bb8638430b96da6234c9a8ff67",
          "address": "Moscow, Volkhonka St. 24",
          "square": 712.0,
          "name": "warehouse"
        },
        "id": "83b934baafaa411fab085af0ad8690ee",
        "name": "C02"
      }
    ],
    "D": [
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "41d1ede6196440eebd44ae9b5459e3ec",
          "address": "Saint Petersburg, Sofia St. 192",
          "square": 81.0,
          "name": "warehouse"
        },
        "id": "f6aba13202684c6f9faecaf1e9a1a042",
        "name": "D03"
      },
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "32fd8ddd83c94e8ca93d6d85d67bad60",
          "address": "Moscow, Volkhonka St. 14",
          "square": 712.0,
          "name": "warehouse"
        },
        "id": "a4e4b5b61e774d1ebf8f023bedf4dd60",
        "name": "D07"
      },
      {
        "__class__": "warehouse_model",
        "warehouse_owner": {
          "__class__": "organization_model",
          "inn": "1350791749",
          "id": "4ddf13da709c4789a9c4eac446c6357d",
          "form_of_ownership": "ООО",
          "bic": "782189947",
          "current_account": "78328490185897461647",
          "name": "Ромашка"
        },
        "description_of_building": {
          "__class__": "building_model",
          "base_unit": {
            "__class__": "unit_of_measurement_model",
            "common_coef": 1000000,
            "id": "fd0dff5ee8254d92a14d92aed0b84386",
            "base": {
              "__class__": "unit_of_measurement_model",
              "common_coef": 100,
              "id": "80e802a699384622a2e7379115f9924d",
              "base": {
                "__class__": "unit_of_measurement_model",
                "common_coef": 1,
                "id": "bd3f67ac65a64221b77f4593b3754ebb",
                "base": null,
                "coef": 1,
                "name": "square millimeter"
              },
              "coef": 100,
              "name": "square centimeter"
            },
            "coef": 10000,
            "name": "square meter"
          },
          "id": "288352655493429c93696726f1b96e42",
          "address": "Voronezh, 25th October St. 25",
          "square": 119.0,
          "name": "warehouse"
        },
        "id": "fac61bc3d71e4d4aa88c3e49f0fd573a",
        "name": "D10"
      }
    ]
  }
}
```
