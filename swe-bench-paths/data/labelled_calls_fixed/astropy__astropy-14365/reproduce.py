from astropy.table import Table

# Create a test QDP file with lowercase commands
with open('test.qdp', 'w') as f:
    f.write('read serr 1 2\n')
    f.write('1 0.5 1 0.5\n')

try:
    # Try to read the file
    table = Table.read('test.qdp', format='ascii.qdp')
    print("Success! Table read correctly:")
    print(table)
except Exception as e:
    print(f"Error: {e}")
