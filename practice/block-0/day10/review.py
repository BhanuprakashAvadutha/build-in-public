import os

class ConfigError(Exception):
    pass

def get_setting(name):
    try:
        if name in os.environ:                       # is it a key?  (like the warm-up)
            print(os.environ[name])                 # yes → hand back the value, stop here
    except ConfigError as e:
        return (e, name)  # no → our own clear error

print(get_setting("USERNAME"))
print(get_setting("AGENT_MODEL"))