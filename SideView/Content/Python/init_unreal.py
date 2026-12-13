import unreal
import station
if "-run=pythonscript" not in unreal.SystemLibrary.get_command_line().lower():
    mist_tick=unreal.register_slate_post_tick_callback(station.tick)
