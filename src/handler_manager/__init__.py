from mcdreforged.api.all import PluginServerInterface, event_listener


def on_load(server: PluginServerInterface, _):
    server.logger.info("Loading HandlerManager...")


@event_listener("HandlerMixinEvent")
def on_new_handler_loaded(server: PluginServerInterface, event):
    server.logger.info(f"handler_name={event.handler_name}")
    server.logger.info(f"handler_class={event.handler_class}")
    server.logger.info(f"handler_mixin={event.handler_mixin}")
    server.logger.info(f"handler_register_disabler={event.handler_register_disabler}")
    server.logger.info(f"spec_version={event.spec_version}")
