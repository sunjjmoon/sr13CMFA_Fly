from .data_metabolite_to_standard_name_dict import data_metabolite_to_standard_name_dict
from scripts.src.common.config import Direct, DataType, Keywords as CommonKeywords
from scripts.src.core.common.classes import TransformDict
from ..complete_dataset_class import CompleteDataset
from ..common_functions import average_mid_data_dict


class Keyword(object):
    labeling = 'labeling'
    tissue = 'tissue'
    age = 'age'
    condition = 'condition'
    index = 'index'

    sucrose = 'sucrose'
    glutamine = 'glutamine'
    glucose = 'glucose' # Added

    whole_body = 'wholebody'
    sperm = 'sperm'

    adult = 'adult'
    old = 'old'

    ctrl = 'ctrl'
    mr = 'mr'
    mr_fa = 'mr_fa'

    prefix = 'prefix'

    ctrl_mr_mrfa = 'ctrl_mr_mrfa'

    pixel = 'pixel' # added for spatial data (X_Y format)

    age_mapping_dict = TransformDict(**{
        'Adult': adult,
        'Old': old,
    })
    condition_mapping_dict = TransformDict(**{
        'Ctrl': ctrl,
        'MR': mr,
        'MR/FA': mr_fa,
    })
    index_average_list = [1, 2, 3]


class SpecificParameters(CompleteDataset):
    def __init__(self):
        super(SpecificParameters, self).__init__()
        self.mixed_compartment_list = ('c', 'm')
       # self.current_direct = "{}/fangchao_data".format(Direct.data_direct)
       # self.file_path = "{}/13C_labeling_data_Fangchao.xlsx".format(self.current_direct)

        # --- Update folder and file name to your dataset ---
