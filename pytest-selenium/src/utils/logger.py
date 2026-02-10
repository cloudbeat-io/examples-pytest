import os
import logging

path = os.path.join('.', 'logs', 'automation.log')
os.makedirs(os.path.dirname(path), exist_ok=True)

class CreateLog:
    @staticmethod
    def generate_log():
        fh = logging.FileHandler(filename=path, mode='a', encoding='utf-8')
        formatter = logging.Formatter('%(asctime)s: %(levelname)s: %(message)s', datefmt='%m/%d/%Y %I:%M:%S %p')
        log = logging.getLogger()
        log.setLevel(logging.INFO)
        fh.setFormatter(formatter)
        log.addHandler(fh)
        return log
