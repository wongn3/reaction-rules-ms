import time

def send_request(material_a, material_b):
    with open('reaction_request.txt', 'w') as file:
        file.write(f'material_a={material_a}\n')
        file.write(f'material_b={material_b}')


# test 1: wet sand
send_request(
    material_a='sand',
    material_b='water'
)

time.sleep(5)

# test 2: same material
send_request(
    material_a='sand',
    material_b='sand'
)

time.sleep(5)

# test 3: no reaction
send_request(
    material_a='sand',
    material_b='grass'
)

time.sleep(5)

# test 4: inverse of test 3
send_request(
    material_a='grass',
    material_b='sand'
)

time.sleep(5)

# test 5: mud
send_request(
    material_a='grass',
    material_b='water'
)

time.sleep(5)

# test 6: secondary material
send_request(
    material_a='mud',
    material_b='wet_sand'
)

time.sleep(5)

# test 7: invalid material
send_request(
    material_a='gsrndfts',
    material_b=''
)
