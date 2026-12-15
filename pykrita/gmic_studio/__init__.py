from krita import Krita, DockWidgetFactory, DockWidgetFactoryBase

from .compat import enum
from .docker import StudioDocker
from .extension import StudioExtension

Krita.instance().addExtension(StudioExtension(Krita.instance()))
Krita.instance().addDockWidgetFactory(
    DockWidgetFactory("gmic_studio_docker", enum(DockWidgetFactoryBase, "DockPosition", "DockRight"), StudioDocker))
