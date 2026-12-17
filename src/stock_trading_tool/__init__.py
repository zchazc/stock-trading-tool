import codecs

import yaml
import os
from rqalpha import run_file

default_config_path = os.path.join(os.path.dirname(__file__), '..', '..', 'config.yml')

def main() -> None:

    config = load_yaml(default_config_path)
    strategy_file_path = config["base"]["strategy_file"]
    run_file(strategy_file_path, config)


def load_yaml(path):
    with codecs.open(path, encoding='utf-8') as f:
        return yaml.safe_load(f)