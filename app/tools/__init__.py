from app.tools.files import read_yby_file, write_yby_file
from app.tools.memory_tools import search_yby_knowledge, search_yby_memory, web_search
from app.tools.mqtt import publish_mqtt
from app.tools.platformio import platformio_build
from app.tools.voice_tools import create_calendar_event, create_reminder, vibrate_watch

TOOLS = [
    read_yby_file,
    write_yby_file,
    platformio_build,
    publish_mqtt,
    search_yby_memory,
    search_yby_knowledge,
    web_search,
    create_reminder,
    create_calendar_event,
    vibrate_watch,
]

__all__ = [
    "TOOLS",
    "read_yby_file",
    "write_yby_file",
    "platformio_build",
    "publish_mqtt",
    "search_yby_memory",
    "search_yby_knowledge",
    "web_search",
    "create_reminder",
    "create_calendar_event",
    "vibrate_watch",
]
