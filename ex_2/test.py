from solution import Load

tickets = Load.write('tickets.txt')
print('-' * 79)
print(f"{'NAME':<15}{'FROM':<6}{'TO':<6}{'DATE/TIME':<20}{'FLIGHT':<8}{'SEAT':<6}{'CLASS':<10}{'GATE':<5}")
print('=' * 79)
for item in Load.data:
    print(item)
print('-' * 79)
