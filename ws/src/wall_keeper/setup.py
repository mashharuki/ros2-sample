from glob import glob

from setuptools import find_packages, setup

package_name = 'wall_keeper'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.py')),
        ('share/' + package_name + '/config', glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='mashharuki',
    maintainer_email='noreply@example.com',
    description='壁から一定距離を保つロボットのシミュレーションと P 制御',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'simulator = wall_keeper.simulator:main',
            'controller = wall_keeper.controller:main',
        ],
    },
)
