import json
import sys
from trace_calls import CallPathFinder
finder = CallPathFinder(target_end='check', white_list='sympy')
sys.settrace(finder.trace_function)
err = None
try:
    #!/usr/bin/env python
    from __future__ import print_function
    
    from sympy.utilities.iterables import uniq
    
    def multiset(seq):
        """Return a dictionary with keys being the elements of the sequence
    and values being the number of times the element appears in the sequence."""
        result = {}
        for i in seq:
            result[i] = result.get(i, 0) + 1
        return result
    
    def test_dict_modification():
        """Test that modifying a dictionary during iteration raises an error"""
        print("Testing dictionary modification during iteration:")
        try:
            ms = multiset('THISTLE')
            print(f"multiset('THISTLE') = {ms}")
            for i in ms:
                ms.pop(i)
                print(f"Popped {i}")
        except RuntimeError as e:
            print(f"Got expected error: {e}")
    
    def test_uniq_list_modification():
        """Test that modifying a list during uniq iteration"""
        print("\nTesting list modification during uniq iteration:")
        f = list('THISTLE')
        print(f"Original list: {f}")
        print("Iterating with uniq and removing items from the list:")
        for i in uniq(f):
            f.remove(i)
            print(f"Removed {i}, list is now {f}")
    
    if __name__ == "__main__":
        test_dict_modification()
        test_uniq_list_modification()
except Exception as ex:
    err = ex
    print(ex)
sys.settrace(None)
results = {'paths': finder.paths, 'indirect_fns': finder.saved_indirect_calls, 'error': str(err)}
results['fn'] = 'check'
f = open('results.jsonl', 'a')
f.write(json.dumps(results) + '\n')
f.close()