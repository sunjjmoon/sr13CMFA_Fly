from .built_in_packages import gzip, pickle, pathlib, it
from .third_party_packages import np


def isdigit(number):
    return isinstance(number, (float, int))

def pickle_save(obj, file_path):
    """
    Modified to save pickle objects (dicts, metadata) into the same HDF5 file
    used for flux arrays, instead of creating separate .pkl/.gz files.
    Detects dataset folder and stores the object as a JSON string within the .h5 structure.
    """
    import os, h5py, json
    from datetime import datetime

    # Set output
    abs_path = os.path.abspath(file_path)
    parts = abs_path.split(os.sep)
    if "experimental_data_analysis" in parts:
        idx = parts.index("experimental_data_analysis")
        base_dir = os.sep.join(parts[:idx + 1])  # up to .../experimental_data_analysis
        dataset_name = parts[idx + 1] if len(parts) > idx + 1 else "default_dataset"
    else:
        base_dir = os.path.dirname(abs_path)
        dataset_name = "unknown_dataset"

    h5_master = os.path.join(base_dir, dataset_name, "raw_flux_analysis.h5")
    os.makedirs(os.path.dirname(h5_master), exist_ok=True)

    # dataset path
    rel_path = os.path.relpath(abs_path, os.path.join(base_dir, dataset_name))
    group_dir, dataset_name_part = os.path.split(rel_path)
    group_dir = group_dir.replace("\\", "/")

    # Convert object to JSON serializable form
    try:
        json_str = json.dumps(obj)
    except TypeError:
        # fallback for non-serializable (e.g., numpy types)
        def safe_convert(o):
            if hasattr(o, "tolist"):
                return o.tolist()
            try:
                json.dumps(o)
                return o
            except TypeError:
                return str(o)

        json_str = json.dumps(obj, default=safe_convert)

    # Store inside the same HDF5 file
    with h5py.File(h5_master, "a") as f:
        grp = f.require_group(group_dir)
        if dataset_name_part in grp:
            del grp[dataset_name_part]
        grp.create_dataset(dataset_name_part, data=json_str.encode("utf-8"))
        grp.attrs["last_saved"] = datetime.now().isoformat()
        grp.attrs["source_path"] = abs_path
#    print(
#        f"[HDF5 export] Saved metadata → {group_dir}/{dataset_name_part} in {os.path.basename(h5_master)} ({dataset_name})")


def pickle_load(file_path):
    with gzip.open(file_path, 'rb') as f_in:
        obj = pickle.load(f_in)
    return obj


def check_file_existence(file_path):
    file_path_obj = pathlib.Path(file_path)
    return file_path_obj.exists()

def check_and_mkdir_of_direct(direct_str, file_path=False):
    """
    Skip creating subfolders for each sample
    all results (arrays + metadata) into a single consolidated .h5 file.
    """

    import pathlib, os

    direct_obj = pathlib.Path(direct_str)
    if file_path:
        direct_obj = direct_obj.parent

    path_str = str(direct_obj)

    if "experimental_data_analysis" in path_str:
        parts = path_str.split("experimental_data_analysis")
        base_dir = parts[0] + "experimental_data_analysis"
        dataset_sub = path_str[len(base_dir):].strip("/\\").split(os.sep)[0] if len(parts) > 1 else None

        # Create just up to .../experimental_data_analysis/dataset_name/
        base_path = pathlib.Path(base_dir)
        base_path.mkdir(parents=True, exist_ok=True)
        if dataset_sub:
            dataset_path = base_path / dataset_sub
            dataset_path.mkdir(parents=True, exist_ok=True)


def npz_load(raw_path, *args, allow_pickle=False):
    result_list = []
    suffix_path = '{}.npz'.format(raw_path)
    with np.load(suffix_path, allow_pickle=allow_pickle) as data:
        for label in args:
            result_list.append(data[label])
    if len(result_list) == 1:
        return result_list[0]
    else:
        return result_list


def npz_save(path, **kwargs):
    """
    Modified save function to consolidate all .npz outputs
    into a single HDF5 file (raw_flux_analysis.h5) with hierarchical structure.
    """

    import os, h5py
    from datetime import datetime

    abs_path = os.path.abspath(path)
    parts = abs_path.split(os.sep)
    if "experimental_data_analysis" in parts:
        idx = parts.index("experimental_data_analysis")
        base_dir = os.sep.join(parts[:idx + 1])  # up to .../experimental_data_analysis
        dataset_name = parts[idx + 1] if len(parts) > idx + 1 else "default_dataset"
    else:
        # fallback if structure differs
        base_dir = os.path.dirname(abs_path)
        dataset_name = "unknown_dataset"

    h5_master = os.path.join(base_dir, dataset_name, "raw_flux_analysis.h5")
    os.makedirs(os.path.dirname(h5_master), exist_ok=True)

    rel_path = os.path.relpath(abs_path, os.path.join(base_dir, dataset_name))
    group_path = rel_path.replace("\\", "/")

    with h5py.File(h5_master, "a") as f:
        # separate group path and dataset name
        group_dir, dataset_name_part = os.path.split(group_path)
        grp = f.require_group(group_dir)

        for key, value in kwargs.items():
            dataset_name = key  # e.g., 'solution_array', 'time_array', 'loss_array'
            if dataset_name in grp:
                del grp[dataset_name]

            # ensure array type
            if isinstance(value, (list, tuple)):
                value = np.array(value)

            grp.create_dataset(dataset_name, data=value)

        grp.attrs["last_saved"] = datetime.now().isoformat()
        grp.attrs["source_path"] = abs_path

 #  print(f"[HDF5 export] Saved → {group_dir}/{dataset_name_part} in {os.path.basename(h5_master)} ({dataset_name})")


def replace_invalid_file_name(file_name):
    file_name = file_name.replace(':', '__')
    file_name = file_name.replace('/', '_')
    return file_name


def replace_result_label_to_sheet_name(result_label):
    maximal_sheet_name_len = 28  # Maximal length of sheet name
    result_label = replace_invalid_file_name(result_label).replace('__', '_')
    return result_label[:maximal_sheet_name_len]


def default_parameter_extract(
        option_dict: dict, key, default_value=None, force=False, pop=False, repeat_default_value=False):
    def single_extract(_option_dict, _key, _default_value):
        if force or _key in _option_dict:
            if pop:
                _value = _option_dict.pop(_key)
            else:
                _value = _option_dict[_key]
            return _value
        else:
            return _default_value

    if isinstance(key, str):
        return single_extract(option_dict, key, default_value)
    elif isinstance(key, (list, tuple)):
        result_list = []
        if isinstance(default_value, (list, tuple)):
            default_value_iter = default_value
        elif force or repeat_default_value:
            default_value_iter = it.repeat(default_value)
        else:
            raise ValueError()
        for each_key, each_default_value in zip(key, default_value_iter):
            result_list.append(single_extract(option_dict, each_key, each_default_value))
        return result_list
    else:
        raise ValueError()

