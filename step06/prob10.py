packing_list = []

item = input('Item(done to stop): ')
while item != 'done':
    packing_list.append(item)
    item = input('Item (done to stop):')

print(f'You packed {len(packing_list)} items: ')
for i in packing_list:
    print('-', i)