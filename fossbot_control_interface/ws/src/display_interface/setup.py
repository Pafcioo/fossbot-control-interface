from setuptools import find_packages, setup

package_name = 'display_interface'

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
    maintainer='pawel-zawalniak',
    maintainer_email='pzawalniak@gmail.com',
    description='GUI interface for display robot values live',
    license='MIT',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'camera = display_interface.disp_camera_image:main',
            'odom = display_interface.odometry_plot_live:main',
            'lidar = display_interface.lidar_plot_live:main',
        ],
    },
)
