import sys
from parse_patch import find_enclosing_function_and_class

class CallPathFinder:
    def __init__(self, target_end, white_list, exclusions = {'<', 'site-packages', 'miniconda3'}, n_indirect_calls = 3):
        self.target_end = target_end
        self.call_stack = []
        self.paths = []
        self.white_list = white_list
        self.exclusions = exclusions
        self.n_indirect_calls = n_indirect_calls

        # TODO: Have some sort of correlation between file level and success. But right now
        # since we do not know what that looks like, let's combine all level's relevant files.
        self.calls_by_level = {1: []}
        self.level = 1
        self.saved_indirect_calls = []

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
                            self.update_indirect_calls()
                else:
                    if self.target_end in func_name:
                        self.paths.append(self.call_stack[:])
                        self.update_indirect_calls()
                # txt = '{: <40} # {}, {}'.format(
                #         func_name, frame.f_code.co_filename, frame.f_lineno)
                # print(txt)

                # Add call to current level's stack
                self.calls_by_level[self.level].append(func_name)
                self.level += 1
                if self.level not in self.calls_by_level:
                    self.calls_by_level[self.level] = []
                else:
                    # New level should be empty since its a new context
                    assert len(self.calls_by_level[self.level]) == 0

        # On returns, pop last from call stack. This means in call tree, 
        # if we find a call path in branch 1, it is still possible to find
        # another path in branch 2.
        elif event == 'return':
            if any(x in func_name for x in self.white_list) \
                and \
            not any(x in func_name for x in self.exclusions):
                if len(self.call_stack) > 0:
                    self.call_stack.pop()
                # When leaving a context, clear out the level call stack
                self.calls_by_level[self.level] = []
                self.level -= 1
        return self.trace_function

    def update_indirect_calls(self):
        snapshot = set()
        for level in self.calls_by_level:
            snapshot.update(self.calls_by_level[level][-(1 + self.n_indirect_calls):-1])
        self.saved_indirect_calls.append(list(snapshot))