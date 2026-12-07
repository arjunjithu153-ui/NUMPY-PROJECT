import numpy as np


# Function to read a matrix from the user
def read_matrix(name):
    r = int(input(f"Rows of {name}: "))
    c = int(input(f"Columns of {name}: "))

    print(f"Enter {name} row by row (space separated):")

    rows = []
    for i in range(r):
        row = list(map(float, input().split()))
        rows.append(row)

    M = np.array(rows)

    if M.shape != (r, c):
        raise ValueError("Wrong number of values entered.")

    return M


# Check whether the matrix is square
def check_square(A):
    if A.shape[0] != A.shape[1]:
        raise ValueError("Matrix must be square.")


def main():

    menu = """
========== MATRIX TOOLKIT ==========
1. Matrix Addition
2. Matrix Multiplication
3. Matrix Transpose
4. Matrix Determinant
5. Matrix Inverse
6. Matrix Rank
7. Matrix Eigenvalues
8. Solve Ax = b
9. Exit
===================================
"""

    while True:

        print(menu)
        choice = input("Enter your choice: ")

        if choice == "0":
            print("Thank You!")
            break

        try:

            # Matrix Addition
            if choice == "1":
                A = read_matrix("A")
                B = read_matrix("B")

                print("\nResult:")
                print(A + B)

            # Matrix Multiplication
            elif choice == "2":
                A = read_matrix("A")
                B = read_matrix("B")

                print("\nResult:")
                print(A @ B)

            # Transpose
            elif choice == "3":
                A = read_matrix("A")

                print("\nTranspose:")
                print(A.T)

            # Determinant
            elif choice == "4":
                A = read_matrix("A")
                check_square(A)

                print("\nDeterminant =", round(np.linalg.det(A), 4))

            # Inverse
            elif choice == "5":
                A = read_matrix("A")
                check_square(A)

                if np.isclose(np.linalg.det(A), 0):
                    print("Singular Matrix - Inverse does not exist.")
                else:
                    print("\nInverse:")
                    print(np.round(np.linalg.inv(A), 4))

            # Rank
            elif choice == "6":
                A = read_matrix("A")

                print("\nRank =", np.linalg.matrix_rank(A))

            # Eigenvalues
            elif choice == "7":
                A = read_matrix("A")
                check_square(A)

                print("\nEigenvalues:")
                print(np.linalg.eigvals(A))

            # Solve Linear Equation
            elif choice == "8":
                A = read_matrix("A")
                check_square(A)

                b = np.array(
                    list(
                        map(
                            float,
                            input("Enter vector b (space separated): ").split()
                        )
                    )
                )

                x = np.linalg.solve(A, b)

                print("\nSolution x =")
                print(x)

            else:
                print("Invalid Choice!")

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
    
        