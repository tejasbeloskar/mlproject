from setuptools import find_packages, setup # pyright: ignore[reportMissingModuleSource]
from typing import List


hyphen_e_dot = '-e .'
def get_requirements(file_path: str) -> List[str]:
    requirements = []
    with open(file_path) as file_obj:
        requirements = file_obj.readlines()
        requirements = [req.replace("\n", "") for req in requirements]
        
        if hyphen_e_dot in requirements:
            requirements.remove(hyphen_e_dot)
    return requirements



setup(
    name="mlproject",
    version="0.1.0",
    author = "Tejas",
    author_email = 'tgbeloskar@gmail.com',
    packages=find_packages(),
    install_requires = get_requirements('requirements.txt')
) 