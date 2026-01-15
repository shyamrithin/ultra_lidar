from setuptools import setup

package_name = 'ultra_lidar'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='esperg',
    maintainer_email='you@email.com',
    description='Ultrasonic LiDAR',
    license='MIT',
    entry_points={
        'console_scripts': [
            'ultra_lidar = ultra_lidar.lidar_node:main',
        ],
    },
)
