import pytest
from recursion import (
    sum_of_digits, reverse_string, is_prime, binary_representation,
    min_element, string_length, intersection, is_sorted, power_set,
    first_occurrence, climb_stairs, max_path_sum, is_balanced,
    flatten_dict, combinations
)

# 1. Sum of Digits
def test_sum_of_digits_zero():
    assert sum_of_digits(0) == 0

def test_sum_of_digits_positive():
    assert sum_of_digits(123) == 6

def test_sum_of_digits_negative():
    assert sum_of_digits(-123) == 6

# 2. Reverse String
def test_reverse_string_empty():
    assert reverse_string("") == ""

def test_reverse_string_single():
    assert reverse_string("a") == "a"

def test_reverse_string_multiple():
    assert reverse_string("hello") == "olleh"

# # 3. Is Prime
# def test_is_prime_zero():
#     assert is_prime(0) == False

# def test_is_prime_prime():
#     assert is_prime(7) == True

# def test_is_prime_not_prime():
#     assert is_prime(4) == False

# # 4. Binary Representation
# def test_binary_representation_zero():
#     assert binary_representation(0) == "0"

# def test_binary_representation_positive():
#     assert binary_representation(5) == "101"

# # 5. Min Element
# def test_min_element_single():
#     assert min_element([5]) == 5

# def test_min_element_multiple():
#     assert min_element([5, 2, 8, 1]) == 1

# def test_min_element_empty():
#     with pytest.raises(ValueError):
#         min_element([])

# # 6. String Length
# def test_string_length_empty():
#     assert string_length("") == 0

# def test_string_length_single():
#     assert string_length("a") == 1

# def test_string_length_multiple():
#     assert string_length("hello") == 5

# # 7. Intersection
# def test_intersection_empty():
#     assert intersection([], [1, 2, 3]) == []

# def test_intersection_single():
#     assert intersection([1], [1]) == [1]

# def test_intersection_multiple():
#     assert intersection([1, 2, 3], [2, 3, 4]) == [2, 3]

# # 8. Is Sorted
# def test_is_sorted_empty():
#     assert is_sorted([]) == True

# def test_is_sorted_single():
#     assert is_sorted([1]) == True

# def test_is_sorted_sorted():
#     assert is_sorted([1, 2, 3]) == True

# def test_is_sorted_unsorted():
#     assert is_sorted([3, 2, 1]) == False

# # 9. Power Set
# def test_power_set_empty():
#     assert power_set([]) == [[]]

# def test_power_set_single():
#     assert power_set([1]) == [[], [1]]

# def test_power_set_multiple():
#     assert power_set([1, 2]) == [[], [1], [2], [1, 2]]

# # 10. First Occurrence
# def test_first_occurrence_empty():
#     assert first_occurrence([], 1) == -1

# def test_first_occurrence_single():
#     assert first_occurrence([1], 1) == 0

# def test_first_occurrence_multiple():
#     assert first_occurrence([1, 2, 3, 2], 2) == 1

# # 11. Climb Stairs
# def test_climb_stairs_zero():
#     assert climb_stairs(0) == 1

# def test_climb_stairs_positive():
#     assert climb_stairs(4) == 5

# # 12. Max Path Sum
# def test_max_path_sum_empty():
#     assert max_path_sum(None) == 0

# def test_max_path_sum_single():
#     # assuming Node class with value, left, right attributes
#     node = Node(5)
#     assert max_path_sum(node) == 5

# # 13. Is Balanced
# def test_is_balanced_empty():
#     assert is_balanced(None) == True

# def test_is_balanced_single():
#     node = Node(5)
#     assert is_balanced(node) == True

# # 14. Flatten Dict
# def test_flatten_dict_empty():
#     assert flatten_dict({}) == {}

# def test_flatten_dict_single():
#     assert flatten_dict({"a": 1}) == {"a": 1}

# def test_flatten_dict_nested():
#     assert flatten_dict({"a": {"b": 1}}) == {"a.b": 1}

# # 15. Combinations
# def test_combinations_empty():
#     assert combinations([]) == [[]]

# def test_combinations_single():
#     assert combinations([1]) == [[], [1]]

# def test_combinations_multiple():
#     assert combinations([1, 2]) == [[], [1], [2], [1, 2]]

# # Additional tests...
# def test_sum_of_digits_float():
#     with pytest.raises(TypeError):
#         sum_of_digits(1.2)

# def test_reverse_string_non_string():
#     with pytest.raises(TypeError):
#         reverse_string(123)

# def test_is_prime_negative():
#     assert is_prime(-5) == False

# def test_binary_representation_negative():
#     with pytest.raises(ValueError):
#         binary_representation(-5)

# def test_min_element_non_list():
#     with pytest.raises(TypeError):
#         min_element("hello")

# def test_string_length_non_string():
#     with pytest.raises(TypeError):
#         string_length(123)

# def test_intersection_non_list():
#     with pytest.raises(TypeError):
#         intersection("hello", [1, 2])

# def test_is_sorted_non_list():
#     with pytest.raises(TypeError):
#         is_sorted("hello")

# def test_power_set_non_list():
#     with pytest.raises(TypeError):
#         power_set("hello")

# def test_first_occurrence_non_list():
#     with pytest.raises(TypeError):
#         first_occurrence("hello", 1)

# def test_climb_stairs_negative():
#     with pytest.raises(ValueError):
#         climb_stairs(-1)

# def test_max_path_sum_non_node():
#     with pytest.raises(TypeError):
#         max_path_sum("hello")

# def test_is_balanced_non_node():
#     with pytest.raises(TypeError):
#         is_balanced("hello")

# def test_flatten_dict_non_dict():
#     with pytest.raises(TypeError):
#         flatten_dict("hello")

# def test_combinations_non_list():
#     with pytest.raises(TypeError):
#         combinations("hello")

# def test_combinations_duplicates():
#     assert combinations([1, 1, 2]) == [[], [1], [1, 1], [1, 1, 2], [1, 2], [2]]