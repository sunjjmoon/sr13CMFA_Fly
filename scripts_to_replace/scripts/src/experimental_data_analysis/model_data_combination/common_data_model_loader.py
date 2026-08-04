from ..inventory import DataModelType


def common_data_model_function_loader(model_name):
    if model_name == DataModelType.fangchao_data_fruit_fly:
        from . import fangchao_data_fruit_fly as data_model_object
    elif model_name == DataModelType.fangchao_data_cultured_cell:
        from . import fangchao_data_cultured_cell as data_model_object
    elif model_name == DataModelType.sunjin_data_fruit_fly_lcms:
        from . import sunjin_data_fruit_fly_lcms as data_model_object
    elif model_name == DataModelType.xianyi_data_embryo:
        from . import xianyi_data_embryo as data_model_object
    elif model_name == DataModelType.fly_data:
        from . import fly_data as data_model_object
    else:
        raise ValueError()
    return data_model_object
