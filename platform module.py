import platform
# this deals with the actual machine

# get all functions keyword everything in the module
# print(dir(platform))

# 1. platform() -> platform's data
print(platform.platform())

# 2. machine() -> gives generic name of the processor which runs your os together with python
print(platform.machine())

# 3. processor() -> real processor name
print(platform.processor())

# 4. system() returns the generic OS name as a string
print(platform.system())

# 5. version() -> return version of os
print(platform.version())

# 6. 