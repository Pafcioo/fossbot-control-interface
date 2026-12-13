from setuptools import find_packages, setup

package_name = 'window_cmd_vel_pub'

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
    description='Controlling a robot movement based on position of the cursor in the window',
    license='MIT',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'window_control = window_cmd_vel_pub.window_cmd_vel_pub:main',
        ],
    },
)
