import random

def generate_ip():

    return ".".join(
        str(random.randint(1,254))
        for _ in range(4)
    )