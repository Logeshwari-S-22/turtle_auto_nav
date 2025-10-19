from setuptools import find_packages, setup

package_name = 'turtle_auto_nav'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='logeshwari',
    maintainer_email='latha4598150@gmail.com',
    description='Autonomous TurtleSim navigation node',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'auto_nav = turtle_auto_nav.auto_nav:main',
        ],
    },
)

