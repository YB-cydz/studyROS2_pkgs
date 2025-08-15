from setuptools import find_packages, setup

package_name = 'factorial_srv'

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
    maintainer='storm',
    maintainer_email='3347963340@qq.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'fac_client = factorial_srv.fac_client:main',
            'fac_srv = factorial_srv.fac_srv:main'
        ],
    },
)
