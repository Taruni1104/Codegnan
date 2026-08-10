#marks report:

a = int(input("Enter no of students: "))
b = input("Enter student name and marks out of 100 (e.g., Name:Marks,Name:Marks): ")
c = {k: int(v) for k, v in (i.split(":") for i in b.split(","))} 

total_marks = sum(c.values())
avg_percentage = total_marks / a  

print("\nMarks report of students:")
print(f"Total no. of students: {a}")
print(f"Highest marks: {max(c.values())}")
print(f"Lowest marks: {min(c.values())}")
print(f"Total marks of all students: {total_marks}")
print(f"Average marks percentage of students: {avg_percentage:.2f}%")


'''This single line uses **dictionary comprehension** along with a couple of string operations to convert your raw input text into a clean Python dictionary.

Here is the exact line:

python:
c = {k: int(v) for k, v in (i.split(":") for i in b.split(","))}


### Step-by-Step Breakdown

To understand how it works, let’s trace it using an example input for variable `b`:

$$\text{b} = \text{"Alice:85,Bob:92,Charlie:78"}$$

#### 1. Splitting the Input into Individual Entries (`b.split(",")`)

* **What it does:** `.split(",")` looks for commas in string `b` and splits it into a list of strings.
* **Result:**
```python
['Alice:85', 'Bob:92', 'Charlie:78']


#### 2. Splitting Key-Value Pairs (`i.split(":")`)

* **What it does:** The generator expression `(i.split(":") for i in ...)` loops through each item `i` in the list above and splits it at the colon (`:`).
* **Result for each item:**
* `'Alice:85'` $\rightarrow$ `['Alice', '85']`
* `'Bob:92'` $\rightarrow$ `['Bob', '92']`
* `'Charlie:78'` $\rightarrow$ `['Charlie', '78']`

#### 3. Unpacking and Type Conversion (`for k, v in ...`)

* **What it does:** The outer loop unpacks each pair of elements into two variables:
* `k` (key): representing the student's name (e.g., `'Alice'`).
* `v` (value): representing the mark as a string (e.g., `'85'`).

***Conversion:** `int(v)` converts the string `'85'` into an integer `85` so you can perform mathematical operations like `sum()`, `max()`, and `min()`.

#### 4. Building the Dictionary (`{k: int(v) ...}`)

* **What it does:** Python assigns each key-value pair into the final dictionary `c`.
* **Final Result (`c`):**
```python
{'Alice': 85, 'Bob': 92, 'Charlie': 78}


### Equivalent Longform Code

If you were to write this out using a standard `for` loop, it would look like this:

python:
c = {}
for item in b.split(","):
    key, value = item.split(":")
    c[key] = int(value)
The dictionary comprehension compresses this entire block into a single readable line.'''
