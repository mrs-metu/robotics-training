from glob import glob

from setuptools import setup

package_name = 'mrs_reader'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
        ('share/' + package_name + '/config', glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Training example',
    maintainer_email='training@example.org',
    description='Read a joint angle and apply a configurable offset.',
    license='TODO',
    entry_points={
        'console_scripts': [
            'reader = mrs_reader.reader:main',
        ],
    },
)
