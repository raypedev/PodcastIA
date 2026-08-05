class BaseTool:

    def run(self, *args, **kwargs):
        raise NotImplementedError(
            "Cada herramienta debe implementar el método run()."
        )