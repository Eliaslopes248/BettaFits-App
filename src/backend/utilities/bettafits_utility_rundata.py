import argparse
from typing import Any

from .bettafits_utility_rc import RC


"""This file will hold a global utility cache for data in the server"""
global_args = {}

def GetData(field: str, default: Any) -> Any | None:
    """Reads cache for fields data, returns default if not found"""
    data = global_args.get(field) or None
    if data:
        return data
    return default

def AddData(key: str, data: Any) -> RC:
    """Adds a key/value pair to global args"""
    global_args[key] = data
    return RC.OK

def GetCLIArgsKey() -> str:
    """Returns key for command-line args"""
    return "cli_args"

def GetCLIArgs() -> dict:
    """Returns the dict of command-line arguments passed at runtime"""
    args = GetData(GetCLIArgsKey(), None) or {}
    return args

def CacheCLIArgs(args: argparse.Namespace) -> RC:
    """Cache all command-line args in global_args"""
    args_dict = {}

    # set key:values 
    for k, v in vars(args).items():
        args_dict[k] = v
    
    AddData(GetCLIArgsKey, args_dict)
    return RC.OK
    