#        self.current_direct = "{}/sunjin_data".format(Direct.data_direct)
 #       self.file_path = "{}/13C_labeling_data_sunjin.xlsx".format(self.current_direct)

        # Updated
     #   self.current_direct = "{}/xianyi_data".format(Direct.data_direct)
     #   self.file_path = "{}/13C_labeling_data_xianyi.csv".format(self.current_direct)
        self.current_direct = "{}/fly_data".format(Direct.data_direct)
        self.file_path = "{}/13C_labeling_data_fly.csv".format(self.current_direct)

        #self.sheet_name_dict = {
        #    'sucrose_wholebody': {
        #        Keyword.labeling: Keyword.sucrose,
        #        Keyword.tissue: Keyword.whole_body,
        #    },
        #    'sucrose_sperm': {
        #        Keyword.labeling: Keyword.sucrose,
        #        Keyword.tissue: Keyword.sperm,
        #    },
        #    'glutamine_wholebody': {
        #        Keyword.labeling: Keyword.glutamine,
        #        Keyword.tissue: Keyword.whole_body,
        #    },
        #    'glutamine_sperm': {
        #        Keyword.labeling: Keyword.glutamine,
        #        Keyword.tissue: Keyword.sperm,
        #    }
        #}

        # Excel sheet
        self.sheet_name_dict = {
            'glucose_wholebody': { # glutamine_wholebody
                Keyword.labeling: Keyword.glucose, # glucose
                Keyword.tissue: Keyword.whole_body,
            },
           # 'glutamine_wholebody': {
           #     Keyword.labeling: Keyword.glutamine,
           #     Keyword.tissue: Keyword.whole_body,
           # },
                    
            # Add more sheets here later if needed
            # e.g. 'glucose_muscle': {Keyword.labeling: Keyword.glucose, Keyword.tissue: Keyword.muscle}
        }

       # self.test_experiment_name_prefix = "sucrose_wholebody"
       # self.test_col = 'Adult_Ctrl_1'
        self.test_experiment_name_prefix = "glucose_wholebody" #
        self.test_col = 'x100_y16_1' # any sample column name

    #    self._complete_data_parameter_dict_dict = {
    #        current_sheet_name: {
    #            'xlsx_file_path': self.file_path,
    #            'xlsx_sheet_name': current_sheet_name,
    #            'index_col_name': "Name",
    #            'mixed_compartment_list': self.mixed_compartment_list,
    #            'to_standard_name_dict': data_metabolite_to_standard_name_dict}
    #        for current_sheet_name in self.sheet_name_dict.keys()}

        self._complete_data_parameter_dict_dict = {
            sheet_name: {
                'xlsx_file_path': self.file_path,
                'xlsx_sheet_name': sheet_name,
                'index_col_name': "Name",
                'mixed_compartment_list': self.mixed_compartment_list,
                'to_standard_name_dict': data_metabolite_to_standard_name_dict
            }
            for sheet_name in self.sheet_name_dict.keys()
        }       

     #   self._test_data_parameter_dict_dict = {
     #       DataType.test: {
     #           'xlsx_file_path': self.file_path,
     #           'xlsx_sheet_name': self.test_experiment_name_prefix,
     #           'index_col_name': "Name",
     #           'mixed_compartment_list': self.mixed_compartment_list,
     #           'to_standard_name_dict': data_metabolite_to_standard_name_dict}}
        
                # --- Test dataset for debug mode ---
        self._test_data_parameter_dict_dict = {
            DataType.test: {
                'xlsx_file_path': self.file_path,
                'xlsx_sheet_name': self.test_experiment_name_prefix,
                'index_col_name': "Name",
                'mixed_compartment_list': self.mixed_compartment_list,
                'to_standard_name_dict': data_metabolite_to_standard_name_dict
            }
        }

    @staticmethod
    def project_name_generator(labeling, tissue, age, condition, index):
        return '{}__{}__{}__{}__{}'.format(labeling, tissue, age, condition, index)

    def add_data_sheet(self, sheet_name, current_data_dict):
        final_result_dict = self.complete_dataset
        if sheet_name == DataType.test:
            final_result_dict[DataType.test] = current_data_dict
        else:
            current_information_dict = self.sheet_name_dict[sheet_name]
            labeling_name = current_information_dict[Keyword.labeling]
            tissue_name = current_information_dict[Keyword.tissue]
            if labeling_name not in final_result_dict:
                final_result_dict[labeling_name] = {}
            if tissue_name not in final_result_dict[labeling_name]:
                final_result_dict[labeling_name][tissue_name] = {}
            for data_label, specific_data_dict in current_data_dict.items():

                # Update
                parts = data_label.split('_')

                if len(parts) == 3:
                    raw_age, raw_condition, index_str = parts
                elif len(parts) == 2:
                    # Adapted for X_Y format
                    raw_condition, index_str = parts
                    raw_age = 'Adult'  # assign a dummy name
                else:
                    raise ValueError(f"Unexpected label format: {data_label}")
                # x100_y16_1 naming
                # If starts with 'x', assign as "age" (e.g., x100)
                if raw_age.startswith("x"):
                    age = raw_age
                else:
                    age = Keyword.age_mapping_dict.get(raw_age, Keyword.adult)

                if raw_condition.startswith("y"):
                    condition = raw_condition  # literal key (e.g., y16)
                else:
                    condition = Keyword.condition_mapping_dict.get(raw_condition, raw_condition)

                if age not in final_result_dict[labeling_name][tissue_name]:
                    final_result_dict[labeling_name][tissue_name][age] = {}
                if condition not in final_result_dict[labeling_name][tissue_name][age]:
                    final_result_dict[labeling_name][tissue_name][age][condition] = {}

                try:
                    idx = int(index_str)
                except ValueError:
                    idx = 1
                final_result_dict[labeling_name][tissue_name][age][condition][idx] = specific_data_dict

    def _complete_return_dataset(self, param_dict):
        labeling_name = param_dict[Keyword.labeling]
        tissue_name = param_dict[Keyword.tissue]
        age = param_dict[Keyword.age]
        condition = param_dict[Keyword.condition]
        index_num = param_dict[Keyword.index]

        if labeling_name not in self.complete_dataset:
          #  print(f"[Warning] Tracer '{labeling_name}' not found in complete_dataset. Skipping this tracer.")
            return None, None, None

        # handle pixel or X_Y naming
        try:
            condition_dict = self.complete_dataset[labeling_name][tissue_name][age]
        except KeyError as e:
            print(f"[Warning] Missing entry for tracer '{labeling_name}', tissue '{tissue_name}', or age '{age}'. Skipping.")
            return None, None, None

        # check condition key
        if condition not in condition_dict:
            print(f"[Warning] Condition '{condition}' not found in dataset for {labeling_name}/{tissue_name}/{age}. "
                f"Available keys: {list(condition_dict.keys())}")
            return None, None, None

        # direct index lookup
        sub_dict = condition_dict[condition]
        if index_num not in sub_dict:
            print(f"[Warning] Index {index_num} not found under condition '{condition}' "
                f"for tracer '{labeling_name}'. Available indices: {list(sub_dict.keys())}")
            return None, None, None

        # retrieve MID data
        if index_num == CommonKeywords.average:
            final_target_metabolite_data_dict = average_mid_data_dict(
                self.complete_dataset[labeling_name][tissue_name][age][condition],
                Keyword.index_average_list)
        else:
            final_target_metabolite_data_dict = self.complete_dataset[
                labeling_name][tissue_name][age][condition][index_num]

        final_input_metabolite_data_dict = None
        project_name = self.project_name_generator(labeling_name, tissue_name, age, condition, index_num)

        return project_name, final_target_metabolite_data_dict, final_input_metabolite_data_dict



    def _test_return_dataset(self, param_dict=None):
        final_target_metabolite_data_dict = self.complete_dataset[
            DataType.test][self.test_col]
        final_input_metabolite_data_dict = None
        project_name = DataType.test
        return project_name, final_target_metabolite_data_dict, final_input_metabolite_data_dict
