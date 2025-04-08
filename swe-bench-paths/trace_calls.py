import sys

class CallPathFinder:
    def __init__(self, target_end, white_list, exclusions = {'<', 'site-packages'}):
        self.target_end = target_end
        self.call_stack = []
        self.paths = []
        self.white_list = white_list
        self.exclusions = exclusions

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
                if self.target_end in func_name:
                    self.paths.append(self.call_stack[:])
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
        return self.trace_function
