# Plugin system
class Plugin:
    def __init__(self, name):
        self.name = name

    def execute(self):
        pass

class PluginManager:
    def __init__(self):
        self.plugins = []

    def add_plugin(self, plugin):
        self.plugins.append(plugin)

    def execute_plugins(self):
        for plugin in self.plugins:
            plugin.execute()

# Misol uchun pluginlar
class HelloPlugin(Plugin):
    def execute(self):
        print("Salom!")

class GoodbyePlugin(Plugin):
    def execute(self):
        print("Xayr!")

# Plugin systemni ishga tushirish
manager = PluginManager()
manager.add_plugin(HelloPlugin("Hello"))
manager.add_plugin(GoodbyePlugin("Goodbye"))
manager.execute_plugins()
```

Kodda quyidagilar mavjud:

- `Plugin` classi pluginlarning asosiy klassi bo'lib, u quyidagilar bilan xususiyatlarga ega:
  - `name` - plugin nomi
  - `execute` - pluginni bajarish uchun metod
- `PluginManager` classi pluginlarni boshqarish uchun klass bo'lib, u quyidagilar bilan xususiyatlarga ega:
  - `plugins` - pluginlar ro'yxati
  - `add_plugin` - pluginni qo'shish uchun metod
  - `execute_plugins` - pluginlarni bajarish uchun metod
- Misol uchun `HelloPlugin` va `GoodbyePlugin` klasslari pluginlarning namunalaridir.
