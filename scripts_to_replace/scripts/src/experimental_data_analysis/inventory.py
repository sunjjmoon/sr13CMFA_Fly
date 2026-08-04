from ..common.built_in_packages import ValueEnum


class DataModelType(ValueEnum):
    fangchao_data_fruit_fly = 'fangchao_data_fruit_fly'
    fangchao_data_cultured_cell = 'fangchao_data_cultured_cell'
    sunjin_data_fruit_fly = 'sunjin_data_fruit_fly'
    sunjin_data_fruit_fly_lcms = 'sunjin_data_fruit_fly_lcms'
    xianyi_data_embryo = 'xianyi_data_embryo'
    fly_data = 'fly_data'


data_model_comment = {
    DataModelType.fangchao_data_fruit_fly:
        'Data from original MFA-collaboration-2024',
    DataModelType.fangchao_data_cultured_cell:
        'Data from original MFA-collaboration-2024',
    DataModelType.sunjin_data_fruit_fly:
        'Data from Sunjin fly spatial dataset',
    DataModelType.sunjin_data_fruit_fly_lcms:
        'Data from sunjin fly lcms dataset',
    DataModelType.xianyi_data_embryo:
        'Data from Xianyi embryo spatial dataset',
    DataModelType.fly_data:
        'Data from fly spatial dataset',
}


class RunningMode(ValueEnum):
    flux_analysis = 'flux_analysis'
    result_process = 'result_process'
    raw_experimental_data_plotting = 'raw_experimental_data_plotting'
    solver_output = 'solver_output'

