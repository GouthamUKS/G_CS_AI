# Arrays and Hashing

- Array
An array is a collection of items of the same variable type that are stored at contigous memory locations.

# Array Element:
- Elements that are sorted in an array

# Array Index:
- Elements that are accessed by their indexes.



# Index Lookup 

# Existence lookup

# Frequency count

## Debugging Notes

### Array module shadowing

**Symptom**
- Importing `array` produced unexpected behavior or an import/module error.

**Reproduction**
- A workspace file was named `array.py`.
- Running a script containing `import array as arr` resolved the local file instead of Python's built-in `array` module.

**Root Cause**
- Python searched the current directory for `array.py` before the standard library.
- Python module names are therefore affected by nearby filenames.

**Fix**
- Renamed `array.py` to a descriptive, non-conflicting filename.

**Verification**
```python
import array as arr
print(arr.__file__)

Interview Lesson

Local modules can shadow standard-library modules.
Debug imports by checking module.__file__, and avoid creating files named after Python modules.


### Incorrect array type code

**Symptom**

- Creating the array raises `TypeError` or `OverflowError`.
- Floating-point values are rejected or behave unexpectedly.

**Reproduction**

```python
import array as arr

frame_rates = arr.array("i", [23.976, 24.00, 25.00, 29.98, 30.00])

### FIX
import array as arr

frame_rates = arr.array("d", [23.976, 24.00, 25.00, 29.98, 30.00])

print(frame_rates)
print(frame_rates.typecode)  # d
print(frame_rates.itemsize)

start_address + index * slot_size