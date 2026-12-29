import sys

if sys.version_info < (3, 12):
    sys.exit("Este programa necesita Python 3.12 o posterior")

print(sys.version_info.major, sys.version_info.minor)
print(sys.version)
