class BaseA:
    def method_a(self):
        """Method from BaseA."""
        pass

class BaseB:
    def method_b(self):
        """Method from BaseB."""
        pass

class BaseC:
    def method_c(self):
        """Method from BaseC."""
        pass

class Derived(BaseA, BaseB, BaseC):
    def method_derived(self):
        """Method from Derived."""
        pass

# We want to document Derived class with methods from BaseA and BaseB,
# but not from BaseC. Currently, this is not possible with a single
# :inherited-members: directive.

if __name__ == "__main__":
    print("Current behavior:")
    print("- Can only specify one class with :inherited-members:")
    print("- Cannot selectively include/exclude inherited members from specific base classes")
    print("\nDesired behavior:")
    print("- Should be able to specify multiple classes with :inherited-members:")
    print("- Should be able to selectively include/exclude inherited members from specific base classes")
