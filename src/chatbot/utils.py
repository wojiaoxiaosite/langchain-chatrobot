import os
from typing import Optional


def load_env_file(file_path: str = ".env") -> bool:
    """加载环境变量文件"""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    key, value = line.split("=", 1)
                    os.environ[key.strip()] = value.strip()
        return True
    except Exception as e:
        print(f"加载环境变量文件失败: {e}")
        return False


def get_env_var(key: str, default: Optional[str] = None) -> Optional[str]:
    """获取环境变量"""
    return os.environ.get(key, default)
