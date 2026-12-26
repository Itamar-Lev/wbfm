import pytest


@pytest.fixture(autouse=True)
def no_neuron_id_networks(monkeypatch):
    """
    The networks in the default config file only exist in the Zimmer lab: without this, step 4 would use them there, also
    for synthetic recordings. For the tests of this part see test_suggest_neuron_ids_pipeline.py
    """
    import importlib
    step_4 = importlib.import_module('wbfm.scripts.4-make_final_traces')
    monkeypatch.setattr(step_4, 'neuron_id_networks_path', lambda: None)


@pytest.fixture(autouse=True)
def unsaved_names_folder(tmp_path, monkeypatch):
    """The table of neuron names keeps unsaved changes on this computer: not in the real folder during tests"""
    folder = tmp_path / 'unsaved_names_on_this_computer'
    monkeypatch.setenv('WBFM_UNSAVED_NAMES_FOLDER', str(folder))
    return folder

