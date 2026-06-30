# NumPy Analyzer

## Description

This project implements a command-line-based NumPy Analyzer, designed to perform various data analysis operations on a user-defined 2D array (matrix). It leverages the `numpy` library for efficient numerical computations and provides a menu-driven interface for user interaction. The project is structured into two main Python files: `main.py` for the user interface and `data_analytics.py` for the core data analysis functionalities.

## Features

*   **Array Initialization**: Users can input the dimensions (rows and columns) and values for a 2D array.
*   **Array Display**: View the current state of the array.
*   **Shape Information**: Get the dimensions of the array.
*   **Statistical Operations**: Calculate sum, mean, median, standard deviation, variance, minimum, maximum, and percentiles of the array elements.
*   **Search Functionality**: Find the indices of specific values within the array.
*   **Sorting**: Sort the array elements in ascending or descending order.
*   **Filtering**: Filter elements greater than a specified value.
*   **Modular Design**: Separation of concerns between the user interface (`main.py`) and data analytics logic (`data_analytics.py`).

## How to Use

1.  **Prerequisites**: Ensure you have Python and the `numpy` library installed. If not, you can install `numpy` using pip:

    ```bash
    pip install numpy
    ```

2.  **Project Structure**: The project consists of two files: `main.py` and `data_analytics.py`. Ensure both files are in the same directory, or that `data_analytics.py` is accessible as a module (e.g., within a `Packages` directory if structured similarly to the previous example, though in this case, they are in the same directory).

    ```
    Analayzer (PR - 8)/
    ├── main.py
    └── data_analytics.py
    ```

3.  **Run the script**: Open a terminal or command prompt, navigate to the `Analayzer (PR - 8)` directory, and run `main.py` using Python:

    ```bash
    python main.py
    ```

4.  **Input Array**: The program will first prompt you to enter the number of rows and columns for your array, followed by the values for each row.

5.  **Menu Interaction**: After the array is initialized, a menu of operations will be displayed. Enter the number corresponding to your desired action and follow any subsequent prompts.

## Code Explanation

The project is divided into two Python files: `main.py` which handles user interaction and `data_analytics.py` which contains the `DataAnalytics` class with all the numerical computation logic.

### `data_analytics.py`

This file defines the `DataAnalytics` class, which wraps a NumPy array and provides methods for various analytical operations.

#### `class DataAnalytics:`

*   **`__init__(self, data)`**:
    *   **Purpose**: Initializes the `DataAnalytics` object with input data.
    *   **Parameters**:
        *   `data`: A list of lists (or similar structure) that can be converted into a NumPy array.
    *   **Mechanism**: Converts the input `data` into a `numpy.array` and stores it as `self.array`.

*   **`__validate_same_shape(self, other)`**:
    *   **Purpose**: A private helper method to check if two `DataAnalytics` objects (or their underlying NumPy arrays) have the same shape.
    *   **Parameters**:
        *   `other`: Another `DataAnalytics` object.
    *   **Returns**: `True` if shapes match, `False` otherwise.

*   **`display(self)`**:
    *   **Purpose**: Prints the NumPy array to the console.

*   **`shape(self)`**:
    *   **Purpose**: Returns the shape (dimensions) of the array.

*   **`index(self, *idx)`**:
    *   **Purpose**: Returns the element at the specified index.
    *   **Parameters**:
        *   `*idx`: Variable arguments representing the indices (e.g., `obj.index(0, 1)` for row 0, column 1).

*   **`slice(self, start, end)`**:
    *   **Purpose**: Returns a slice of the array.
    *   **Parameters**:
        *   `start`: Starting index for slicing.
        *   `end`: Ending index for slicing.

*   **`concatenate(self, other, axis=0)`**:
    *   **Purpose**: Concatenates this array with another `DataAnalytics` object's array along a specified axis.
    *   **Parameters**:
        *   `other`: Another `DataAnalytics` object.
        *   `axis`: The axis along which to concatenate (default is 0).

*   **`split(self, sections)`**:
    *   **Purpose**: Splits the array into multiple sub-arrays.
    *   **Parameters**:
        *   `sections`: The number of sections to split into.

*   **`add(self, other)`, `subtract(self, other)`, `multiply(self, other)`, `divide(self, other)`**:
    *   **Purpose**: Perform element-wise arithmetic operations with another `DataAnalytics` object's array.
    *   **Mechanism**: These methods first validate that both arrays have the same shape using `__validate_same_shape` before performing the operation.

*   **`dot_product(self, other)`**:
    *   **Purpose**: Computes the dot product of the current array with another `DataAnalytics` object's array.

*   **`matrix_multiply(self, other)`**:
    *   **Purpose**: Performs matrix multiplication with another `DataAnalytics` object's array.

*   **`search(self, value)`**:
    *   **Purpose**: Finds the indices where the array elements match the given `value`.
    *   **Returns**: A tuple of arrays, one for each dimension, containing the indices of the matching elements.

*   **`sort(self, descending=False)`**:
    *   **Purpose**: Sorts the array elements.
    *   **Parameters**:
        *   `descending` (bool): If `True`, sorts in descending order; otherwise, in ascending order (default).

*   **`filter_greater(self, value)`**:
    *   **Purpose**: Returns elements from the array that are greater than the specified `value`.

*   **`filter_less(self, value)`**:
    *   **Purpose**: Returns elements from the array that are less than the specified `value`.

*   **`sum(self)`, `mean(self)`, `median(self)`, `std(self)`, `variance(self)`**:
    *   **Purpose**: Calculate the sum, mean, median, standard deviation, and variance of the array elements, respectively.

*   **`minimum(self)`, `maximum(self)`**:
    *   **Purpose**: Return the minimum and maximum values in the array.

*   **`percentile(self, p)`**:
    *   **Purpose**: Calculates the `p`-th percentile of the array elements.
    *   **Parameters**:
        *   `p` (int): The percentile to compute (0-100).

*   **`correlation(self, other)`**:
    *   **Purpose**: Calculates the Pearson correlation coefficient between the flattened versions of two arrays.
    *   **Parameters**:
        *   `other`: Another `DataAnalytics` object.

*   **`zeros(cls, shape)`**:
    *   **Purpose**: A class method to create a new `DataAnalytics` object initialized with a NumPy array of zeros of the given `shape`.

*   **`about()`**:
    *   **Purpose**: A static method to print a simple informational message about the analyzer.

### `main.py`

This file serves as the entry point for the application, handling user input, menu display, and orchestrating calls to the `DataAnalytics` class.

#### Program Flow

1.  **Initialization**: The script starts by printing a welcome message.
2.  **Array Input**: It prompts the user to enter the number of rows and columns for the 2D array. Then, for each row, it asks for space-separated integer values.
3.  **`DataAnalytics` Object Creation**: An instance of `DataAnalytics` is created with the user-provided data.
4.  **Main Menu Loop**: The program enters an infinite loop, displaying a menu of 14 options:
    *   Display Array
    *   Shape
    *   Sum
    *   Mean
    *   Median
    *   Standard Deviation
    *   Variance
    *   Minimum
    *   Maximum
    *   Percentile
    *   Search
    *   Sort
    *   Filter > Value
    *   Exit
5.  **User Choice Handling**: Based on the user's integer input, the corresponding method of the `DataAnalytics` object is called. For operations requiring additional input (e.g., percentile, search, sort, filter), the script prompts the user accordingly.
6.  **Exit**: The loop breaks and the program ends when the user chooses option `14`.

## Dependencies

*   **`numpy`**: This project heavily relies on the `numpy` library for all its numerical and array manipulation capabilities. It must be installed in your Python environment.

