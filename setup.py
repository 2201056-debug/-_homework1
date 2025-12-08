from setuptools import setup

package_name = 'kangjun_homework1_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='kangjun',
    maintainer_email='test@example.com',
    description='Homework1 Publisher and Subscriber',
    entry_points={
        'console_scripts': [
            'kangjun_publisher = kangjun_homework1_pkg.kangjun_publisher:main',
            'kangjun_subscriber = kangjun_homework1_pkg.kangjun_subscriber:main',
        ],
    },
)
