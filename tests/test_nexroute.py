import llm
from llm.plugins import load_plugins, pm


def test_plugin_is_installed():
    load_plugins()
    names = [mod.__name__ for mod in pm.get_plugins()]
    assert "llm_nexroute" in names


def test_models_are_registered_with_the_base_url():
    load_plugins()
    models = [model for model in llm.get_models() if model.model_id.startswith("nexroute/")]
    assert len(models) == 11
    for model in models:
        assert str(model).startswith("NexRoute: nexroute/")
        assert model.api_base == "https://nexroute.run/v1"
        assert model.needs_key == "nexroute"


def test_sync_and_async_share_a_model_id():
    load_plugins()
    sync = {model.model_id for model in llm.get_models() if model.model_id.startswith("nexroute/")}
    async_models = {
        model.model_id for model in llm.get_async_models() if model.model_id.startswith("nexroute/")
    }
    assert sync == async_models
