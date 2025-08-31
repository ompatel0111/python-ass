
def read_file(filename):
    try:
        file1 = open(filename, 'r')
        filename = file1.readlines()

        for line in filename:
            print(line.strip())
        file1.close()
    except FileNotFoundError:
        print(f"{filename} not found or {filename} doesn't exist")
read_file('sample.txt')
