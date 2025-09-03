import yaml
import os

def load_yaml(file_path):
    """
    读取 YAML 文件并返回字典
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)
