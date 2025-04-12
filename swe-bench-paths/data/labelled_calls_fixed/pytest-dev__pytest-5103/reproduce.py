def is_even(number):
    return number % 2 == 0

def test_all_even():
    even_stevens = list(range(1, 100, 2))
    assert all(is_even(number) for number in even_stevens)

def test_all_even_list_comp():
    even_stevens = list(range(1, 100, 2))
    assert all([is_even(number) for number in even_stevens])

def test_any_even():
    odd_numbers = list(range(0, 100, 2))
    assert any(not is_even(number) for number in odd_numbers)

if __name__ == "__main__":
    try:
        test_all_even()
    except AssertionError as e:
        print("Generator expression test failed with:")
        print(e)
    
    try:
        test_all_even_list_comp()
    except AssertionError as e:
        print("\nList comprehension test failed with:")
        print(e)
    
    try:
        test_any_even()
    except AssertionError as e:
        print("\nAny test failed with:")
        print(e)
