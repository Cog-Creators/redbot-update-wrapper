import os
import sys
import sysconfig

__all__ = ("find_redbot_update_bin",)


def _get_user_scheme() -> str:
    if sys.version_info >= (3, 10):
        return sysconfig.get_preferred_scheme("user")
    if sys.platform == "darwin" and getattr(sys, "_framework", None):
        return "osx_framework_user"
    return f"{os.name}_user"


def find_redbot_update_bin() -> str:
    binary_name = "redbot-update" + sysconfig.get_config_var("EXE")

    path = os.path.join(sysconfig.get_path("scripts"), binary_name)
    if os.path.isfile(path):
        return path

    # `pip install --user` puts scripts in the user scheme's scripts directory instead
    user_path = os.path.join(sysconfig.get_path("scripts", _get_user_scheme()), binary_name)
    if os.path.isfile(user_path):
        return user_path

    raise FileNotFoundError(path)
