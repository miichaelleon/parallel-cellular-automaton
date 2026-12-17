import argparse
from multiprocessing import Pool

parser = argparse.ArgumentParser()

parser.add_argument("-i", help="input file path", type=str)
parser.add_argument("-o", help="output file path", type=str)
parser.add_argument("-p", "--processes", default=1, help="number of processes", type=int)

args = parser.parse_args()

input_file_name = args.i
output_file_name = args.o
process_count = args.processes

# constant variables
HEALTHY_O_CELL = 3
WEAKENED_O_CELL = 1
HEALTHY_X_CELL = -3
WEAKENED_X_CELL = -1
DEAD_CELL = 0

def main():
    if (process_count is not None and process_count <= 0):
        raise Exception("Error: Negative amount of processes")

    print("Project :: R11862944")

    matrix = getMatrix()
    for _ in range(100):
        new_matrix = []

        process_pool = Pool(processes=process_count)
        pool_data = []

        for row_num in range(len(matrix)):
            matrix_data = [matrix, row_num]
            pool_data.append(matrix_data)

        final_data = process_pool.map(process_matrix_row, pool_data)

        del(pool_data)

        for row in final_data:
            new_matrix.append(row)

        matrix = new_matrix

    write_matrix_to_file(new_matrix)

# this function gets the matrix from the input file and puts it in numerical form in a 2D array
def getMatrix():
    # empty list that holds the matrix
    matrix = []

    with open(input_file_name, "r") as infile:
        # read each row into the list
        for line in infile:
            matrix.append(line)

    # remove any new line escape secquences in the matrix
    for index in range(len(matrix)):
        matrix[index] = matrix[index].rstrip("\n")

    # creates an empty 2D array to hold the numeric version of the matrix
    numeric_matrix = [[0 for _ in range(len(matrix))] for _ in range(len(matrix))]

    for row in range(len(matrix)):
        for col in range(len(matrix)):
            if matrix[row][col] == "O":
                numeric_matrix[row][col] = HEALTHY_O_CELL
            elif matrix[row][col] == "o":
                numeric_matrix[row][col] = WEAKENED_O_CELL
            elif matrix[row][col] == "X":
                numeric_matrix[row][col] = HEALTHY_X_CELL
            elif matrix[row][col] == "x":
                numeric_matrix[row][col] = WEAKENED_X_CELL
            elif matrix[row][col] == ".":
                numeric_matrix[row][col] = DEAD_CELL
            else:
                raise Exception("Error")
            
    return numeric_matrix

# this function gets the total of the neighbors of a cell
def get_neighbor_total(matrix, row, column):
    neighbors_coordinates = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    neighbors_total = 0

    for neighbor_row, neighbor_column in neighbors_coordinates:
        neighbors_total += matrix[(row + neighbor_row) % len(matrix)][(column + neighbor_column) % len(matrix)]

    return neighbors_total

# this function processes a single row from the matrix
def process_matrix_row(matrix_data):
    matrix = matrix_data[0]   
    row_num = matrix_data[1]
    del(matrix_data)
    processed_row = []

    for column in range(len(matrix)):
        total = get_neighbor_total(matrix, row_num, column)
        new_cell = cell_rules(matrix, row_num, column, total)
        processed_row.append(new_cell)

    processed_row.append("\n")

    return processed_row

# this function applies the rules that each cell must follow
# and returns the resulting cell
def cell_rules(matrix, row, column, total):
    # conditions for cells
    if matrix[row][column] == HEALTHY_O_CELL:
        if is_fib(total):
            return DEAD_CELL
        elif total < 12:
            return WEAKENED_O_CELL
        else:
            return HEALTHY_O_CELL
    elif matrix[row][column] == HEALTHY_X_CELL:
        if is_prime(abs(total)):
            return DEAD_CELL
        elif total > -12:
            return WEAKENED_X_CELL
        else:
            return HEALTHY_X_CELL
    elif matrix[row][column] == WEAKENED_O_CELL:
        if total < 0:
            return DEAD_CELL
        elif total > 6:
            return HEALTHY_O_CELL
        else:
            return WEAKENED_O_CELL
    elif matrix[row][column] == WEAKENED_X_CELL:
        if total >= 1:
            return DEAD_CELL
        elif total < -6:
            return HEALTHY_X_CELL
        else:
            return WEAKENED_X_CELL
    elif matrix[row][column] == DEAD_CELL:
        if total > 0 and is_power_of_two(total):
            return WEAKENED_O_CELL
        elif total < 0 and is_power_of_two(abs(total)):
            return WEAKENED_X_CELL
        else:
            return DEAD_CELL
    else:
        raise Exception("Error")

# this function writes the final step of the matrix
# into a file reverting them back to their corresponding
# ASCII characters
def write_matrix_to_file(matrix):

    with open(output_file_name, "w") as outfile:
        for r in range(len(matrix)):
            for c in range(len(matrix) + 1):
                if matrix[r][c] == HEALTHY_O_CELL:
                    outfile.write("O")
                elif matrix[r][c] == HEALTHY_X_CELL:
                    outfile.write("X")
                elif matrix[r][c] == WEAKENED_O_CELL:
                    outfile.write("o")
                elif matrix[r][c] == WEAKENED_X_CELL:
                    outfile.write("x")
                elif matrix[r][c] == DEAD_CELL:
                    outfile.write(".")
                else:
                    outfile.write(matrix[r][c])

# this function check if this number is a power of two
def is_power_of_two(total):
    if total <= 0:
        return False
    while total % 2 == 0:
        total //= 2
    return total == 1

# this function checks if a number is a prime number
def is_prime(total):   
    if total <= 1:
        return False
    count = 0
    for i in range(1, total + 1):
        if total % i == 0:
            count += 1
    return count == 2

# this function checks if a number is a fibonacci number
def is_fib(total):
    if total == 0:
        return True
    elif total == 1:
        return True
    else:
        last2, last1 = 0, 1
        while last1 < total:
            last2, last1 = last1, last2 + last1
        return last1 == total
        
if __name__ == "__main__":
    main()