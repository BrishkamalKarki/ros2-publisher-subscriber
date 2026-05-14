from setuptools import find_packages, setup # both are functions

package_name = 'learning_ros2_py'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']), # calling the function find_packages with excluding test folder
    data_files=[ # copying the file (inside of the folder resource) to install/learning_ros2_py/share/ament_index/resource_index/packages/  so that ros2 pkg list can see this package in existance
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
            # copying the file .xml to the folder install/learning_ros2_py/share/learning_ros2_py/ so that ros2 can see what are the dependencies
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'], # python dependent packages
    zip_safe=True, # this package can run even if it is zipped as .zip archive
    maintainer='colonel-karna',
    maintainer_email='colonelkarna@gmail.com',
    description='This is a simple ros2 fundamental demonstrating the publisher and subscriber node in python.',
    license='Apache-2.0',
    extras_require={ # optional python packages
        'test': [
            'pytest',
        ],
    },
    entry_points={ # creating executable terminal command
        'console_scripts': [
          'simple_publisher = learning_ros2_py.simple_publisher:main', # inside of python package inside of falano file run the main function
          'simple_subscriber = learning_ros2_py.simple_subscriber:main'
        ],
    },
)
