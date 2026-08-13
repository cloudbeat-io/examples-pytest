import os
import configparser

# resolve relative to this file, not the process CWD - the CWD depends on where
# pytest is invoked from (e.g. CloudBeat runs it from the repo root, not this
# project's own folder), so a CWD-relative path silently reads a missing file
path = os.path.join(os.path.dirname(__file__), '..', '..', 'configuration', 'config.ini')
config = configparser.RawConfigParser()
config.read(path)


class ReadConfig():
    @staticmethod
    def getURL():
        return config.get('global data', 'baseURL')

    @staticmethod
    def getStandardUser():
        return config.get('global data', 'standardUser')

    @staticmethod
    def getLockedUser():
        return config.get('global data', 'lockedUser')

    @staticmethod
    def getInvalidUser():
        return config.get('global data', 'invalidUser')

    @staticmethod
    def getPassword():
        return config.get('global data', 'password')
