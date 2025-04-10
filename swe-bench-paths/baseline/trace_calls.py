import sys
from parse_patch import find_enclosing_function_and_class

class CallPathFinder:
    def __init__(self, target_end, white_list, exclusions = {'<', 'site-packages', 'miniconda3'}, n_indirect_calls = 5):
        self.target_end = target_end
        self.call_stack = []
        self.paths = []
        self.white_list = white_list
        self.exclusions = exclusions
        self.returned_call_stack = [] # returned call stack
        self.saved_indirect_calls = [] # for each found call path, have a list of indirect calls
        self.n_indirect_calls = n_indirect_calls

    def trace_function(self, frame, event, arg):
        """
        Gives call path because only tracks fns that have not
        returned yet.
        """
        assert self.target_end is not None
        func_name = frame.f_code.co_name
        # Build func name including file path, line number
        if 'self' in frame.f_locals:
            class_name = frame.f_locals['self'].__class__.__name__
            func_name = frame.f_code.co_filename + "::" + str(frame.f_lineno) + "::" + class_name + '.' + frame.f_code.co_name
        else:
            func_name = frame.f_code.co_filename + "::" + str(frame.f_lineno) + "::"  + frame.f_code.co_name

        # On call, add to call stack. Then, if we hit a call to target function,
        # save the current call path
        if event == 'call':
            if any(x in func_name for x in self.white_list) \
                and \
            not any(x in func_name for x in self.exclusions):
                self.call_stack.append(func_name)
                # If we are searching for a class function, then manually check to see if each
                # potential match has a class and what the class is called. Just checking for `self` is not
                # enough because not all class functions have a self parameter.
                if "." in self.target_end: 
                    if self.target_end.split(".")[1] in func_name:
                        _, class_name = find_enclosing_function_and_class(frame.f_code.co_filename, frame.f_lineno)
                        if f"{class_name}.{frame.f_code.co_name}" == self.target_end:
                            self.paths.append(self.call_stack[:])
                            # Store indirect potentially relevant calls
                            self.saved_indirect_calls.append(self.returned_call_stack[-self.n_indirect_calls:])
                else:
                    if self.target_end in func_name:
                        self.paths.append(self.call_stack[:])
                        self.saved_indirect_calls.append(self.returned_call_stack[-self.n_indirect_calls:])
                # txt = '{: <40} # {}, {}'.format(
                #         func_name, frame.f_code.co_filename, frame.f_lineno)
                # print(txt)

        # On returns, pop last from call stack. This means in call tree, 
        # if we find a call path in branch 1, it is still possible to find
        # another path in branch 2.
        elif event == 'return':
            if any(x in func_name for x in self.white_list) \
                and \
            not any(x in func_name for x in self.exclusions):
                if len(self.call_stack) > 0:
                    self.call_stack.pop()
                self.returned_call_stack.append(func_name)
        return self.trace_function
