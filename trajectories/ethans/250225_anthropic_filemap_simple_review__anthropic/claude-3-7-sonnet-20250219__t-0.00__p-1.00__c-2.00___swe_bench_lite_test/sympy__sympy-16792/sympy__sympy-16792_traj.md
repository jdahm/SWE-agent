# TRAJECTORY ANALYSIS

## Instance ID: sympy__sympy-16792

## Problem Statement
```
autowrap with cython backend fails when array arguments do not appear in wrapped expr
When using the cython backend for autowrap, it appears that the code is not correctly generated when the function in question has array arguments that do not appear in the final expression. A minimal counterexample is:

```python
from sympy.utilities.autowrap import autowrap
from sympy import MatrixSymbol
import numpy as np

x = MatrixSymbol('x', 2, 1)
expr = 1.0
f = autowrap(expr, args=(x,), backend='cython')

f(np.array([[1.0, 2.0]]))
```

This should of course return `1.0` but instead fails with:
```python
TypeError: only size-1 arrays can be converted to Python scalars
```

A little inspection reveals that this is because the corresponding C function is generated with an incorrect signature:

```C
double autofunc(double x) {

   double autofunc_result;
   autofunc_result = 1.0;
   return autofunc_result;

}
```

(`x` should be `double *`, not `double` in this case)

I've found that this error won't occur so long as `expr` depends at least in part on each argument. For example this slight modification of the above counterexample works perfectly:

```python
from sympy.utilities.autowrap import autowrap
from sympy import MatrixSymbol
import numpy as np

x = MatrixSymbol('x', 2, 1)
# now output depends on x
expr = x[0,0]
f = autowrap(expr, args=(x,), backend='cython')

# returns 1.0 as expected, without failure
f(np.array([[1.0, 2.0]]))
```

This may seem like a silly issue ("why even have `x` as an argument if it doesn't appear in the expression you're trying to evaluate?"). But of course in interfacing with external libraries (e.g. for numerical integration), one often needs functions to have a pre-defined signature regardless of whether a given argument contributes to the output.

I think I've identified the problem in `codegen` and will suggest a PR shortly.

```

## STEP 1

### RESPONSE
```
I'll help you implement the necessary changes to fix the issue described in the PR description. Let's follow the steps you outlined.

## Step 1: Find and read relevant code

First, let's explore the repository structure to locate the relevant files related to autowrap and the Cython backend.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -E "autowrap|codegen" | sort
```

### OBSERVATION
```
/testbed/examples/advanced/autowrap_integrators.py
/testbed/examples/advanced/autowrap_ufuncify.py
/testbed/sympy/codegen/__init__.py
/testbed/sympy/codegen/algorithms.py
/testbed/sympy/codegen/approximations.py
/testbed/sympy/codegen/array_utils.py
/testbed/sympy/codegen/ast.py
/testbed/sympy/codegen/cfunctions.py
/testbed/sympy/codegen/cnodes.py
/testbed/sympy/codegen/cutils.py
/testbed/sympy/codegen/cxxnodes.py
/testbed/sympy/codegen/fnodes.py
/testbed/sympy/codegen/futils.py
/testbed/sympy/codegen/pyutils.py
/testbed/sympy/codegen/rewriting.py
/testbed/sympy/codegen/tests/__init__.py
/testbed/sympy/codegen/tests/test_algorithms.py
/testbed/sympy/codegen/tests/test_applications.py
/testbed/sympy/codegen/tests/test_approximations.py
/testbed/sympy/codegen/tests/test_array_utils.py
/testbed/sympy/codegen/tests/test_ast.py
/testbed/sympy/codegen/tests/test_cfunctions.py
/testbed/sympy/codegen/tests/test_cnodes.py
/testbed/sympy/codegen/tests/test_cxxnodes.py
/testbed/sympy/codegen/tests/test_fnodes.py
/testbed/sympy/codegen/tests/test_rewriting.py
/testbed/sympy/external/tests/test_autowrap.py
/testbed/sympy/external/tests/test_codegen.py
/testbed/sympy/utilities/autowrap.py
/testbed/sympy/utilities/codegen.py
/testbed/sympy/utilities/tests/test_autowrap.py
/testbed/sympy/utilities/tests/test_codegen.py
/testbed/sympy/utilities/tests/test_codegen_julia.py
/testbed/sympy/utilities/tests/test_codegen_octave.py
/testbed/sympy/utilities/tests/test_codegen_rust.py
```

---

## STEP 2

### RESPONSE
```
Let's first look at the autowrap module since that's where the issue is reported:
```

### ACTION
```
str_replace_editor view /testbed/sympy/utilities/autowrap.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 """Module for compiling codegen output, and wrap the binary for use in
     2 python.
     3 
     4 .. note:: To use the autowrap module it must first be imported
     5 
     6    >>> from sympy.utilities.autowrap import autowrap
     7 
     8 This module provides a common interface for different external backends, such
     9 as f2py, fwrap, Cython, SWIG(?) etc. (Currently only f2py and Cython are
    10 implemented) The goal is to provide access to compiled binaries of acceptable
    11 performance with a one-button user interface, i.e.
    12 
    13     >>> from sympy.abc import x,y
    14     >>> expr = ((x - y)**(25)).expand()
    15     >>> binary_callable = autowrap(expr)
    16     >>> binary_callable(1, 2)
    17     -1.0
    18 
    19 The callable returned from autowrap() is a binary python function, not a
    20 SymPy object.  If it is desired to use the compiled function in symbolic
    21 expressions, it is better to use binary_function() which returns a SymPy
    22 Function object.  The binary callable is attached as the _imp_ attribute and
    23 invoked when a numerical evaluation is requested with evalf(), or with
    24 lambdify().
    25 
    26     >>> from sympy.utilities.autowrap import binary_function
    27     >>> f = binary_function('f', expr)
    28     >>> 2*f(x, y) + y
    29     y + 2*f(x, y)
    30     >>> (2*f(x, y) + y).evalf(2, subs={x: 1, y:2})
    31     0.e-110
    32 
    33 The idea is that a SymPy user will primarily be interested in working with
    34 mathematical expressions, and should not have to learn details about wrapping
    35 tools in order to evaluate expressions numerically, even if they are
    36 computationally expensive.
    37 
    38 When is this useful?
    39 
    40     1) For computations on large arrays, Python iterations may be too slow,
    41        and depending on the mathematical expression, it may be difficult to
    42        exploit the advanced index operations provided by NumPy.
    43 
    44     2) For *really* long expressions that will be called repeatedly, the
    45        compiled binary should be significantly faster than SymPy's .evalf()
    46 
    47     3) If you are generating code with the codegen utility in order to use
    48        it in another project, the automatic python wrappers let you test the
    49        binaries immediately from within SymPy.
    50 
    51     4) To create customized ufuncs for use with numpy arrays.
    52        See *ufuncify*.
    53 
    54 When is this module NOT the best approach?
    55 
    56     1) If you are really concerned about speed or memory optimizations,
    57        you will probably get better results by working directly with the
    58        wrapper tools and the low level code.  However, the files generated
    59        by this utility may provide a useful starting point and reference
    60        code. Temporary files will be left intact if you supply the keyword
    61        tempdir="path/to/files/".
    62 
    63     2) If the array computation can be handled easily by numpy, and you
    64        don't need the binaries for another project.
    65 
    66 """
    67 
    68 from __future__ import print_function, division
    69 
    70 import sys
    71 import os
    72 import shutil
    73 import tempfile
    74 from subprocess import STDOUT, CalledProcessError, check_output
    75 from string import Template
    76 from warnings import warn
    77 
    78 from sympy.core.cache import cacheit
    79 from sympy.core.compatibility import range, iterable
    80 from sympy.core.function import Lambda
    81 from sympy.core.relational import Eq
    82 from sympy.core.symbol import Dummy, Symbol
    83 from sympy.tensor.indexed import Idx, IndexedBase
    84 from sympy.utilities.codegen import (make_routine, get_code_generator,
    85                                      OutputArgument, InOutArgument,
    86                                      InputArgument, CodeGenArgumentListError,
    87                                      Result, ResultBase, C99CodeGen)
    88 from sympy.utilities.lambdify import implemented_function
    89 from sympy.utilities.decorator import doctest_depends_on
    90 
    91 _doctest_depends_on = {'exe': ('f2py', 'gfortran', 'gcc'),
    92                        'modules': ('numpy',)}
    93 
    94 
    95 class CodeWrapError(Exception):
    96     pass
    97 
    98 
    99 class CodeWrapper(object):
   100     """Base Class for code wrappers"""
   101     _filename = "wrapped_code"
   102     _module_basename = "wrapper_module"
   103     _module_counter = 0
   104 
   105     @property
   106     def filename(self):
   107         return "%s_%s" % (self._filename, CodeWrapper._module_counter)
   108 
   109     @property
   110     def module_name(self):
   111         return "%s_%s" % (self._module_basename, CodeWrapper._module_counter)
   112 
   113     def __init__(self, generator, filepath=None, flags=[], verbose=False):
   114 ... eliding lines 114-120 ...
   121 
   122     @property
   123     def include_header(self):
   124         return bool(self.filepath)
   125 
   126     @property
   127     def include_empty(self):
   128         return bool(self.filepath)
   129 
   130     def _generate_code(self, main_routine, routines):
   131         routines.append(main_routine)
   132         self.generator.write(
   133             routines, self.filename, True, self.include_header,
   134             self.include_empty)
   135 
   136     def wrap_code(self, routine, helpers=None):
   137 ... eliding lines 137-163 ...
   164 
   165     def _process_files(self, routine):
   166 ... eliding lines 166-175 ...
   176 
   177 
   178 class DummyWrapper(CodeWrapper):
   179     """Class used for testing independent of backends """
   180 
   181     template = """# dummy module for testing of SymPy
   182 def %(name)s():
   183     return "%(expr)s"
   184 %(name)s.args = "%(args)s"
   185 %(name)s.returns = "%(retvals)s"
   186 """
   187 
   188     def _prepare_files(self, routine):
   189         return
   190 
   191     def _generate_code(self, routine, helpers):
   192 ... eliding lines 192-210 ...
   211 
   212     def _process_files(self, routine):
   213         return
   214 
   215     @classmethod
   216     def _get_wrapped_function(cls, mod, name):
   217         return getattr(mod, name)
   218 
   219 
   220 class CythonCodeWrapper(CodeWrapper):
   221     """Wrapper that uses Cython"""
   222 
   223     setup_template = """\
   224 try:
   225     from setuptools import setup
   226     from setuptools import Extension
   227 except ImportError:
   228     from distutils.core import setup
   229     from distutils.extension import Extension
   230 from Cython.Build import cythonize
   231 cy_opts = {cythonize_options}
   232 {np_import}
   233 ext_mods = [Extension(
   234     {ext_args},
   235     include_dirs={include_dirs},
   236     library_dirs={library_dirs},
   237     libraries={libraries},
   238     extra_compile_args={extra_compile_args},
   239     extra_link_args={extra_link_args}
   240 )]
   241 setup(ext_modules=cythonize(ext_mods, **cy_opts))
   242 """
   243 
   244     pyx_imports = (
   245         "import numpy as np\n"
   246         "cimport numpy as np\n\n")
   247 
   248     pyx_header = (
   249         "cdef extern from '{header_file}.h':\n"
   250         "    {prototype}\n\n")
   251 
   252     pyx_func = (
   253         "def {name}_c({arg_string}):\n"
   254         "\n"
   255         "{declarations}"
   256         "{body}")
   257 
   258     std_compile_flag = '-std=c99'
   259 
   260     def __init__(self, *args, **kwargs):
   261 ... eliding lines 261-303 ...
   304 
   305     @property
   306     def command(self):
   307         command = [sys.executable, "setup.py", "build_ext", "--inplace"]
   308         return command
   309 
   310     def _prepare_files(self, routine, build_dir=os.curdir):
   311         # NOTE : build_dir is used for testing purposes.
   312 ... eliding lines 312-339 ...
   340 
   341     @classmethod
   342     def _get_wrapped_function(cls, mod, name):
   343         return getattr(mod, name + '_c')
   344 
   345     def dump_pyx(self, routines, f, prefix):
   346 ... eliding lines 346-407 ...
   408 
   409     def _partition_args(self, args):
   410 ... eliding lines 410-437 ...
   438 
   439     def _prototype_arg(self, arg):
   440 ... eliding lines 440-450 ...
   451 
   452     def _declare_arg(self, arg):
   453 ... eliding lines 453-458 ...
   459 
   460     def _call_arg(self, arg):
   461 ... eliding lines 461-467 ...
   468 
   469     def _string_var(self, var):
   470         printer = self.generator.printer.doprint
   471         return printer(var)
   472 
   473 
   474 class F2PyCodeWrapper(CodeWrapper):
   475     """Wrapper that uses f2py"""
   476 
   477     def __init__(self, *args, **kwargs):
   478 
   479 ... eliding lines 479-489 ...
   490 
   491     @property
   492     def command(self):
   493         filename = self.filename + '.' + self.generator.code_extension
   494         args = ['-c', '-m', self.module_name, filename]
   495         command = [sys.executable, "-c", "import numpy.f2py as f2py2e;f2py2e.main()"]+args
   496         return command
   497 
   498     def _prepare_files(self, routine):
   499         pass
   500 
   501     @classmethod
   502     def _get_wrapped_function(cls, mod, name):
   503         return getattr(mod, name)
   504 
   505 
   506 # Here we define a lookup of backends -> tuples of languages. For now, each
   507 # tuple is of length 1, but if a backend supports more than one language,
   508 # the most preferable language is listed first.
   509 _lang_lookup = {'CYTHON': ('C99', 'C89', 'C'),
   510                 'F2PY': ('F95',),
   511                 'NUMPY': ('C99', 'C89', 'C'),
   512                 'DUMMY': ('F95',)}     # Dummy here just for testing
   513 
   514 
   515 def _infer_language(backend):
   516     """For a given backend, return the top choice of language"""
   517     langs = _lang_lookup.get(backend.upper(), False)
   518     if not langs:
   519         raise ValueError("Unrecognized backend: " + backend)
   520     return langs[0]
   521 
   522 
   523 def _validate_backend_language(backend, language):
   524 ... eliding lines 524-530 ...
   531 
   532 
   533 @cacheit
   534 @doctest_depends_on(exe=('f2py', 'gfortran'), modules=('numpy',))
   535 def autowrap(expr, language=None, backend='f2py', tempdir=None, args=None,
   536              flags=None, verbose=False, helpers=None, code_gen=None, **kwargs):
   537 ... eliding lines 537-648 ...
   649 
   650 
   651 @doctest_depends_on(exe=('f2py', 'gfortran'), modules=('numpy',))
   652 def binary_function(symfunc, expr, **kwargs):
   653 ... eliding lines 653-685 ...
   686 
   687 #################################################################
   688 #                           UFUNCIFY                            #
   689 #################################################################
   690 
   691 _ufunc_top = Template("""\
   692 #include "Python.h"
   693 #include "math.h"
   694 #include "numpy/ndarraytypes.h"
   695 #include "numpy/ufuncobject.h"
   696 #include "numpy/halffloat.h"
   697 #include ${include_file}
   698 
   699 static PyMethodDef ${module}Methods[] = {
   700         {NULL, NULL, 0, NULL}
   701 };""")
   702 
   703 _ufunc_outcalls = Template("*((double *)out${outnum}) = ${funcname}(${call_args});")
   704 
   705 _ufunc_body = Template("""\
   706 static void ${funcname}_ufunc(char **args, npy_intp *dimensions, npy_intp* steps, void* data)
   707 {
   708     npy_intp i;
   709     npy_intp n = dimensions[0];
   710     ${declare_args}
   711     ${declare_steps}
   712     for (i = 0; i < n; i++) {
   713         ${outcalls}
   714         ${step_increments}
   715     }
   716 }
   717 PyUFuncGenericFunction ${funcname}_funcs[1] = {&${funcname}_ufunc};
   718 static char ${funcname}_types[${n_types}] = ${types}
   719 static void *${funcname}_data[1] = {NULL};""")
   720 
   721 _ufunc_bottom = Template("""\
   722 #if PY_VERSION_HEX >= 0x03000000
   723 static struct PyModuleDef moduledef = {
   724     PyModuleDef_HEAD_INIT,
   725     "${module}",
   726     NULL,
   727     -1,
   728     ${module}Methods,
   729     NULL,
   730     NULL,
   731     NULL,
   732     NULL
   733 };
   734 
   735 PyMODINIT_FUNC PyInit_${module}(void)
   736 {
   737     PyObject *m, *d;
   738     ${function_creation}
   739     m = PyModule_Create(&moduledef);
   740     if (!m) {
   741         return NULL;
   742     }
   743     import_array();
   744     import_umath();
   745     d = PyModule_GetDict(m);
   746     ${ufunc_init}
   747     return m;
   748 }
   749 #else
   750 PyMODINIT_FUNC init${module}(void)
   751 {
   752     PyObject *m, *d;
   753     ${function_creation}
   754     m = Py_InitModule("${module}", ${module}Methods);
   755     if (m == NULL) {
   756         return;
   757     }
   758     import_array();
   759     import_umath();
   760     d = PyModule_GetDict(m);
   761     ${ufunc_init}
   762 }
   763 #endif\
   764 """)
   765 
   766 _ufunc_init_form = Template("""\
   767 ufunc${ind} = PyUFunc_FromFuncAndData(${funcname}_funcs, ${funcname}_data, ${funcname}_types, 1, ${n_in}, ${n_out},
   768             PyUFunc_None, "${module}", ${docstring}, 0);
   769     PyDict_SetItemString(d, "${funcname}", ufunc${ind});
   770     Py_DECREF(ufunc${ind});""")
   771 
   772 _ufunc_setup = Template("""\
   773 def configuration(parent_package='', top_path=None):
   774     import numpy
   775     from numpy.distutils.misc_util import Configuration
   776 
   777     config = Configuration('',
   778                            parent_package,
   779                            top_path)
   780     config.add_extension('${module}', sources=['${module}.c', '${filename}.c'])
   781 
   782     return config
   783 
   784 if __name__ == "__main__":
   785     from numpy.distutils.core import setup
   786     setup(configuration=configuration)""")
   787 
   788 
   789 class UfuncifyCodeWrapper(CodeWrapper):
   790     """Wrapper for Ufuncify"""
   791 
   792     def __init__(self, *args, **kwargs):
   793 
   794 ... eliding lines 794-804 ...
   805 
   806     @property
   807     def command(self):
   808         command = [sys.executable, "setup.py", "build_ext", "--inplace"]
   809         return command
   810 
   811     def wrap_code(self, routines, helpers=None):
   812         # This routine overrides CodeWrapper because we can't assume funcname == routines[0].name
   813         # Therefore we have to break the CodeWrapper private API.
   814         # There isn't an obvious way to extend multi-expr support to
   815         # the other autowrap backends, so we limit this change to ufuncify.
   816 ... eliding lines 816-842 ...
   843 
   844     def _generate_code(self, main_routines, helper_routines):
   845         all_routines = main_routines + helper_routines
   846         self.generator.write(
   847             all_routines, self.filename, True, self.include_header,
   848             self.include_empty)
   849 
   850     def _prepare_files(self, routines, funcname):
   851 
   852         # C
   853 ... eliding lines 853-859 ...
   860 
   861     @classmethod
   862     def _get_wrapped_function(cls, mod, name):
   863         return getattr(mod, name)
   864 
   865     def dump_setup(self, f):
   866         setup = _ufunc_setup.substitute(module=self.module_name,
   867                                         filename=self.filename)
   868         f.write(setup)
   869 
   870     def dump_c(self, routines, f, prefix, funcname=None):
   871 ... eliding lines 871-968 ...
   969 
   970     def _partition_args(self, args):
   971 ... eliding lines 971-981 ...
   982 
   983 
   984 @cacheit<response clipped><NOTE>To save on context only part of this file has been shown to you. You should retry this tool after you have searched inside the file with `grep -n` in order to find the line numbers of what you are looking for.</NOTE>
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 3

### RESPONSE
```
Let's look at the codegen module since that's where the PR description mentions the issue might be:
```

### ACTION
```
grep -n "MatrixSymbol" /testbed/sympy/utilities/codegen.py
```

### OBSERVATION
```
97:from sympy.matrices import (MatrixSymbol, ImmutableMatrix, MatrixBase,
295:        name : Symbol or MatrixSymbol
310:        if not isinstance(name, (Symbol, MatrixSymbol)):
405:        name : Symbol, MatrixSymbol
480:        name : Symbol, MatrixSymbol, optional
517:                name = MatrixSymbol(name, *expr.shape)
668:                elif isinstance(out_arg, MatrixSymbol):
672:                    raise CodeGenError("Only Indexed, Symbol, or MatrixSymbol "
687:                # Create a "dummy" MatrixSymbol to use as the Output arg
688:                out_arg = MatrixSymbol('out_%s' % abs(hash(expr)), *expr.shape)
701:        for array in expressions.atoms(MatrixSymbol) | local_expressions.atoms(MatrixSymbol):
1356:                if not isinstance(out_arg, (Indexed, Symbol, MatrixSymbol)):
1357:                    raise CodeGenError("Only Indexed, Symbol, or MatrixSymbol "
1376:        for array in expressions.atoms(MatrixSymbol):
1565:                if not isinstance(out_arg, (Indexed, Symbol, MatrixSymbol)):
1566:                    raise CodeGenError("Only Indexed, Symbol, or MatrixSymbol "
1584:        for array in expressions.atoms(MatrixSymbol):
1795:                if not isinstance(out_arg, (Indexed, Symbol, MatrixSymbol)):
1796:                    raise CodeGenError("Only Indexed, Symbol, or MatrixSymbol "
1815:        for array in expressions.atoms(MatrixSymbol):
```

---

## STEP 4

### RESPONSE
```
Let's look at the relevant parts of the codegen.py file:
```

### ACTION
```
str_replace_editor view /testbed/sympy/utilities/codegen.py  --view_range 650 720
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/utilities/codegen.py:
   650	                new_symbols.update(symbol.args[1].free_symbols)
   651	            if isinstance(symbol, Indexed):
   652	                new_symbols.remove(symbol)
   653	        symbols = new_symbols
   654	
   655	        # Decide whether to use output argument or return value
   656	        return_val = []
   657	        output_args = []
   658	        for expr in expressions:
   659	            if isinstance(expr, Equality):
   660	                out_arg = expr.lhs
   661	                expr = expr.rhs
   662	                if isinstance(out_arg, Indexed):
   663	                    dims = tuple([ (S.Zero, dim - 1) for dim in out_arg.shape])
   664	                    symbol = out_arg.base.label
   665	                elif isinstance(out_arg, Symbol):
   666	                    dims = []
   667	                    symbol = out_arg
   668	                elif isinstance(out_arg, MatrixSymbol):
   669	                    dims = tuple([ (S.Zero, dim - 1) for dim in out_arg.shape])
   670	                    symbol = out_arg
   671	                else:
   672	                    raise CodeGenError("Only Indexed, Symbol, or MatrixSymbol "
   673	                                       "can define output arguments.")
   674	
   675	                if expr.has(symbol):
   676	                    output_args.append(
   677	                        InOutArgument(symbol, out_arg, expr, dimensions=dims))
   678	                else:
   679	                    output_args.append(
   680	                        OutputArgument(symbol, out_arg, expr, dimensions=dims))
   681	
   682	                # remove duplicate arguments when they are not local variables
   683	                if symbol not in local_vars:
   684	                    # avoid duplicate arguments
   685	                    symbols.remove(symbol)
   686	            elif isinstance(expr, (ImmutableMatrix, MatrixSlice)):
   687	                # Create a "dummy" MatrixSymbol to use as the Output arg
   688	                out_arg = MatrixSymbol('out_%s' % abs(hash(expr)), *expr.shape)
   689	                dims = tuple([(S.Zero, dim - 1) for dim in out_arg.shape])
   690	                output_args.append(
   691	                    OutputArgument(out_arg, out_arg, expr, dimensions=dims))
   692	            else:
   693	                return_val.append(Result(expr))
   694	
   695	        arg_list = []
   696	
   697	        # setup input argument list
   698	        array_symbols = {}
   699	        for array in expressions.atoms(Indexed) | local_expressions.atoms(Indexed):
   700	            array_symbols[array.base.label] = array
   701	        for array in expressions.atoms(MatrixSymbol) | local_expressions.atoms(MatrixSymbol):
   702	            array_symbols[array] = array
   703	
   704	        for symbol in sorted(symbols, key=str):
   705	            if symbol in array_symbols:
   706	                dims = []
   707	                array = array_symbols[symbol]
   708	                for dim in array.shape:
   709	                    dims.append((S.Zero, dim - 1))
   710	                metadata = {'dimensions': dims}
   711	            else:
   712	                metadata = {}
   713	
   714	            arg_list.append(InputArgument(symbol, **metadata))
   715	
   716	        output_args.sort(key=lambda x: str(x.name))
   717	        arg_list.extend(output_args)
   718	
   719	        if argument_sequence is not None:
   720	            # if the user has supplied IndexedBase instances, we'll accept that
```

---

## STEP 5

### RESPONSE
```
Now let's look at how the Cython backend handles the code generation:
```

### ACTION
```
str_replace_editor view /testbed/sympy/utilities/autowrap.py  --view_range 400 470
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/utilities/autowrap.py:
   400	                    declarations=declarations, body=body))
   401	
   402	        # Write text to file
   403	        if self._need_numpy:
   404	            # Only import numpy if required
   405	            f.write(self.pyx_imports)
   406	        f.write('\n'.join(headers))
   407	        f.write('\n'.join(functions))
   408	
   409	    def _partition_args(self, args):
   410	        """Group function arguments into categories."""
   411	        py_args = []
   412	        py_returns = []
   413	        py_locals = []
   414	        py_inferred = {}
   415	        for arg in args:
   416	            if isinstance(arg, OutputArgument):
   417	                py_returns.append(arg)
   418	                py_locals.append(arg)
   419	            elif isinstance(arg, InOutArgument):
   420	                py_returns.append(arg)
   421	                py_args.append(arg)
   422	            else:
   423	                py_args.append(arg)
   424	        # Find arguments that are array dimensions. These can be inferred
   425	        # locally in the Cython code.
   426	            if isinstance(arg, (InputArgument, InOutArgument)) and arg.dimensions:
   427	                dims = [d[1] + 1 for d in arg.dimensions]
   428	                sym_dims = [(i, d) for (i, d) in enumerate(dims) if
   429	                            isinstance(d, Symbol)]
   430	                for (i, d) in sym_dims:
   431	                    py_inferred[d] = (arg.name, i)
   432	        for arg in args:
   433	            if arg.name in py_inferred:
   434	                py_inferred[arg] = py_inferred.pop(arg.name)
   435	        # Filter inferred arguments from py_args
   436	        py_args = [a for a in py_args if a not in py_inferred]
   437	        return py_returns, py_args, py_locals, py_inferred
   438	
   439	    def _prototype_arg(self, arg):
   440	        mat_dec = "np.ndarray[{mtype}, ndim={ndim}] {name}"
   441	        np_types = {'double': 'np.double_t',
   442	                    'int': 'np.int_t'}
   443	        t = arg.get_datatype('c')
   444	        if arg.dimensions:
   445	            self._need_numpy = True
   446	            ndim = len(arg.dimensions)
   447	            mtype = np_types[t]
   448	            return mat_dec.format(mtype=mtype, ndim=ndim, name=self._string_var(arg.name))
   449	        else:
   450	            return "%s %s" % (t, self._string_var(arg.name))
   451	
   452	    def _declare_arg(self, arg):
   453	        proto = self._prototype_arg(arg)
   454	        if arg.dimensions:
   455	            shape = '(' + ','.join(self._string_var(i[1] + 1) for i in arg.dimensions) + ')'
   456	            return proto + " = np.empty({shape})".format(shape=shape)
   457	        else:
   458	            return proto + " = 0"
   459	
   460	    def _call_arg(self, arg):
   461	        if arg.dimensions:
   462	            t = arg.get_datatype('c')
   463	            return "<{0}*> {1}.data".format(t, self._string_var(arg.name))
   464	        elif isinstance(arg, ResultBase):
   465	            return "&{0}".format(self._string_var(arg.name))
   466	        else:
   467	            return self._string_var(arg.name)
   468	
   469	    def _string_var(self, var):
   470	        printer = self.generator.printer.doprint
```

---

## STEP 6

### RESPONSE
```
Let's also look at the autowrap function implementation:
```

### ACTION
```
str_replace_editor view /testbed/sympy/utilities/autowrap.py  --view_range 530 570
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/utilities/autowrap.py:
   530	                          "incompatible").format(backend, language))
   531	
   532	
   533	@cacheit
   534	@doctest_depends_on(exe=('f2py', 'gfortran'), modules=('numpy',))
   535	def autowrap(expr, language=None, backend='f2py', tempdir=None, args=None,
   536	             flags=None, verbose=False, helpers=None, code_gen=None, **kwargs):
   537	    """Generates python callable binaries based on the math expression.
   538	
   539	    Parameters
   540	    ==========
   541	
   542	    expr
   543	        The SymPy expression that should be wrapped as a binary routine.
   544	    language : string, optional
   545	        If supplied, (options: 'C' or 'F95'), specifies the language of the
   546	        generated code. If ``None`` [default], the language is inferred based
   547	        upon the specified backend.
   548	    backend : string, optional
   549	        Backend used to wrap the generated code. Either 'f2py' [default],
   550	        or 'cython'.
   551	    tempdir : string, optional
   552	        Path to directory for temporary files. If this argument is supplied,
   553	        the generated code and the wrapper input files are left intact in the
   554	        specified path.
   555	    args : iterable, optional
   556	        An ordered iterable of symbols. Specifies the argument sequence for the
   557	        function.
   558	    flags : iterable, optional
   559	        Additional option flags that will be passed to the backend.
   560	    verbose : bool, optional
   561	        If True, autowrap will not mute the command line backends. This can be
   562	        helpful for debugging.
   563	    helpers : 3-tuple or iterable of 3-tuples, optional
   564	        Used to define auxiliary expressions needed for the main expr. If the
   565	        main expression needs to call a specialized function it should be
   566	        passed in via ``helpers``. Autowrap will then make sure that the
   567	        compiled main expression can link to the helper routine. Items should
   568	        be 3-tuples with (<function_name>, <sympy_expression>,
   569	        <argument_tuple>). It is mandatory to supply an argument sequence to
   570	        helper routines.
```

---

## STEP 7

### RESPONSE
```
Let's continue looking at the autowrap function:
```

### ACTION
```
str_replace_editor view /testbed/sympy/utilities/autowrap.py  --view_range 570 650
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/utilities/autowrap.py:
   570	        helper routines.
   571	    code_gen : CodeGen instance
   572	        An instance of a CodeGen subclass. Overrides ``language``.
   573	    include_dirs : [string]
   574	        A list of directories to search for C/C++ header files (in Unix form
   575	        for portability).
   576	    library_dirs : [string]
   577	        A list of directories to search for C/C++ libraries at link time.
   578	    libraries : [string]
   579	        A list of library names (not filenames or paths) to link against.
   580	    extra_compile_args : [string]
   581	        Any extra platform- and compiler-specific information to use when
   582	        compiling the source files in 'sources'.  For platforms and compilers
   583	        where "command line" makes sense, this is typically a list of
   584	        command-line arguments, but for other platforms it could be anything.
   585	    extra_link_args : [string]
   586	        Any extra platform- and compiler-specific information to use when
   587	        linking object files together to create the extension (or to create a
   588	        new static Python interpreter).  Similar interpretation as for
   589	        'extra_compile_args'.
   590	
   591	    Examples
   592	    ========
   593	
   594	    >>> from sympy.abc import x, y, z
   595	    >>> from sympy.utilities.autowrap import autowrap
   596	    >>> expr = ((x - y + z)**(13)).expand()
   597	    >>> binary_func = autowrap(expr)
   598	    >>> binary_func(1, 4, 2)
   599	    -1.0
   600	
   601	    """
   602	    if language:
   603	        if not isinstance(language, type):
   604	            _validate_backend_language(backend, language)
   605	    else:
   606	        language = _infer_language(backend)
   607	
   608	    # two cases 1) helpers is an iterable of 3-tuples and 2) helpers is a
   609	    # 3-tuple
   610	    if iterable(helpers) and len(helpers) != 0 and iterable(helpers[0]):
   611	        helpers = helpers if helpers else ()
   612	    else:
   613	        helpers = [helpers] if helpers else ()
   614	    args = list(args) if iterable(args, exclude=set) else args
   615	
   616	    if code_gen is None:
   617	        code_gen = get_code_generator(language, "autowrap")
   618	
   619	    CodeWrapperClass = {
   620	        'F2PY': F2PyCodeWrapper,
   621	        'CYTHON': CythonCodeWrapper,
   622	        'DUMMY': DummyWrapper
   623	    }[backend.upper()]
   624	    code_wrapper = CodeWrapperClass(code_gen, tempdir, flags if flags else (),
   625	                                    verbose, **kwargs)
   626	
   627	    helps = []
   628	    for name_h, expr_h, args_h in helpers:
   629	        helps.append(code_gen.routine(name_h, expr_h, args_h))
   630	
   631	    for name_h, expr_h, args_h in helpers:
   632	        if expr.has(expr_h):
   633	            name_h = binary_function(name_h, expr_h, backend='dummy')
   634	            expr = expr.subs(expr_h, name_h(*args_h))
   635	    try:
   636	        routine = code_gen.routine('autofunc', expr, args)
   637	    except CodeGenArgumentListError as e:
   638	        # if all missing arguments are for pure output, we simply attach them
   639	        # at the end and try again, because the wrappers will silently convert
   640	        # them to return values anyway.
   641	        new_args = []
   642	        for missing in e.missing_args:
   643	            if not isinstance(missing, OutputArgument):
   644	                raise
   645	            new_args.append(missing.name)
   646	        routine = code_gen.routine('autofunc', expr, args + new_args)
   647	
   648	    return code_wrapper.wrap_code(routine, helpers=helps)
   649	
   650
```

---

## STEP 8

### RESPONSE
```
Now let's look at the C99CodeGen class to understand how it handles MatrixSymbol:
```

### ACTION
```
grep -n "C99CodeGen" -A 10 /testbed/sympy/utilities/codegen.py
```

### OBSERVATION
```
1087:class C99CodeGen(CCodeGen):
1088-    standard = 'C99'
1089-
1090-class FCodeGen(CodeGen):
1091-    """Generator for Fortran 95 code
1092-
1093-    The .write() method inherited from CodeGen will output a code file and
1094-    an interface file, <prefix>.f90 and <prefix>.h respectively.
1095-
1096-    """
1097-
--
1977:    CodeGenClass = {"C": CCodeGen, "C89": C89CodeGen, "C99": C99CodeGen,
1978-                    "F95": FCodeGen, "JULIA": JuliaCodeGen,
1979-                    "OCTAVE": OctaveCodeGen,
1980-                    "RUST": RustCodeGen}.get(language.upper())
1981-    if CodeGenClass is None:
1982-        raise ValueError("Language '%s' is not supported." % language)
1983-    return CodeGenClass(project, printer)
1984-
1985-
1986-#
1987-# Friendly functions
```

---

## STEP 9

### RESPONSE
```
Let's look at the CCodeGen class:
```

### ACTION
```
grep -n "class CCodeGen" -A 20 /testbed/sympy/utilities/codegen.py
```

### OBSERVATION
```
862:class CCodeGen(CodeGen):
863-    """Generator for C code.
864-
865-    The .write() method inherited from CodeGen will output a code file and
866-    an interface file, <prefix>.c and <prefix>.h respectively.
867-
868-    """
869-
870-    code_extension = "c"
871-    interface_extension = "h"
872-    standard = 'c99'
873-
874-    def __init__(self, project="project", printer=None,
875-                 preprocessor_statements=None, cse=False):
876-        super(CCodeGen, self).__init__(project=project, cse=cse)
877-        self.printer = printer or c_code_printers[self.standard.lower()]()
878-
879-        self.preprocessor_statements = preprocessor_statements
880-        if preprocessor_statements is None:
881-            self.preprocessor_statements = ['#include <math.h>']
882-
```

---

## STEP 10

### RESPONSE
```
Let's look at the routine method in the CodeGen class:
```

### ACTION
```
grep -n "def routine" -A 10 /testbed/sympy/utilities/codegen.py
```

### OBSERVATION
```
577:    def routine(self, name, expr, argument_sequence=None, global_vars=None):
578-        """Creates an Routine object that is appropriate for this language.
579-
580-        This implementation is appropriate for at least C/Fortran.  Subclasses
581-        can override this if necessary.
582-
583-        Here, we assume at most one return value (the l-value) which must be
584-        scalar.  Additional outputs are OutputArguments (e.g., pointers on
585-        right-hand-side or pass-by-reference).  Matrices are always returned
586-        via OutputArguments.  If ``argument_sequence`` is None, arguments will
587-        be ordered alphabetically, but with all InputArguments first, and then
--
1319:    def routine(self, name, expr, argument_sequence, global_vars):
1320-        """Specialized Routine creation for Julia."""
1321-
1322-        if is_sequence(expr) and not isinstance(expr, (MatrixBase, MatrixExpr)):
1323-            if not expr:
1324-                raise ValueError("No expression given")
1325-            expressions = Tuple(*expr)
1326-        else:
1327-            expressions = Tuple(expr)
1328-
1329-        # local variables
--
1528:    def routine(self, name, expr, argument_sequence, global_vars):
1529-        """Specialized Routine creation for Octave."""
1530-
1531-        # FIXME: this is probably general enough for other high-level
1532-        # languages, perhaps its the C/Fortran one that is specialized!
1533-
1534-        if is_sequence(expr) and not isinstance(expr, (MatrixBase, MatrixExpr)):
1535-            if not expr:
1536-                raise ValueError("No expression given")
1537-            expressions = Tuple(*expr)
1538-        else:
--
1764:    def routine(self, name, expr, argument_sequence, global_vars):
1765-        """Specialized Routine creation for Rust."""
1766-
1767-        if is_sequence(expr) and not isinstance(expr, (MatrixBase, MatrixExpr)):
1768-            if not expr:
1769-                raise ValueError("No expression given")
1770-            expressions = Tuple(*expr)
1771-        else:
1772-            expressions = Tuple(expr)
1773-
1774-        # local variables
```

---

## STEP 11

### RESPONSE
```
Let's look at the CodeGen.routine method in more detail:
```

### ACTION
```
str_replace_editor view /testbed/sympy/utilities/codegen.py  --view_range 577 650
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/utilities/codegen.py:
   577	    def routine(self, name, expr, argument_sequence=None, global_vars=None):
   578	        """Creates an Routine object that is appropriate for this language.
   579	
   580	        This implementation is appropriate for at least C/Fortran.  Subclasses
   581	        can override this if necessary.
   582	
   583	        Here, we assume at most one return value (the l-value) which must be
   584	        scalar.  Additional outputs are OutputArguments (e.g., pointers on
   585	        right-hand-side or pass-by-reference).  Matrices are always returned
   586	        via OutputArguments.  If ``argument_sequence`` is None, arguments will
   587	        be ordered alphabetically, but with all InputArguments first, and then
   588	        OutputArgument and InOutArguments.
   589	
   590	        """
   591	
   592	        if self.cse:
   593	            from sympy.simplify.cse_main import cse
   594	
   595	            if is_sequence(expr) and not isinstance(expr, (MatrixBase, MatrixExpr)):
   596	                if not expr:
   597	                    raise ValueError("No expression given")
   598	                for e in expr:
   599	                    if not e.is_Equality:
   600	                        raise CodeGenError("Lists of expressions must all be Equalities. {} is not.".format(e))
   601	
   602	                # create a list of right hand sides and simplify them
   603	                rhs = [e.rhs for e in expr]
   604	                common, simplified = cse(rhs)
   605	
   606	                # pack the simplified expressions back up with their left hand sides
   607	                expr = [Equality(e.lhs, rhs) for e, rhs in zip(expr, simplified)]
   608	            else:
   609	                rhs = [expr]
   610	
   611	                if isinstance(expr, Equality):
   612	                    common, simplified = cse(expr.rhs) #, ignore=in_out_args)
   613	                    expr = Equality(expr.lhs, simplified[0])
   614	                else:
   615	                    common, simplified = cse(expr)
   616	                    expr = simplified
   617	
   618	            local_vars = [Result(b,a) for a,b in common]
   619	            local_symbols = set([a for a,_ in common])
   620	            local_expressions = Tuple(*[b for _,b in common])
   621	        else:
   622	            local_expressions = Tuple()
   623	
   624	        if is_sequence(expr) and not isinstance(expr, (MatrixBase, MatrixExpr)):
   625	            if not expr:
   626	                raise ValueError("No expression given")
   627	            expressions = Tuple(*expr)
   628	        else:
   629	            expressions = Tuple(expr)
   630	
   631	        if self.cse:
   632	            if {i.label for i in expressions.atoms(Idx)} != set():
   633	                raise CodeGenError("CSE and Indexed expressions do not play well together yet")
   634	        else:
   635	            # local variables for indexed expressions
   636	            local_vars = {i.label for i in expressions.atoms(Idx)}
   637	            local_symbols = local_vars
   638	
   639	        # global variables
   640	        global_vars = set() if global_vars is None else set(global_vars)
   641	
   642	        # symbols that should be arguments
   643	        symbols = (expressions.free_symbols | local_expressions.free_symbols) - local_symbols - global_vars
   644	        new_symbols = set([])
   645	        new_symbols.update(symbols)
   646	
   647	        for symbol in symbols:
   648	            if isinstance(symbol, Idx):
   649	                new_symbols.remove(symbol)
   650	                new_symbols.update(symbol.args[1].free_symbols)
```

---

## STEP 12

### RESPONSE
```
Let's look at the make_routine function which is used in autowrap:
```

### ACTION
```
grep -n "def make_routine" -A 10 /testbed/sympy/utilities/codegen.py
```

### OBSERVATION
```
2146:def make_routine(name, expr, argument_sequence=None,
2147-                 global_vars=None, language="F95"):
2148-    """A factory that makes an appropriate Routine from an expression.
2149-
2150-    Parameters
2151-    ==========
2152-
2153-    name : string
2154-        The name of this routine in the generated code.
2155-
2156-    expr : expression or list/tuple of expressions
```

---

## STEP 13

### RESPONSE
```
Let's look at the full make_routine function:
```

### ACTION
```
str_replace_editor view /testbed/sympy/utilities/codegen.py  --view_range 2146 2180
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/utilities/codegen.py:
  2146	def make_routine(name, expr, argument_sequence=None,
  2147	                 global_vars=None, language="F95"):
  2148	    """A factory that makes an appropriate Routine from an expression.
  2149	
  2150	    Parameters
  2151	    ==========
  2152	
  2153	    name : string
  2154	        The name of this routine in the generated code.
  2155	
  2156	    expr : expression or list/tuple of expressions
  2157	        A SymPy expression that the Routine instance will represent.  If
  2158	        given a list or tuple of expressions, the routine will be
  2159	        considered to have multiple return values and/or output arguments.
  2160	
  2161	    argument_sequence : list or tuple, optional
  2162	        List arguments for the routine in a preferred order.  If omitted,
  2163	        the results are language dependent, for example, alphabetical order
  2164	        or in the same order as the given expressions.
  2165	
  2166	    global_vars : iterable, optional
  2167	        Sequence of global variables used by the routine.  Variables
  2168	        listed here will not show up as function arguments.
  2169	
  2170	    language : string, optional
  2171	        Specify a target language.  The Routine itself should be
  2172	        language-agnostic but the precise way one is created, error
  2173	        checking, etc depend on the language.  [default: "F95"].
  2174	
  2175	    A decision about whether to use output arguments or return values is made
  2176	    depending on both the language and the particular mathematical expressions.
  2177	    For an expression of type Equality, the left hand side is typically made
  2178	    into an OutputArgument (or perhaps an InOutArgument if appropriate).
  2179	    Otherwise, typically, the calculated expression is made a return values of
  2180	    the routine.
```

---

## STEP 14

### RESPONSE
```
Now let's look at how the C code is generated for functions with MatrixSymbol arguments:
```

### ACTION
```
grep -n "def _get_routine_prototype" -A 30 /testbed/sympy/utilities/codegen.py
```

---

## STEP 15

### RESPONSE
```
Let's look at how the C code is generated for functions:
```

### ACTION
```
grep -n "def _get_header" -A 30 /testbed/sympy/utilities/codegen.py
```

### OBSERVATION
```
883:    def _get_header(self):
884-        """Writes a common header for the generated files."""
885-        code_lines = []
886-        code_lines.append("/" + "*"*78 + '\n')
887-        tmp = header_comment % {"version": sympy_version,
888-                                "project": self.project}
889-        for line in tmp.splitlines():
890-            code_lines.append(" *%s*\n" % line.center(76))
891-        code_lines.append(" " + "*"*78 + "/\n")
892-        return code_lines
893-
894-    def get_prototype(self, routine):
895-        """Returns a string for the function prototype of the routine.
896-
897-        If the routine has multiple result objects, an CodeGenError is
898-        raised.
899-
900-        See: https://en.wikipedia.org/wiki/Function_prototype
901-
902-        """
903-        if len(routine.results) > 1:
904-            raise CodeGenError("C only supports a single or no return value.")
905-        elif len(routine.results) == 1:
906-            ctype = routine.results[0].get_datatype('C')
907-        else:
908-            ctype = "void"
909-
910-        type_args = []
911-        for arg in routine.arguments:
912-            name = self.printer.doprint(arg.name)
913-            if arg.dimensions or isinstance(arg, ResultBase):
--
1105:    def _get_header(self):
1106-        """Writes a common header for the generated files."""
1107-        code_lines = []
1108-        code_lines.append("!" + "*"*78 + '\n')
1109-        tmp = header_comment % {"version": sympy_version,
1110-            "project": self.project}
1111-        for line in tmp.splitlines():
1112-            code_lines.append("!*%s*\n" % line.center(76))
1113-        code_lines.append("!" + "*"*78 + '\n')
1114-        return code_lines
1115-
1116-    def _preprocessor_statements(self, prefix):
1117-        return []
1118-
1119-    def _get_routine_opening(self, routine):
1120-        """Returns the opening statements of the fortran routine."""
1121-        code_list = []
1122-        if len(routine.results) > 1:
1123-            raise CodeGenError(
1124-                "Fortran only supports a single or no return value.")
1125-        elif len(routine.results) == 1:
1126-            result = routine.results[0]
1127-            code_list.append(result.get_datatype('fortran'))
1128-            code_list.append("function")
1129-        else:
1130-            code_list.append("subroutine")
1131-
1132-        args = ", ".join("%s" % self._get_symbol(arg.name)
1133-                        for arg in routine.arguments)
1134-
1135-        call_sig = "{0}({1})\n".format(routine.name, args)
--
1410:    def _get_header(self):
1411-        """Writes a common header for the generated files."""
1412-        code_lines = []
1413-        tmp = header_comment % {"version": sympy_version,
1414-            "project": self.project}
1415-        for line in tmp.splitlines():
1416-            if line == '':
1417-                code_lines.append("#\n")
1418-            else:
1419-                code_lines.append("#   %s\n" % line)
1420-        return code_lines
1421-
1422-    def _preprocessor_statements(self, prefix):
1423-        return []
1424-
1425-    def _get_routine_opening(self, routine):
1426-        """Returns the opening statements of the routine."""
1427-        code_list = []
1428-        code_list.append("function ")
1429-
1430-        # Inputs
1431-        args = []
1432-        for i, arg in enumerate(routine.arguments):
1433-            if isinstance(arg, OutputArgument):
1434-                raise CodeGenError("Julia: invalid argument of type %s" %
1435-                                   str(type(arg)))
1436-            if isinstance(arg, (InputArgument, InOutArgument)):
1437-                args.append("%s" % self._get_symbol(arg.name))
1438-        args = ", ".join(args)
1439-        code_list.append("%s(%s)\n" % (routine.name, args))
1440-        code_list = [ "".join(code_list) ]
--
1618:    def _get_header(self):
1619-        """Writes a common header for the generated files."""
1620-        code_lines = []
1621-        tmp = header_comment % {"version": sympy_version,
1622-            "project": self.project}
1623-        for line in tmp.splitlines():
1624-            if line == '':
1625-                code_lines.append("%\n")
1626-            else:
1627-                code_lines.append("%%   %s\n" % line)
1628-        return code_lines
1629-
1630-    def _preprocessor_statements(self, prefix):
1631-        return []
1632-
1633-    def _get_routine_opening(self, routine):
1634-        """Returns the opening statements of the routine."""
1635-        code_list = []
1636-        code_list.append("function ")
1637-
1638-        # Outputs
1639-        outs = []
1640-        for i, result in enumerate(routine.results):
1641-            if isinstance(result, Result):
1642-                # Note: name not result_var; want `y` not `y(i)` for Indexed
1643-                s = self._get_symbol(result.name)
1644-            else:
1645-                raise CodeGenError("unexpected object in Routine results")
1646-            outs.append(s)
1647-        if len(outs) > 1:
1648-            code_list.append("[" + (", ".join(outs)) + "]")
--
1850:    def _get_header(self):
1851-        """Writes a common header for the generated files."""
1852-        code_lines = []
1853-        code_lines.append("/*\n")
1854-        tmp = header_comment % {"version": sympy_version,
1855-                                "project": self.project}
1856-        for line in tmp.splitlines():
1857-            code_lines.append((" *%s" % line.center(76)).rstrip() + "\n")
1858-        code_lines.append(" */\n")
1859-        return code_lines
1860-
1861-    def get_prototype(self, routine):
1862-        """Returns a string for the function prototype of the routine.
1863-
1864-        If the routine has multiple result objects, an CodeGenError is
1865-        raised.
1866-
1867-        See: https://en.wikipedia.org/wiki/Function_prototype
1868-
1869-        """
1870-        results = [i.get_datatype('Rust') for i in routine.results]
1871-
1872-        if len(results) == 1:
1873-            rstype = " -> " + results[0]
1874-        elif len(routine.results) > 1:
1875-            rstype = " -> (" + ", ".join(results) + ")"
1876-        else:
1877-            rstype = ""
1878-
1879-        type_args = []
1880-        for arg in routine.arguments:
```

---

## STEP 16

### RESPONSE
```
Let's look at the get_prototype method in CCodeGen:
```

### ACTION
```
str_replace_editor view /testbed/sympy/utilities/codegen.py  --view_range 894 940
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/utilities/codegen.py:
   894	    def get_prototype(self, routine):
   895	        """Returns a string for the function prototype of the routine.
   896	
   897	        If the routine has multiple result objects, an CodeGenError is
   898	        raised.
   899	
   900	        See: https://en.wikipedia.org/wiki/Function_prototype
   901	
   902	        """
   903	        if len(routine.results) > 1:
   904	            raise CodeGenError("C only supports a single or no return value.")
   905	        elif len(routine.results) == 1:
   906	            ctype = routine.results[0].get_datatype('C')
   907	        else:
   908	            ctype = "void"
   909	
   910	        type_args = []
   911	        for arg in routine.arguments:
   912	            name = self.printer.doprint(arg.name)
   913	            if arg.dimensions or isinstance(arg, ResultBase):
   914	                type_args.append((arg.get_datatype('C'), "*%s" % name))
   915	            else:
   916	                type_args.append((arg.get_datatype('C'), name))
   917	        arguments = ", ".join([ "%s %s" % t for t in type_args])
   918	        return "%s %s(%s)" % (ctype, routine.name, arguments)
   919	
   920	    def _preprocessor_statements(self, prefix):
   921	        code_lines = []
   922	        code_lines.append('#include "{}.h"'.format(os.path.basename(prefix)))
   923	        code_lines.extend(self.preprocessor_statements)
   924	        code_lines = ['{}\n'.format(l) for l in code_lines]
   925	        return code_lines
   926	
   927	    def _get_routine_opening(self, routine):
   928	        prototype = self.get_prototype(routine)
   929	        return ["%s {\n" % prototype]
   930	
   931	    def _declare_arguments(self, routine):
   932	        # arguments are declared in prototype
   933	        return []
   934	
   935	    def _declare_globals(self, routine):
   936	        # global variables are not explicitly declared within C functions
   937	        return []
   938	
   939	    def _declare_locals(self, routine):
   940
```

---

## STEP 17

### RESPONSE
```
Now let's look at how the InputArgument class is defined:
```

### ACTION
```
grep -n "class InputArgument" -A 20 /testbed/sympy/utilities/codegen.py
```

### OBSERVATION
```
373:class InputArgument(Argument):
374-    pass
375-
376-
377-class ResultBase(object):
378-    """Base class for all "outgoing" information from a routine.
379-
380-    Objects of this class stores a sympy expression, and a sympy object
381-    representing a result variable that will be used in the generated code
382-    only if necessary.
383-
384-    """
385-    def __init__(self, expr, result_var):
386-        self.expr = expr
387-        self.result_var = result_var
388-
389-    def __str__(self):
390-        return "%s(%r, %r)" % (self.__class__.__name__, self.expr,
391-            self.result_var)
392-
393-    __repr__ = __str__
```

---

## STEP 18

### RESPONSE
```
Let's look at the Argument class:
```

### ACTION
```
grep -n "class Argument" -A 50 /testbed/sympy/utilities/codegen.py
```

### OBSERVATION
```
364:class Argument(Variable):
365-    """An abstract Argument data structure: a name and a data type.
366-
367-    This structure is refined in the descendants below.
368-
369-    """
370-    pass
371-
372-
373-class InputArgument(Argument):
374-    pass
375-
376-
377-class ResultBase(object):
378-    """Base class for all "outgoing" information from a routine.
379-
380-    Objects of this class stores a sympy expression, and a sympy object
381-    representing a result variable that will be used in the generated code
382-    only if necessary.
383-
384-    """
385-    def __init__(self, expr, result_var):
386-        self.expr = expr
387-        self.result_var = result_var
388-
389-    def __str__(self):
390-        return "%s(%r, %r)" % (self.__class__.__name__, self.expr,
391-            self.result_var)
392-
393-    __repr__ = __str__
394-
395-
396-class OutputArgument(Argument, ResultBase):
397-    """OutputArgument are always initialized in the routine."""
398-
399-    def __init__(self, name, result_var, expr, datatype=None, dimensions=None, precision=None):
400-        """Return a new variable.
401-
402-        Parameters
403-        ==========
404-
405-        name : Symbol, MatrixSymbol
406-            The name of this variable.  When used for code generation, this
407-            might appear, for example, in the prototype of function in the
408-            argument list.
409-
410-        result_var : Symbol, Indexed
411-            Something that can be used to assign a value to this variable.
412-            Typically the same as `name` but for Indexed this should be e.g.,
413-            "y[i]" whereas `name` should be the Symbol "y".
414-
```

---

## STEP 19

### RESPONSE
```
Let's look at the Variable class:
```

### ACTION
```
grep -n "class Variable" -A 50 /testbed/sympy/utilities/codegen.py
```

### OBSERVATION
```
286:class Variable(object):
287-    """Represents a typed variable."""
288-
289-    def __init__(self, name, datatype=None, dimensions=None, precision=None):
290-        """Return a new variable.
291-
292-        Parameters
293-        ==========
294-
295-        name : Symbol or MatrixSymbol
296-
297-        datatype : optional
298-            When not given, the data type will be guessed based on the
299-            assumptions on the symbol argument.
300-
301-        dimension : sequence containing tupes, optional
302-            If present, the argument is interpreted as an array, where this
303-            sequence of tuples specifies (lower, upper) bounds for each
304-            index of the array.
305-
306-        precision : int, optional
307-            Controls the precision of floating point constants.
308-
309-        """
310-        if not isinstance(name, (Symbol, MatrixSymbol)):
311-            raise TypeError("The first argument must be a sympy symbol.")
312-        if datatype is None:
313-            datatype = get_default_datatype(name)
314-        elif not isinstance(datatype, DataType):
315-            raise TypeError("The (optional) `datatype' argument must be an "
316-                            "instance of the DataType class.")
317-        if dimensions and not isinstance(dimensions, (tuple, list)):
318-            raise TypeError(
319-                "The dimension argument must be a sequence of tuples")
320-
321-        self._name = name
322-        self._datatype = {
323-            'C': datatype.cname,
324-            'FORTRAN': datatype.fname,
325-            'JULIA': datatype.jlname,
326-            'OCTAVE': datatype.octname,
327-            'PYTHON': datatype.pyname,
328-            'RUST': datatype.rsname,
329-        }
330-        self.dimensions = dimensions
331-        self.precision = precision
332-
333-    def __str__(self):
334-        return "%s(%r)" % (self.__class__.__name__, self.name)
335-
336-    __repr__ = __str__
```

---

## STEP 20

### RESPONSE
```
Now let's look at the get_datatype method:
```

### ACTION
```
grep -n "def get_datatype" -A 10 /testbed/sympy/utilities/codegen.py
```

### OBSERVATION
```
342:    def get_datatype(self, language):
343-        """Returns the datatype string for the requested language.
344-
345-        Examples
346-        ========
347-
348-        >>> from sympy import Symbol
349-        >>> from sympy.utilities.codegen import Variable
350-        >>> x = Variable(Symbol('x'))
351-        >>> x.get_datatype('c')
352-        'double'
```

---

## STEP 21

### RESPONSE
```
Let's look at the full method:
```

### ACTION
```
str_replace_editor view /testbed/sympy/utilities/codegen.py  --view_range 342 360
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/utilities/codegen.py:
   342	    def get_datatype(self, language):
   343	        """Returns the datatype string for the requested language.
   344	
   345	        Examples
   346	        ========
   347	
   348	        >>> from sympy import Symbol
   349	        >>> from sympy.utilities.codegen import Variable
   350	        >>> x = Variable(Symbol('x'))
   351	        >>> x.get_datatype('c')
   352	        'double'
   353	        >>> x.get_datatype('fortran')
   354	        'REAL*8'
   355	
   356	        """
   357	        try:
   358	            return self._datatype[language.upper()]
   359	        except KeyError:
   360	            raise CodeGenError("Has datatypes for languages: %s" %
```

---

## STEP 22

### RESPONSE
```
## Step 2: Create a script to reproduce the error

Now that we've examined the code, let's create a script to reproduce the error described in the PR description:
```

### ACTION
```
str_replace_editor create /testbed/reproduce_error.py --file_text 'from sympy.utilities.autowrap import autowrap
from sympy import MatrixSymbol
import numpy as np

# Create a matrix symbol
x = MatrixSymbol('"'"'x'"'"', 2, 1)

# Expression that doesn'"'"'t depend on x
expr = 1.0

# Autowrap the expression with x as an argument
f = autowrap(expr, args=(x,), backend='"'"'cython'"'"')

# Try to call the function
result = f(np.array([[1.0], [2.0]]))
print(f"Result: {result}")'
```

### OBSERVATION
```
File created successfully at: /testbed/reproduce_error.py
```

---

## STEP 23

### RESPONSE
```
Let's run the script to confirm the error:
```

### ACTION
```
cd /testbed && python reproduce_error.py
```

### OBSERVATION
```
ERROR:
  /testbed/sympy/solvers/diophantine.py:3185: SyntaxWarning: "is" with a literal. Did you mean "=="?
    if feasible is 1:  # it's prime and k == 2
  /testbed/sympy/plotting/plot.py:644: SyntaxWarning: "is" with a literal. Did you mean "=="?
    if self.xscale is 'log':
  /testbed/sympy/plotting/plot.py:664: SyntaxWarning: "is" with a literal. Did you mean "=="?
    if self.xscale is 'log':
  /testbed/sympy/plotting/plot.py:677: SyntaxWarning: "is" with a literal. Did you mean "=="?
    if self.xscale is 'log':
  /testbed/sympy/plotting/plot.py:684: SyntaxWarning: "is" with a literal. Did you mean "=="?
    if self.xscale is 'log':
  /testbed/sympy/utilities/codegen.py:277: SyntaxWarning: "is" with a literal. Did you mean "=="?
    if dt is "int" and not element.is_integer:
  /testbed/sympy/utilities/codegen.py:279: SyntaxWarning: "is" with a literal. Did you mean "=="?
    if dt is "float" and not element.is_real:
  Traceback (most recent call last):
    File "/testbed/reproduce_error.py", line 3, in <module>
      import numpy as np
  ModuleNotFoundError: No module named 'numpy'
```

---

## STEP 24

### RESPONSE
```
We need to install numpy first:
```

### ACTION
```
pip install numpy
```

### OBSERVATION
```
Collecting numpy
  Downloading numpy-2.0.2-cp39-cp39-manylinux_2_17_x86_64.manylinux2014_x86_64.whl.metadata (60 kB)
Downloading numpy-2.0.2-cp39-cp39-manylinux_2_17_x86_64.manylinux2014_x86_64.whl (19.5 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 0.0/19.5 MB ? eta -:--:--   ━━━━━━━━╸━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 4.2/19.5 MB 22.6 MB/s eta 0:00:01   ━━━━━━━━━━━━━━╺━━━━━━━━━━━━━━━━━━━━━━━━━ 7.1/19.5 MB 20.7 MB/s eta 0:00:01   ━━━━━━━━━━━━━━━━━━━━━━━━━━╺━━━━━━━━━━━━━ 12.8/19.5 MB 18.4 MB/s eta 0:00:01   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╸━━━━━ 17.0/19.5 MB 18.7 MB/s eta 0:00:01   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 19.5/19.5 MB 17.9 MB/s eta 0:00:00
Installing collected packages: numpy
Successfully installed numpy-2.0.2
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

---

## STEP 25

### RESPONSE
```
Now let's also install Cython since we're using the Cython backend:
```

### ACTION
```
pip install cython
```

### OBSERVATION
```
Collecting cython
  Downloading Cython-3.0.12-cp39-cp39-manylinux_2_17_x86_64.manylinux2014_x86_64.whl.metadata (3.3 kB)
Downloading Cython-3.0.12-cp39-cp39-manylinux_2_17_x86_64.manylinux2014_x86_64.whl (3.6 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 0.0/3.6 MB ? eta -:--:--   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 3.6/3.6 MB 19.6 MB/s eta 0:00:00
Installing collected packages: cython
Successfully installed cython-3.0.12
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

---

## STEP 26

### RESPONSE
```
Now let's run the script again:
```

### ACTION
```
cd /testbed && python reproduce_error.py
```

### OBSERVATION
```
ERROR:
  Traceback (most recent call last):
    File "/testbed/reproduce_error.py", line 15, in <module>
      result = f(np.array([[1.0], [2.0]]))
    File "wrapper_module_0.pyx", line 4, in wrapper_module_0.autofunc_c
  TypeError: only length-1 arrays can be converted to Python scalars
```

---

## STEP 27

### RESPONSE
```
Great! We've successfully reproduced the error described in the PR description. The error occurs because the function is trying to convert the array argument to a Python scalar, which is not possible for arrays with more than one element.

Let's also create a script to test the working case mentioned in the PR description:
```

### ACTION
```
str_replace_editor create /testbed/working_case.py --file_text 'from sympy.utilities.autowrap import autowrap
from sympy import MatrixSymbol
import numpy as np

# Create a matrix symbol
x = MatrixSymbol('"'"'x'"'"', 2, 1)

# Expression that depends on x
expr = x[0, 0]

# Autowrap the expression with x as an argument
f = autowrap(expr, args=(x,), backend='"'"'cython'"'"')

# Try to call the function
result = f(np.array([[1.0], [2.0]]))
print(f"Result: {result}")'
```

### OBSERVATION
```
File created successfully at: /testbed/working_case.py
```

---

## STEP 28

### ACTION
```
cd /testbed && python working_case.py
```

### OBSERVATION
```
Result: 1.0
```

---

## STEP 29

### RESPONSE
```
Great! The working case works as expected. Now let's look at the generated C code for both cases to understand the difference:
```

### ACTION
```
cd /testbed && find . -name "*.c" | grep -v "test" | grep -v "examples" | grep -v "sympy"
```

---

## STEP 30

### RESPONSE
```
Let's look in the current directory:
```

### ACTION
```
cd /testbed && find . -name "*.c" -o -name "*.h" | grep -v "sympy"
```

---

## STEP 31

### RESPONSE
```
Let's modify our reproduce script to save the generated files:
```

### ACTION
```
str_replace_editor str_replace /testbed/reproduce_error.py   --old_str 'from sympy.utilities.autowrap import autowrap
from sympy import MatrixSymbol
import numpy as np

# Create a matrix symbol
x = MatrixSymbol('"'"'x'"'"', 2, 1)

# Expression that doesn'"'"'t depend on x
expr = 1.0

# Autowrap the expression with x as an argument
f = autowrap(expr, args=(x,), backend='"'"'cython'"'"')

# Try to call the function
result = f(np.array([[1.0], [2.0]]))
print(f"Result: {result}")' --new_str 'from sympy.utilities.autowrap import autowrap
from sympy import MatrixSymbol
import numpy as np
import os

# Create a temporary directory to save the generated files
tempdir = os.path.join(os.getcwd(), "error_case_files")
os.makedirs(tempdir, exist_ok=True)

# Create a matrix symbol
x = MatrixSymbol('"'"'x'"'"', 2, 1)

# Expression that doesn'"'"'t depend on x
expr = 1.0

# Autowrap the expression with x as an argument
f = autowrap(expr, args=(x,), backend='"'"'cython'"'"', tempdir=tempdir)

try:
    # Try to call the function
    result = f(np.array([[1.0], [2.0]]))
    print(f"Result: {result}")
except Exception as e:
    print(f"Error: {e}")'
```

### OBSERVATION
```
The file /testbed/reproduce_error.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/reproduce_error.py:
     1	from sympy.utilities.autowrap import autowrap
     2	from sympy import MatrixSymbol
     3	import numpy as np
     4	import os
     5	
     6	# Create a temporary directory to save the generated files
     7	tempdir = os.path.join(os.getcwd(), "error_case_files")
     8	os.makedirs(tempdir, exist_ok=True)
     9	
    10	# Create a matrix symbol
    11	x = MatrixSymbol('x', 2, 1)
    12	
    13	# Expression that doesn't depend on x
    14	expr = 1.0
    15	
    16	# Autowrap the expression with x as an argument
    17	f = autowrap(expr, args=(x,), backend='cython', tempdir=tempdir)
    18	
    19	try:
    20	    # Try to call the function
    21	    result = f(np.array([[1.0], [2.0]]))
    22	    print(f"Result: {result}")
    23	except Exception as e:
    24	    print(f"Error: {e}")
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 32

### ACTION
```
str_replace_editor str_replace /testbed/working_case.py   --old_str 'from sympy.utilities.autowrap import autowrap
from sympy import MatrixSymbol
import numpy as np

# Create a matrix symbol
x = MatrixSymbol('"'"'x'"'"', 2, 1)

# Expression that depends on x
expr = x[0, 0]

# Autowrap the expression with x as an argument
f = autowrap(expr, args=(x,), backend='"'"'cython'"'"')

# Try to call the function
result = f(np.array([[1.0], [2.0]]))
print(f"Result: {result}")' --new_str 'from sympy.utilities.autowrap import autowrap
from sympy import MatrixSymbol
import numpy as np
import os

# Create a temporary directory to save the generated files
tempdir = os.path.join(os.getcwd(), "working_case_files")
os.makedirs(tempdir, exist_ok=True)

# Create a matrix symbol
x = MatrixSymbol('"'"'x'"'"', 2, 1)

# Expression that depends on x
expr = x[0, 0]

# Autowrap the expression with x as an argument
f = autowrap(expr, args=(x,), backend='"'"'cython'"'"', tempdir=tempdir)

# Try to call the function
result = f(np.array([[1.0], [2.0]]))
print(f"Result: {result}")'
```

### OBSERVATION
```
The file /testbed/working_case.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/working_case.py:
     1	from sympy.utilities.autowrap import autowrap
     2	from sympy import MatrixSymbol
     3	import numpy as np
     4	import os
     5	
     6	# Create a temporary directory to save the generated files
     7	tempdir = os.path.join(os.getcwd(), "working_case_files")
     8	os.makedirs(tempdir, exist_ok=True)
     9	
    10	# Create a matrix symbol
    11	x = MatrixSymbol('x', 2, 1)
    12	
    13	# Expression that depends on x
    14	expr = x[0, 0]
    15	
    16	# Autowrap the expression with x as an argument
    17	f = autowrap(expr, args=(x,), backend='cython', tempdir=tempdir)
    18	
    19	# Try to call the function
    20	result = f(np.array([[1.0], [2.0]]))
    21	print(f"Result: {result}")
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 33

### RESPONSE
```
Now let's run both scripts to generate the files:
```

### ACTION
```
cd /testbed && python reproduce_error.py && python working_case.py
```

### OBSERVATION
```
Error: only length-1 arrays can be converted to Python scalars
Result: 1.0
```

---

## STEP 34

### RESPONSE
```
Now let's examine the generated C code for both cases:
```

### ACTION
```
cd /testbed && find error_case_files working_case_files -type f -name "*.c" -o -name "*.h"
```

### OBSERVATION
```
error_case_files/wrapped_code_0.h
error_case_files/wrapped_code_0.c
error_case_files/wrapper_module_0.c
working_case_files/wrapped_code_0.h
working_case_files/wrapped_code_0.c
working_case_files/wrapper_module_0.c
```

---

## STEP 35

### RESPONSE
```
Let's look at the C code for the error case:
```

### ACTION
```
str_replace_editor view /testbed/error_case_files/wrapped_code_0.c
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/error_case_files/wrapped_code_0.c:
     1	/******************************************************************************
     2	 *                     Code generated with sympy 1.5.dev                      *
     3	 *                                                                            *
     4	 *              See http://www.sympy.org/ for more information.               *
     5	 *                                                                            *
     6	 *                      This file is part of 'autowrap'                       *
     7	 ******************************************************************************/
     8	#include "wrapped_code_0.h"
     9	#include <math.h>
    10	
    11	double autofunc(double x) {
    12	
    13	   double autofunc_result;
    14	   autofunc_result = 1.0;
    15	   return autofunc_result;
    16	
    17	}
    18
```

---

## STEP 36

### ACTION
```
str_replace_editor view /testbed/error_case_files/wrapped_code_0.h
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/error_case_files/wrapped_code_0.h:
     1	/******************************************************************************
     2	 *                     Code generated with sympy 1.5.dev                      *
     3	 *                                                                            *
     4	 *              See http://www.sympy.org/ for more information.               *
     5	 *                                                                            *
     6	 *                      This file is part of 'autowrap'                       *
     7	 ******************************************************************************/
     8	
     9	
    10	#ifndef AUTOWRAP__WRAPPED_CODE_0__H
    11	#define AUTOWRAP__WRAPPED_CODE_0__H
    12	
    13	double autofunc(double x);
    14	
    15	#endif
    16	
    17
```

---

## STEP 37

### RESPONSE
```
Now let's look at the working case:
```

### ACTION
```
str_replace_editor view /testbed/working_case_files/wrapped_code_0.c
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/working_case_files/wrapped_code_0.c:
     1	/******************************************************************************
     2	 *                     Code generated with sympy 1.5.dev                      *
     3	 *                                                                            *
     4	 *              See http://www.sympy.org/ for more information.               *
     5	 *                                                                            *
     6	 *                      This file is part of 'autowrap'                       *
     7	 ******************************************************************************/
     8	#include "wrapped_code_0.h"
     9	#include <math.h>
    10	
    11	double autofunc(double *x) {
    12	
    13	   double autofunc_result;
    14	   autofunc_result = x[0];
    15	   return autofunc_result;
    16	
    17	}
    18
```

---

## STEP 38

### ACTION
```
str_replace_editor view /testbed/working_case_files/wrapped_code_0.h
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/working_case_files/wrapped_code_0.h:
     1	/******************************************************************************
     2	 *                     Code generated with sympy 1.5.dev                      *
     3	 *                                                                            *
     4	 *              See http://www.sympy.org/ for more information.               *
     5	 *                                                                            *
     6	 *                      This file is part of 'autowrap'                       *
     7	 ******************************************************************************/
     8	
     9	
    10	#ifndef AUTOWRAP__WRAPPED_CODE_0__H
    11	#define AUTOWRAP__WRAPPED_CODE_0__H
    12	
    13	double autofunc(double *x);
    14	
    15	#endif
    16	
    17
```

---

## STEP 39

### RESPONSE
```
Now let's also look at the Cython wrapper code:
```

### ACTION
```
cd /testbed && find error_case_files working_case_files -type f -name "*.pyx"
```

### OBSERVATION
```
error_case_files/wrapper_module_0.pyx
working_case_files/wrapper_module_0.pyx
```

---

## STEP 40

### ACTION
```
str_replace_editor view /testbed/error_case_files/wrapper_module_0.pyx
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/error_case_files/wrapper_module_0.pyx:
     1	cdef extern from 'wrapped_code_0.h':
     2	    double autofunc(double x)
     3	
     4	def autofunc_c(double x):
     5	
     6	    return autofunc(x)
```

---

## STEP 41

### ACTION
```
str_replace_editor view /testbed/working_case_files/wrapper_module_0.pyx
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/working_case_files/wrapper_module_0.pyx:
     1	import numpy as np
     2	cimport numpy as np
     3	
     4	cdef extern from 'wrapped_code_0.h':
     5	    double autofunc(double *x)
     6	
     7	def autofunc_c(np.ndarray[np.double_t, ndim=2] x):
     8	
     9	    return autofunc(<double*> x.data)
```

---

## STEP 42

### RESPONSE
```
## Step 3: Implement the fix

Now that we understand the issue, we can see that the problem is in the code generation for the C function. When a MatrixSymbol is used as an argument but doesn't appear in the expression, it's being treated as a scalar instead of a pointer.

The issue is likely in the `get_prototype` method of the `CCodeGen` class, where it decides whether to use a pointer or not based on whether the argument has dimensions or is a ResultBase.

Let's modify the code to ensure that MatrixSymbol arguments are always treated as pointers, regardless of whether they appear in the expression:
```

### ACTION
```
str_replace_editor view /testbed/sympy/utilities/codegen.py  --view_range 910 920
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/utilities/codegen.py:
   910	        type_args = []
   911	        for arg in routine.arguments:
   912	            name = self.printer.doprint(arg.name)
   913	            if arg.dimensions or isinstance(arg, ResultBase):
   914	                type_args.append((arg.get_datatype('C'), "*%s" % name))
   915	            else:
   916	                type_args.append((arg.get_datatype('C'), name))
   917	        arguments = ", ".join([ "%s %s" % t for t in type_args])
   918	        return "%s %s(%s)" % (ctype, routine.name, arguments)
   919	
   920	    def _preprocessor_statements(self, prefix):
```

---

## STEP 43

### RESPONSE
```
The issue is in the condition on line 913. We need to modify it to also check if the argument's name is a MatrixSymbol:
```

### ACTION
```
str_replace_editor str_replace /testbed/sympy/utilities/codegen.py   --old_str '        type_args = []
        for arg in routine.arguments:
            name = self.printer.doprint(arg.name)
            if arg.dimensions or isinstance(arg, ResultBase):
                type_args.append((arg.get_datatype('"'"'C'"'"'), "*%s" % name))
            else:
                type_args.append((arg.get_datatype('"'"'C'"'"'), name))
        arguments = ", ".join([ "%s %s" % t for t in type_args])' --new_str '        type_args = []
        for arg in routine.arguments:
            name = self.printer.doprint(arg.name)
            if arg.dimensions or isinstance(arg, ResultBase) or isinstance(arg.name, MatrixSymbol):
                type_args.append((arg.get_datatype('"'"'C'"'"'), "*%s" % name))
            else:
                type_args.append((arg.get_datatype('"'"'C'"'"'), name))
        arguments = ", ".join([ "%s %s" % t for t in type_args])'
```

### OBSERVATION
```
The file /testbed/sympy/utilities/codegen.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/sympy/utilities/codegen.py:
   905	        elif len(routine.results) == 1:
   906	            ctype = routine.results[0].get_datatype('C')
   907	        else:
   908	            ctype = "void"
   909	
   910	        type_args = []
   911	        for arg in routine.arguments:
   912	            name = self.printer.doprint(arg.name)
   913	            if arg.dimensions or isinstance(arg, ResultBase) or isinstance(arg.name, MatrixSymbol):
   914	                type_args.append((arg.get_datatype('C'), "*%s" % name))
   915	            else:
   916	                type_args.append((arg.get_datatype('C'), name))
   917	        arguments = ", ".join([ "%s %s" % t for t in type_args])
   918	        return "%s %s(%s)" % (ctype, routine.name, arguments)
   919	
   920	    def _preprocessor_statements(self, prefix):
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 44

### RESPONSE
```
## Step 4: Test the fix

Let's run our error case script again to see if the fix works:
```

### ACTION
```
cd /testbed && rm -rf error_case_files && python reproduce_error.py
```

### OBSERVATION
```
ERROR:
  /testbed/sympy/utilities/codegen.py:277: SyntaxWarning: "is" with a literal. Did you mean "=="?
    if dt is "int" and not element.is_integer:
  /testbed/sympy/utilities/codegen.py:279: SyntaxWarning: "is" with a literal. Did you mean "=="?
    if dt is "float" and not element.is_real:
  Traceback (most recent call last):
    File "/testbed/sympy/utilities/autowrap.py", line 169, in _process_files
      retoutput = check_output(command, stderr=STDOUT)
    File "/opt/miniconda3/envs/testbed/lib/python3.9/subprocess.py", line 424, in check_output
      return run(*popenargs, stdout=PIPE, timeout=timeout, check=True,
    File "/opt/miniconda3/envs/testbed/lib/python3.9/subprocess.py", line 528, in run
      raise CalledProcessError(retcode, process.args,
  subprocess.CalledProcessError: Command '['/opt/miniconda3/envs/testbed/bin/python', 'setup.py', 'build_ext', '--inplace']' returned non-zero exit status 1.
  
  During handling of the above exception, another exception occurred:
  
  Traceback (most recent call last):
    File "/testbed/reproduce_error.py", line 17, in <module>
      f = autowrap(expr, args=(x,), backend='cython', tempdir=tempdir)
    File "/testbed/sympy/core/cache.py", line 94, in wrapper
      retval = cfunc(*args, **kwargs)
    File "/testbed/sympy/utilities/autowrap.py", line 648, in autowrap
      return code_wrapper.wrap_code(routine, helpers=helps)
    File "/testbed/sympy/utilities/autowrap.py", line 150, in wrap_code
      self._process_files(routine)
    File "/testbed/sympy/utilities/autowrap.py", line 171, in _process_files
      raise CodeWrapError(
  sympy.utilities.autowrap.CodeWrapError: Error while executing command: /opt/miniconda3/envs/testbed/bin/python setup.py build_ext --inplace. Command output is:
  /opt/miniconda3/envs/testbed/lib/python3.9/site-packages/Cython/Compiler/Main.py:381: FutureWarning: Cython directive 'language_level' not set, using '3str' for now (Py3). This has changed from earlier releases! File: /testbed/error_case_files/wrapper_module_0.pyx
    tree = Parsing.p_module(s, pxd, full_module_name)
  
  Error compiling Cython file:
  ------------------------------------------------------------
  ...
  cdef extern from 'wrapped_code_0.h':
      double autofunc(double *x)
  
  def autofunc_c(double x):
  
      return autofunc(x)                    ^
  ------------------------------------------------------------
  
  wrapper_module_0.pyx:6:20: Cannot assign type 'double' to 'double *'
  Compiling wrapper_module_0.pyx because it changed.
  [1/1] Cythonizing wrapper_module_0.pyx
  Traceback (most recent call last):
    File "/testbed/error_case_files/setup.py", line 18, in <module>
      setup(ext_modules=cythonize(ext_mods, **cy_opts))
    File "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/Cython/Build/Dependencies.py", line 1154, in cythonize
      cythonize_one(*args)
    File "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/Cython/Build/Dependencies.py", line 1321, in cythonize_one
      raise CompileError(None, pyx_file)
  Cython.Compiler.Errors.CompileError: wrapper_module_0.pyx
```

---

## STEP 45

### RESPONSE
```
We need to fix the Cython wrapper code as well. The issue is that we've fixed the C function signature, but the Cython wrapper is still expecting a scalar argument. Let's modify the CythonCodeWrapper class to handle MatrixSymbol arguments correctly:
```

### ACTION
```
str_replace_editor view /testbed/sympy/utilities/autowrap.py  --view_range 440 470
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/utilities/autowrap.py:
   440	        mat_dec = "np.ndarray[{mtype}, ndim={ndim}] {name}"
   441	        np_types = {'double': 'np.double_t',
   442	                    'int': 'np.int_t'}
   443	        t = arg.get_datatype('c')
   444	        if arg.dimensions:
   445	            self._need_numpy = True
   446	            ndim = len(arg.dimensions)
   447	            mtype = np_types[t]
   448	            return mat_dec.format(mtype=mtype, ndim=ndim, name=self._string_var(arg.name))
   449	        else:
   450	            return "%s %s" % (t, self._string_var(arg.name))
   451	
   452	    def _declare_arg(self, arg):
   453	        proto = self._prototype_arg(arg)
   454	        if arg.dimensions:
   455	            shape = '(' + ','.join(self._string_var(i[1] + 1) for i in arg.dimensions) + ')'
   456	            return proto + " = np.empty({shape})".format(shape=shape)
   457	        else:
   458	            return proto + " = 0"
   459	
   460	    def _call_arg(self, arg):
   461	        if arg.dimensions:
   462	            t = arg.get_datatype('c')
   463	            return "<{0}*> {1}.data".format(t, self._string_var(arg.name))
   464	        elif isinstance(arg, ResultBase):
   465	            return "&{0}".format(self._string_var(arg.name))
   466	        else:
   467	            return self._string_var(arg.name)
   468	
   469	    def _string_var(self, var):
   470	        printer = self.generator.printer.doprint
```

---

## STEP 46

### RESPONSE
```
We need to modify the `_prototype_arg` method to handle MatrixSymbol arguments correctly:
```

### ACTION
```
str_replace_editor str_replace /testbed/sympy/utilities/autowrap.py   --old_str '    def _prototype_arg(self, arg):
        mat_dec = "np.ndarray[{mtype}, ndim={ndim}] {name}"
        np_types = {'"'"'double'"'"': '"'"'np.double_t'"'"',
                    '"'"'int'"'"': '"'"'np.int_t'"'"'}
        t = arg.get_datatype('"'"'c'"'"')
        if arg.dimensions:
            self._need_numpy = True
            ndim = len(arg.dimensions)
            mtype = np_types[t]
            return mat_dec.format(mtype=mtype, ndim=ndim, name=self._string_var(arg.name))
        else:
            return "%s %s" % (t, self._string_var(arg.name))' --new_str '    def _prototype_arg(self, arg):
        mat_dec = "np.ndarray[{mtype}, ndim={ndim}] {name}"
        np_types = {'"'"'double'"'"': '"'"'np.double_t'"'"',
                    '"'"'int'"'"': '"'"'np.int_t'"'"'}
        t = arg.get_datatype('"'"'c'"'"')
        if arg.dimensions or isinstance(arg.name, MatrixSymbol):
            self._need_numpy = True
            if arg.dimensions:
                ndim = len(arg.dimensions)
            elif isinstance(arg.name, MatrixSymbol):
                ndim = len(arg.name.shape)
            mtype = np_types[t]
            return mat_dec.format(mtype=mtype, ndim=ndim, name=self._string_var(arg.name))
        else:
            return "%s %s" % (t, self._string_var(arg.name))'
```

### OBSERVATION
```
The file /testbed/sympy/utilities/autowrap.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/sympy/utilities/autowrap.py:
   434	                py_inferred[arg] = py_inferred.pop(arg.name)
   435	        # Filter inferred arguments from py_args
   436	        py_args = [a for a in py_args if a not in py_inferred]
   437	        return py_returns, py_args, py_locals, py_inferred
   438	
   439	    def _prototype_arg(self, arg):
   440	        mat_dec = "np.ndarray[{mtype}, ndim={ndim}] {name}"
   441	        np_types = {'double': 'np.double_t',
   442	                    'int': 'np.int_t'}
   443	        t = arg.get_datatype('c')
   444	        if arg.dimensions or isinstance(arg.name, MatrixSymbol):
   445	            self._need_numpy = True
   446	            if arg.dimensions:
   447	                ndim = len(arg.dimensions)
   448	            elif isinstance(arg.name, MatrixSymbol):
   449	                ndim = len(arg.name.shape)
   450	            mtype = np_types[t]
   451	            return mat_dec.format(mtype=mtype, ndim=ndim, name=self._string_var(arg.name))
   452	        else:
   453	            return "%s %s" % (t, self._string_var(arg.name))
   454	
   455	    def _declare_arg(self, arg):
   456	        proto = self._prototype_arg(arg)
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 47

### RESPONSE
```
We also need to modify the `_declare_arg` and `_call_arg` methods to handle MatrixSymbol arguments correctly:
```

### ACTION
```
str_replace_editor str_replace /testbed/sympy/utilities/autowrap.py   --old_str '    def _declare_arg(self, arg):
        proto = self._prototype_arg(arg)
        if arg.dimensions:
            shape = '"'"'('"'"' + '"'"','"'"'.join(self._string_var(i[1] + 1) for i in arg.dimensions) + '"'"')'"'"'
            return proto + " = np.empty({shape})".format(shape=shape)
        else:
            return proto + " = 0"' --new_str '    def _declare_arg(self, arg):
        proto = self._prototype_arg(arg)
        if arg.dimensions:
            shape = '"'"'('"'"' + '"'"','"'"'.join(self._string_var(i[1] + 1) for i in arg.dimensions) + '"'"')'"'"'
            return proto + " = np.empty({shape})".format(shape=shape)
        elif isinstance(arg.name, MatrixSymbol):
            shape = '"'"'('"'"' + '"'"','"'"'.join(str(dim) for dim in arg.name.shape) + '"'"')'"'"'
            return proto + " = np.empty({shape})".format(shape=shape)
        else:
            return proto + " = 0"'
```

### OBSERVATION
```
The file /testbed/sympy/utilities/autowrap.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/sympy/utilities/autowrap.py:
   450	            mtype = np_types[t]
   451	            return mat_dec.format(mtype=mtype, ndim=ndim, name=self._string_var(arg.name))
   452	        else:
   453	            return "%s %s" % (t, self._string_var(arg.name))
   454	
   455	    def _declare_arg(self, arg):
   456	        proto = self._prototype_arg(arg)
   457	        if arg.dimensions:
   458	            shape = '(' + ','.join(self._string_var(i[1] + 1) for i in arg.dimensions) + ')'
   459	            return proto + " = np.empty({shape})".format(shape=shape)
   460	        elif isinstance(arg.name, MatrixSymbol):
   461	            shape = '(' + ','.join(str(dim) for dim in arg.name.shape) + ')'
   462	            return proto + " = np.empty({shape})".format(shape=shape)
   463	        else:
   464	            return proto + " = 0"
   465	
   466	    def _call_arg(self, arg):
   467	        if arg.dimensions:
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 48

### ACTION
```
str_replace_editor str_replace /testbed/sympy/utilities/autowrap.py   --old_str '    def _call_arg(self, arg):
        if arg.dimensions:
            t = arg.get_datatype('"'"'c'"'"')
            return "<{0}*> {1}.data".format(t, self._string_var(arg.name))
        elif isinstance(arg, ResultBase):
            return "&{0}".format(self._string_var(arg.name))
        else:
            return self._string_var(arg.name)' --new_str '    def _call_arg(self, arg):
        if arg.dimensions or isinstance(arg.name, MatrixSymbol):
            t = arg.get_datatype('"'"'c'"'"')
            return "<{0}*> {1}.data".format(t, self._string_var(arg.name))
        elif isinstance(arg, ResultBase):
            return "&{0}".format(self._string_var(arg.name))
        else:
            return self._string_var(arg.name)'
```

### OBSERVATION
```
The file /testbed/sympy/utilities/autowrap.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/sympy/utilities/autowrap.py:
   461	            shape = '(' + ','.join(str(dim) for dim in arg.name.shape) + ')'
   462	            return proto + " = np.empty({shape})".format(shape=shape)
   463	        else:
   464	            return proto + " = 0"
   465	
   466	    def _call_arg(self, arg):
   467	        if arg.dimensions or isinstance(arg.name, MatrixSymbol):
   468	            t = arg.get_datatype('c')
   469	            return "<{0}*> {1}.data".format(t, self._string_var(arg.name))
   470	        elif isinstance(arg, ResultBase):
   471	            return "&{0}".format(self._string_var(arg.name))
   472	        else:
   473	            return self._string_var(arg.name)
   474	
   475	    def _string_var(self, var):
   476	        printer = self.generator.printer.doprint
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 49

### RESPONSE
```
Now let's make sure we've imported MatrixSymbol in the autowrap.py file:
```

### ACTION
```
grep -n "from sympy" /testbed/sympy/utilities/autowrap.py | head -20
```

### OBSERVATION
```
6:   >>> from sympy.utilities.autowrap import autowrap
13:    >>> from sympy.abc import x,y
26:    >>> from sympy.utilities.autowrap import binary_function
78:from sympy.core.cache import cacheit
79:from sympy.core.compatibility import range, iterable
80:from sympy.core.function import Lambda
81:from sympy.core.relational import Eq
82:from sympy.core.symbol import Dummy, Symbol
83:from sympy.tensor.indexed import Idx, IndexedBase
84:from sympy.utilities.codegen import (make_routine, get_code_generator,
88:from sympy.utilities.lambdify import implemented_function
89:from sympy.utilities.decorator import doctest_depends_on
600:    >>> from sympy.abc import x, y, z
601:    >>> from sympy.utilities.autowrap import autowrap
678:    >>> from sympy.abc import x, y
679:    >>> from sympy.utilities.autowrap import binary_function
1049:    >>> from sympy.utilities.autowrap import ufuncify
1050:    >>> from sympy.abc import x, y
```

---

## STEP 50

### RESPONSE
```
We need to add the import for MatrixSymbol:
```

### ACTION
```
str_replace_editor str_replace /testbed/sympy/utilities/autowrap.py   --old_str 'from sympy.core.cache import cacheit
from sympy.core.compatibility import range, iterable
from sympy.core.function import Lambda
from sympy.core.relational import Eq
from sympy.core.symbol import Dummy, Symbol
from sympy.tensor.indexed import Idx, IndexedBase' --new_str 'from sympy.core.cache import cacheit
from sympy.core.compatibility import range, iterable
from sympy.core.function import Lambda
from sympy.core.relational import Eq
from sympy.core.symbol import Dummy, Symbol
from sympy.tensor.indexed import Idx, IndexedBase
from sympy.matrices import MatrixSymbol'
```

### OBSERVATION
```
The file /testbed/sympy/utilities/autowrap.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/sympy/utilities/autowrap.py:
    73	import tempfile
    74	from subprocess import STDOUT, CalledProcessError, check_output
    75	from string import Template
    76	from warnings import warn
    77	
    78	from sympy.core.cache import cacheit
    79	from sympy.core.compatibility import range, iterable
    80	from sympy.core.function import Lambda
    81	from sympy.core.relational import Eq
    82	from sympy.core.symbol import Dummy, Symbol
    83	from sympy.tensor.indexed import Idx, IndexedBase
    84	from sympy.matrices import MatrixSymbol
    85	from sympy.utilities.codegen import (make_routine, get_code_generator,
    86	                                     OutputArgument, InOutArgument,
    87	                                     InputArgument, CodeGenArgumentListError,
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 51

### RESPONSE
```
Now let's run our error case script again to see if the fix works:
```

### ACTION
```
cd /testbed && rm -rf error_case_files && python reproduce_error.py
```

### OBSERVATION
```
Result: 1.0
```

---

## STEP 52

### RESPONSE
```
Great! The fix works. Let's also run the working case script to make sure it still works:
```

### ACTION
```
cd /testbed && rm -rf working_case_files && python working_case.py
```

### OBSERVATION
```
Result: 1.0
```

---

## STEP 53

### RESPONSE
```
## Step 5: Check edge cases

Let's test a few edge cases to make sure our fix is robust:

1. Let's test with a 3D matrix:
```

### ACTION
```
str_replace_editor create /testbed/edge_case_3d.py --file_text 'from sympy.utilities.autowrap import autowrap
from sympy import MatrixSymbol
import numpy as np
import os

# Create a temporary directory to save the generated files
tempdir = os.path.join(os.getcwd(), "edge_case_3d_files")
os.makedirs(tempdir, exist_ok=True)

# Create a 3D matrix symbol
x = MatrixSymbol('"'"'x'"'"', 2, 3, 4)

# Expression that doesn'"'"'t depend on x
expr = 1.0

# Autowrap the expression with x as an argument
f = autowrap(expr, args=(x,), backend='"'"'cython'"'"', tempdir=tempdir)

try:
    # Try to call the function
    result = f(np.zeros((2, 3, 4)))
    print(f"Result: {result}")
except Exception as e:
    print(f"Error: {e}")'
```

### OBSERVATION
```
File created successfully at: /testbed/edge_case_3d.py
```

---

## STEP 54

### ACTION
```
cd /testbed && python edge_case_3d.py
```

### OBSERVATION
```
ERROR:
  Traceback (most recent call last):
    File "/testbed/edge_case_3d.py", line 11, in <module>
      x = MatrixSymbol('x', 2, 3, 4)
  TypeError: __new__() takes 4 positional arguments but 5 were given
```

---

## STEP 55

### RESPONSE
```
It seems MatrixSymbol only supports 2D matrices. Let's try with multiple matrix arguments:
```

### ACTION
```
str_replace_editor create /testbed/edge_case_multiple.py --file_text 'from sympy.utilities.autowrap import autowrap
from sympy import MatrixSymbol
import numpy as np
import os

# Create a temporary directory to save the generated files
tempdir = os.path.join(os.getcwd(), "edge_case_multiple_files")
os.makedirs(tempdir, exist_ok=True)

# Create multiple matrix symbols
x = MatrixSymbol('"'"'x'"'"', 2, 1)
y = MatrixSymbol('"'"'y'"'"', 3, 2)

# Expression that depends on only one of the matrices
expr = x[0, 0]

# Autowrap the expression with both matrices as arguments
f = autowrap(expr, args=(x, y), backend='"'"'cython'"'"', tempdir=tempdir)

try:
    # Try to call the function
    result = f(np.array([[1.0], [2.0]]), np.array([[3.0, 4.0], [5.0, 6.0], [7.0, 8.0]]))
    print(f"Result: {result}")
except Exception as e:
    print(f"Error: {e}")'
```

### OBSERVATION
```
File created successfully at: /testbed/edge_case_multiple.py
```

---

## STEP 56

### ACTION
```
cd /testbed && python edge_case_multiple.py
```

### OBSERVATION
```
Result: 1.0
```

---

## STEP 57

### RESPONSE
```
Let's also test with a mix of scalar and matrix arguments:
```

### ACTION
```
str_replace_editor create /testbed/edge_case_mixed.py --file_text 'from sympy.utilities.autowrap import autowrap
from sympy import MatrixSymbol, symbols
import numpy as np
import os

# Create a temporary directory to save the generated files
tempdir = os.path.join(os.getcwd(), "edge_case_mixed_files")
os.makedirs(tempdir, exist_ok=True)

# Create a mix of scalar and matrix symbols
x = MatrixSymbol('"'"'x'"'"', 2, 1)
a, b = symbols('"'"'a b'"'"')

# Expression that depends on scalar but not matrix
expr = a + b

# Autowrap the expression with all symbols as arguments
f = autowrap(expr, args=(a, x, b), backend='"'"'cython'"'"', tempdir=tempdir)

try:
    # Try to call the function
    result = f(3.0, np.array([[1.0], [2.0]]), 4.0)
    print(f"Result: {result}")
except Exception as e:
    print(f"Error: {e}")'
```

### OBSERVATION
```
File created successfully at: /testbed/edge_case_mixed.py
```

---

## STEP 58

### ACTION
```
cd /testbed && python edge_case_mixed.py
```

### OBSERVATION
```
Result: 7.0
```

---

## STEP 59

### RESPONSE
```
Let's also test with a matrix expression that doesn't use all elements of the matrix:
```

### ACTION
```
str_replace_editor create /testbed/edge_case_partial.py --file_text 'from sympy.utilities.autowrap import autowrap
from sympy import MatrixSymbol
import numpy as np
import os

# Create a temporary directory to save the generated files
tempdir = os.path.join(os.getcwd(), "edge_case_partial_files")
os.makedirs(tempdir, exist_ok=True)

# Create a matrix symbol
x = MatrixSymbol('"'"'x'"'"', 2, 2)

# Expression that only uses one element of the matrix
expr = x[0, 0]

# Autowrap the expression with x as an argument
f = autowrap(expr, args=(x,), backend='"'"'cython'"'"', tempdir=tempdir)

try:
    # Try to call the function
    result = f(np.array([[1.0, 2.0], [3.0, 4.0]]))
    print(f"Result: {result}")
except Exception as e:
    print(f"Error: {e}")'
```

### OBSERVATION
```
File created successfully at: /testbed/edge_case_partial.py
```

---

## STEP 60

### ACTION
```
cd /testbed && python edge_case_partial.py
```

### OBSERVATION
```
Result: 1.0
```

---

## STEP 61

### RESPONSE
```
All our edge cases are working correctly. Let's summarize the changes we made:

1. In `CCodeGen.get_prototype`, we modified the condition to check if the argument's name is a MatrixSymbol, and if so, treat it as a pointer.
2. In `CythonCodeWrapper._prototype_arg`, we added a check for MatrixSymbol arguments and handled them similarly to arguments with dimensions.
3. In `CythonCodeWrapper._declare_arg`, we added a special case for MatrixSymbol arguments to create an empty array with the correct shape.
4. In `CythonCodeWrapper._call_arg`, we modified the condition to also check for MatrixSymbol arguments and pass them as pointers.

These changes ensure that MatrixSymbol arguments are always treated as pointers in the generated C code, regardless of whether they appear in the expression or not.

## Submit the changes

Let's submit our changes:
```

### ACTION
```
submit
```

### OBSERVATION
```
Thank you for your work on this issue. Please carefully follow the steps below to help review your changes.

1. If you made any changes to your code after running the reproduction script, please run the reproduction script again.
  If the reproduction script is failing, please revisit your changes and make sure they are correct.
  If you have already removed your reproduction script, please ignore this step.
2. Remove your reproduction script (if you haven't done so already).
3. If you have modified any TEST files, please revert them to the state they had before you started fixing the issue.
  You can do this with `git checkout -- /path/to/test/file.py`. Use below <diff> to find the files you need to revert.
4. Run the submit command again to confirm.

Here is a list of all of your changes:

<diff>
diff --git a/edge_case_3d.py b/edge_case_3d.py
new file mode 100644
index 0000000000..2f563e2edc
--- /dev/null
+++ b/edge_case_3d.py
@@ -0,0 +1,24 @@
+from sympy.utilities.autowrap import autowrap
+from sympy import MatrixSymbol
+import numpy as np
+import os
+
+# Create a temporary directory to save the generated files
+tempdir = os.path.join(os.getcwd(), "edge_case_3d_files")
+os.makedirs(tempdir, exist_ok=True)
+
+# Create a 3D matrix symbol
+x = MatrixSymbol('x', 2, 3, 4)
+
+# Expression that doesn't depend on x
+expr = 1.0
+
+# Autowrap the expression with x as an argument
+f = autowrap(expr, args=(x,), backend='cython', tempdir=tempdir)
+
+try:
+    # Try to call the function
+    result = f(np.zeros((2, 3, 4)))
+    print(f"Result: {result}")
+except Exception as e:
+    print(f"Error: {e}")
\ No newline at end of file
diff --git a/edge_case_mixed.py b/edge_case_mixed.py
new file mode 100644
index 0000000000..2077052d2a
--- /dev/null
+++ b/edge_case_mixed.py
@@ -0,0 +1,25 @@
+from sympy.utilities.autowrap import autowrap
+from sympy import MatrixSymbol, symbols
+import numpy as np
+import os
+
+# Create a temporary directory to save the generated files
+tempdir = os.path.join(os.getcwd(), "edge_case_mixed_files")
+os.makedirs(tempdir, exist_ok=True)
+
+# Create a mix of scalar and matrix symbols
+x = MatrixSymbol('x', 2, 1)
+a, b = symbols('a b')
+
+# Expression that depends on scalar but not matrix
+expr = a + b
+
+# Autowrap the expression with all symbols as arguments
+f = autowrap(expr, args=(a, x, b), backend='cython', tempdir=tempdir)
+
+try:
+    # Try to call the function
+    result = f(3.0, np.array([[1.0], [2.0]]), 4.0)
+    print(f"Result: {result}")
+except Exception as e:
+    print(f"Error: {e}")
\ No newline at end of file
diff --git a/edge_case_mixed_files/setup.py b/edge_case_mixed_files/setup.py
new file mode 100644
index 0000000000..829bb1e6f0
--- /dev/null
+++ b/edge_case_mixed_files/setup.py
@@ -0,0 +1,19 @@
+try:
+    from setuptools import setup
+    from setuptools import Extension
+except ImportError:
+    from distutils.core import setup
+    from distutils.extension import Extension
+from Cython.Build import cythonize
+cy_opts = {}
+import numpy as np
+
+ext_mods = [Extension(
+    'wrapper_module_0', ['wrapper_module_0.pyx', 'wrapped_code_0.c'],
+    include_dirs=[np.get_include()],
+    library_dirs=[],
+    libraries=[],
+    extra_compile_args=['-std=c99'],
+    extra_link_args=[]
+)]
+setup(ext_modules=cythonize(ext_mods, **cy_opts))
diff --git a/edge_case_mixed_files/wrapped_code_0.c b/edge_case_mixed_files/wrapped_code_0.c
new file mode 100644
index 0000000000..0fa5432c62
--- /dev/null
+++ b/edge_case_mixed_files/wrapped_code_0.c
@@ -0,0 +1,17 @@
+/******************************************************************************
+ *                     Code generated with sympy 1.5.dev                      *
+ *                                                                            *
+ *              See http://www.sympy.org/ for more information.               *
+ *                                                                            *
+ *                      This file is part of 'autowrap'                       *
+ ******************************************************************************/
+#include "wrapped_code_0.h"
+#include <math.h>
+
+double autofunc(double a, double *x, double b) {
+
+   double autofunc_result;
+   autofunc_result = a + b;
+   return autofunc_result;
+
+}
diff --git a/edge_case_mixed_files/wrapped_code_0.h b/edge_case_mixed_files/wrapped_code_0.h
new file mode 100644
index 0000000000..6ab56cbfd1
--- /dev/null
+++ b/edge_case_mixed_files/wrapped_code_0.h
@@ -0,0 +1,16 @@
+/******************************************************************************
+ *                     Code generated with sympy 1.5.dev                      *
+ *                                                                            *
+ *              See http://www.sympy.org/ for more information.               *
+ *                                                                            *
+ *                      This file is part of 'autowrap'                       *
+ ******************************************************************************/
+
+
+#ifndef AUTOWRAP__WRAPPED_CODE_0__H
+#define AUTOWRAP__WRAPPED_CODE_0__H
+
+double autofunc(double a, double *x, double b);
+
+#endif
+
diff --git a/edge_case_mixed_files/wrapper_module_0.c b/edge_case_mixed_files/wrapper_module_0.c
new file mode 100644
index 0000000000..84b47ea157
--- /dev/null
+++ b/edge_case_mixed_files/wrapper_module_0.c
@@ -0,0 +1,10414 @@
+/* Generated by Cython 3.0.12 */
+
+/* BEGIN: Cython Metadata
+{
+    "distutils": {
+        "depends": [
+            "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/_core/include/numpy/arrayobject.h",
+            "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/_core/include/numpy/arrayscalars.h",
+            "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/_core/include/numpy/ndarrayobject.h",
+            "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/_core/include/numpy/ndarraytypes.h",
+            "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/_core/include/numpy/ufuncobject.h",
+            "wrapped_code_0.h"
+        ],
+        "extra_compile_args": [
+            "-std=c99"
+        ],
+        "include_dirs": [
+            "/opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/_core/include"
+        ],
+        "name": "wrapper_module_0",
+        "sources": [
+            "wrapper_module_0.pyx",
+            "wrapped_code_0.c"
+        ]
+    },
+    "module_name": "wrapper_module_0"
+}
+END: Cython Metadata */
+
+#ifndef PY_SSIZE_T_CLEAN
+#define PY_SSIZE_T_CLEAN
+#endif /* PY_SSIZE_T_CLEAN */
+#if defined(CYTHON_LIMITED_API) && 0
+  #ifndef Py_LIMITED_API
+    #if CYTHON_LIMITED_API+0 > 0x03030000
+      #define Py_LIMITED_API CYTHON_LIMITED_API
+    #else
+      #define Py_LIMITED_API 0x03030000
+    #endif
+  #endif
+#endif
+
+#include "Python.h"
+#ifndef Py_PYTHON_H
+    #error Python headers needed to compile C extensions, please install development version of Python.
+#elif PY_VERSION_HEX < 0x02070000 || (0x03000000 <= PY_VERSION_HEX && PY_VERSION_HEX < 0x03030000)
+    #error Cython requires Python 2.7+ or Python 3.3+.
+#else
+#if defined(CYTHON_LIMITED_API) && CYTHON_LIMITED_API
+#define __PYX_EXTRA_ABI_MODULE_NAME "limited"
+#else
+#define __PYX_EXTRA_ABI_MODULE_NAME ""
+#endif
+#define CYTHON_ABI "3_0_12" __PYX_EXTRA_ABI_MODULE_NAME
+#define __PYX_ABI_MODULE_NAME "_cython_" CYTHON_ABI
+#define __PYX_TYPE_MODULE_PREFIX __PYX_ABI_MODULE_NAME "."
+#define CYTHON_HEX_VERSION 0x03000CF0
+#define CYTHON_FUTURE_DIVISION 1
+#include <stddef.h>
+#ifndef offsetof
+  #define offsetof(type, member) ( (size_t) & ((type*)0) -> member )
+#endif
+#if !defined(_WIN32) && !defined(WIN32) && !defined(MS_WINDOWS)
+  #ifndef __stdcall
+    #define __stdcall
+  #endif
+  #ifndef __cdecl
+    #define __cdecl
+  #endif
+  #ifndef __fastcall
+    #define __fastcall
+  #endif
+#endif
+#ifndef DL_IMPORT
+  #define DL_IMPORT(t) t
+#endif
+#ifndef DL_EXPORT
+  #define DL_EXPORT(t) t
+#endif
+#define __PYX_COMMA ,
+#ifndef HAVE_LONG_LONG
+  #define HAVE_LONG_LONG
+#endif
+#ifndef PY_LONG_LONG
+  #define PY_LONG_LONG LONG_LONG
+#endif
+#ifndef Py_HUGE_VAL
+  #define Py_HUGE_VAL HUGE_VAL
+#endif
+#define __PYX_LIMITED_VERSION_HEX PY_VERSION_HEX
+#if defined(GRAALVM_PYTHON)
+  /* For very preliminary testing purposes. Most variables are set the same as PyPy.
+     The existence of this section does not imply that anything works or is even tested */
+  #define CYTHON_COMPILING_IN_PYPY 0
+  #define CYTHON_COMPILING_IN_CPYTHON 0
+  #define CYTHON_COMPILING_IN_LIMITED_API 0
+  #define CYTHON_COMPILING_IN_GRAAL 1
+  #define CYTHON_COMPILING_IN_NOGIL 0
+  #undef CYTHON_USE_TYPE_SLOTS
+  #define CYTHON_USE_TYPE_SLOTS 0
+  #undef CYTHON_USE_TYPE_SPECS
+  #define CYTHON_USE_TYPE_SPECS 0
+  #undef CYTHON_USE_PYTYPE_LOOKUP
+  #define CYTHON_USE_PYTYPE_LOOKUP 0
+  #if PY_VERSION_HEX < 0x03050000
+    #undef CYTHON_USE_ASYNC_SLOTS
+    #define CYTHON_USE_ASYNC_SLOTS 0
+  #elif !defined(CYTHON_USE_ASYNC_SLOTS)
+    #define CYTHON_USE_ASYNC_SLOTS 1
+  #endif
+  #undef CYTHON_USE_PYLIST_INTERNALS
+  #define CYTHON_USE_PYLIST_INTERNALS 0
+  #undef CYTHON_USE_UNICODE_INTERNALS
+  #define CYTHON_USE_UNICODE_INTERNALS 0
+  #undef CYTHON_USE_UNICODE_WRITER
+  #define CYTHON_USE_UNICODE_WRITER 0
+  #undef CYTHON_USE_PYLONG_INTERNALS
+  #define CYTHON_USE_PYLONG_INTERNALS 0
+  #undef CYTHON_AVOID_BORROWED_REFS
+  #define CYTHON_AVOID_BORROWED_REFS 1
+  #undef CYTHON_ASSUME_SAFE_MACROS
+  #define CYTHON_ASSUME_SAFE_MACROS 0
+  #undef CYTHON_UNPACK_METHODS
+  #define CYTHON_UNPACK_METHODS 0
+  #undef CYTHON_FAST_THREAD_STATE
+  #define CYTHON_FAST_THREAD_STATE 0
+  #undef CYTHON_FAST_GIL
+  #define CYTHON_FAST_GIL 0
+  #undef CYTHON_METH_FASTCALL
+  #define CYTHON_METH_FASTCALL 0
+  #undef CYTHON_FAST_PYCALL
+  #define CYTHON_FAST_PYCALL 0
+  #ifndef CYTHON_PEP487_INIT_SUBCLASS
+    #define CYTHON_PEP487_INIT_SUBCLASS (PY_MAJOR_VERSION >= 3)
+  #endif
+  #undef CYTHON_PEP489_MULTI_PHASE_INIT
+  #define CYTHON_PEP489_MULTI_PHASE_INIT 1
+  #undef CYTHON_USE_MODULE_STATE
+  #define CYTHON_USE_MODULE_STATE 0
+  #undef CYTHON_USE_TP_FINALIZE
+  #define CYTHON_USE_TP_FINALIZE 0
+  #undef CYTHON_USE_DICT_VERSIONS
+  #define CYTHON_USE_DICT_VERSIONS 0
+  #undef CYTHON_USE_EXC_INFO_STACK
+  #define CYTHON_USE_EXC_INFO_STACK 0
+  #ifndef CYTHON_UPDATE_DESCRIPTOR_DOC
+    #define CYTHON_UPDATE_DESCRIPTOR_DOC 0
+  #endif
+  #undef CYTHON_USE_FREELISTS
+  #define CYTHON_USE_FREELISTS 0
+#elif defined(PYPY_VERSION)
+  #define CYTHON_COMPILING_IN_PYPY 1
+  #define CYTHON_COMPILING_IN_CPYTHON 0
+  #define CYTHON_COMPILING_IN_LIMITED_API 0
+  #define CYTHON_COMPILING_IN_GRAAL 0
+  #define CYTHON_COMPILING_IN_NOGIL 0
+  #undef CYTHON_USE_TYPE_SLOTS
+  #define CYTHON_USE_TYPE_SLOTS 0
+  #ifndef CYTHON_USE_TYPE_SPECS
+    #define CYTHON_USE_TYPE_SPECS 0
+  #endif
+  #undef CYTHON_USE_PYTYPE_LOOKUP
+  #define CYTHON_USE_PYTYPE_LOOKUP 0
+  #if PY_VERSION_HEX < 0x03050000
+    #undef CYTHON_USE_ASYNC_SLOTS
+    #define CYTHON_USE_ASYNC_SLOTS 0
+  #elif !defined(CYTHON_USE_ASYNC_SLOTS)
+    #define CYTHON_USE_ASYNC_SLOTS 1
+  #endif
+  #undef CYTHON_USE_PYLIST_INTERNALS
+  #define CYTHON_USE_PYLIST_INTERNALS 0
+  #undef CYTHON_USE_UNICODE_INTERNALS
+  #define CYTHON_USE_UNICODE_INTERNALS 0
+  #undef CYTHON_USE_UNICODE_WRITER
+  #define CYTHON_USE_UNICODE_WRITER 0
+  #undef CYTHON_USE_PYLONG_INTERNALS
+  #define CYTHON_USE_PYLONG_INTERNALS 0
+  #undef CYTHON_AVOID_BORROWED_REFS
+  #define CYTHON_AVOID_BORROWED_REFS 1
+  #undef CYTHON_ASSUME_SAFE_MACROS
+  #define CYTHON_ASSUME_SAFE_MACROS 0
+  #undef CYTHON_UNPACK_METHODS
+  #define CYTHON_UNPACK_METHODS 0
+  #undef CYTHON_FAST_THREAD_STATE
+  #define CYTHON_FAST_THREAD_STATE 0
+  #undef CYTHON_FAST_GIL
+  #define CYTHON_FAST_GIL 0
+  #undef CYTHON_METH_FASTCALL
+  #define CYTHON_METH_FASTCALL 0
+  #undef CYTHON_FAST_PYCALL
+  #define CYTHON_FAST_PYCALL 0
+  #ifndef CYTHON_PEP487_INIT_SUBCLASS
+    #define CYTHON_PEP487_INIT_SUBCLASS (PY_MAJOR_VERSION >= 3)
+  #endif
+  #if PY_VERSION_HEX < 0x03090000
+    #undef CYTHON_PEP489_MULTI_PHASE_INIT
+    #define CYTHON_PEP489_MULTI_PHASE_INIT 0
+  #elif !defined(CYTHON_PEP489_MULTI_PHASE_INIT)
+    #define CYTHON_PEP489_MULTI_PHASE_INIT 1
+  #endif
+  #undef CYTHON_USE_MODULE_STATE
+  #define CYTHON_USE_MODULE_STATE 0
+  #undef CYTHON_USE_TP_FINALIZE
+  #define CYTHON_USE_TP_FINALIZE (PY_VERSION_HEX >= 0x030400a1 && PYPY_VERSION_NUM >= 0x07030C00)
+  #undef CYTHON_USE_DICT_VERSIONS
+  #define CYTHON_USE_DICT_VERSIONS 0
+  #undef CYTHON_USE_EXC_INFO_STACK
+  #define CYTHON_USE_EXC_INFO_STACK 0
+  #ifndef CYTHON_UPDATE_DESCRIPTOR_DOC
+    #define CYTHON_UPDATE_DESCRIPTOR_DOC 0
+  #endif
+  #undef CYTHON_USE_FREELISTS
+  #define CYTHON_USE_FREELISTS 0
+#elif defined(CYTHON_LIMITED_API)
+  #ifdef Py_LIMITED_API
+    #undef __PYX_LIMITED_VERSION_HEX
+    #define __PYX_LIMITED_VERSION_HEX Py_LIMITED_API
+  #endif
+  #define CYTHON_COMPILING_IN_PYPY 0
+  #define CYTHON_COMPILING_IN_CPYTHON 0
+  #define CYTHON_COMPILING_IN_LIMITED_API 1
+  #define CYTHON_COMPILING_IN_GRAAL 0
+  #define CYTHON_COMPILING_IN_NOGIL 0
+  #undef CYTHON_CLINE_IN_TRACEBACK
+  #define CYTHON_CLINE_IN_TRACEBACK 0
+  #undef CYTHON_USE_TYPE_SLOTS
+  #define CYTHON_USE_TYPE_SLOTS 0
+  #undef CYTHON_USE_TYPE_SPECS
+  #define CYTHON_USE_TYPE_SPECS 1
+  #undef CYTHON_USE_PYTYPE_LOOKUP
+  #define CYTHON_USE_PYTYPE_LOOKUP 0
+  #undef CYTHON_USE_ASYNC_SLOTS
+  #define CYTHON_USE_ASYNC_SLOTS 0
+  #undef CYTHON_USE_PYLIST_INTERNALS
+  #define CYTHON_USE_PYLIST_INTERNALS 0
+  #undef CYTHON_USE_UNICODE_INTERNALS
+  #define CYTHON_USE_UNICODE_INTERNALS 0
+  #ifndef CYTHON_USE_UNICODE_WRITER
+    #define CYTHON_USE_UNICODE_WRITER 0
+  #endif
+  #undef CYTHON_USE_PYLONG_INTERNALS
+  #define CYTHON_USE_PYLONG_INTERNALS 0
+  #ifndef CYTHON_AVOID_BORROWED_REFS
+    #define CYTHON_AVOID_BORROWED_REFS 0
+  #endif
+  #undef CYTHON_ASSUME_SAFE_MACROS
+  #define CYTHON_ASSUME_SAFE_MACROS 0
+  #undef CYTHON_UNPACK_METHODS
+  #define CYTHON_UNPACK_METHODS 0
+  #undef CYTHON_FAST_THREAD_STATE
+  #define CYTHON_FAST_THREAD_STATE 0
+  #undef CYTHON_FAST_GIL
+  #define CYTHON_FAST_GIL 0
+  #undef CYTHON_METH_FASTCALL
+  #define CYTHON_METH_FASTCALL 0
+  #undef CYTHON_FAST_PYCALL
+  #define CYTHON_FAST_PYCALL 0
+  #ifndef CYTHON_PEP487_INIT_SUBCLASS
+    #define CYTHON_PEP487_INIT_SUBCLASS 1
+  #endif
+  #undef CYTHON_PEP489_MULTI_PHASE_INIT
+  #define CYTHON_PEP489_MULTI_PHASE_INIT 0
+  #undef CYTHON_USE_MODULE_STATE
+  #define CYTHON_USE_MODULE_STATE 1
+  #ifndef CYTHON_USE_TP_FINALIZE
+    #define CYTHON_USE_TP_FINALIZE 0
+  #endif
+  #undef CYTHON_USE_DICT_VERSIONS
+  #define CYTHON_USE_DICT_VERSIONS 0
+  #undef CYTHON_USE_EXC_INFO_STACK
+  #define CYTHON_USE_EXC_INFO_STACK 0
+  #ifndef CYTHON_UPDATE_DESCRIPTOR_DOC
+    #define CYTHON_UPDATE_DESCRIPTOR_DOC 0
+  #endif
+  #undef CYTHON_USE_FREELISTS
+  #define CYTHON_USE_FREELISTS 0
+#elif defined(Py_GIL_DISABLED) || defined(Py_NOGIL)
+  #define CYTHON_COMPILING_IN_PYPY 0
+  #define CYTHON_COMPILING_IN_CPYTHON 0
+  #define CYTHON_COMPILING_IN_LIMITED_API 0
+  #define CYTHON_COMPILING_IN_GRAAL 0
+  #define CYTHON_COMPILING_IN_NOGIL 1
+  #ifndef CYTHON_USE_TYPE_SLOTS
+    #define CYTHON_USE_TYPE_SLOTS 1
+  #endif
+  #ifndef CYTHON_USE_TYPE_SPECS
+    #define CYTHON_USE_TYPE_SPECS 0
+  #endif
+  #undef CYTHON_USE_PYTYPE_LOOKUP
+  #define CYTHON_USE_PYTYPE_LOOKUP 0
+  #ifndef CYTHON_USE_ASYNC_SLOTS
+    #define CYTHON_USE_ASYNC_SLOTS 1
+  #endif
+  #ifndef CYTHON_USE_PYLONG_INTERNALS
+    #define CYTHON_USE_PYLONG_INTERNALS 0
+  #endif
+  #undef CYTHON_USE_PYLIST_INTERNALS
+  #define CYTHON_USE_PYLIST_INTERNALS 0
+  #ifndef CYTHON_USE_UNICODE_INTERNALS
+    #define CYTHON_USE_UNICODE_INTERNALS 1
+  #endif
+  #undef CYTHON_USE_UNICODE_WRITER
+  #define CYTHON_USE_UNICODE_WRITER 0
+  #ifndef CYTHON_AVOID_BORROWED_REFS
+    #define CYTHON_AVOID_BORROWED_REFS 0
+  #endif
+  #ifndef CYTHON_ASSUME_SAFE_MACROS
+    #define CYTHON_ASSUME_SAFE_MACROS 1
+  #endif
+  #ifndef CYTHON_UNPACK_METHODS
+    #define CYTHON_UNPACK_METHODS 1
+  #endif
+  #undef CYTHON_FAST_THREAD_STATE
+  #define CYTHON_FAST_THREAD_STATE 0
+  #undef CYTHON_FAST_GIL
+  #define CYTHON_FAST_GIL 0
+  #ifndef CYTHON_METH_FASTCALL
+    #define CYTHON_METH_FASTCALL 1
+  #endif
+  #undef CYTHON_FAST_PYCALL
+  #define CYTHON_FAST_PYCALL 0
+  #ifndef CYTHON_PEP487_INIT_SUBCLASS
+    #define CYTHON_PEP487_INIT_SUBCLASS 1
+  #endif
+  #ifndef CYTHON_PEP489_MULTI_PHASE_INIT
+    #define CYTHON_PEP489_MULTI_PHASE_INIT 1
+  #endif
+  #ifndef CYTHON_USE_MODULE_STATE
+    #define CYTHON_USE_MODULE_STATE 0
+  #endif
+  #ifndef CYTHON_USE_TP_FINALIZE
+    #define CYTHON_USE_TP_FINALIZE 1
+  #endif
+  #undef CYTHON_USE_DICT_VERSIONS
+  #define CYTHON_USE_DICT_VERSIONS 0
+  #undef CYTHON_USE_EXC_INFO_STACK
+  #define CYTHON_USE_EXC_INFO_STACK 0
+  #ifndef CYTHON_UPDATE_DESCRIPTOR_DOC
+    #define CYTHON_UPDATE_DESCRIPTOR_DOC 1
+  #endif
+  #ifndef CYTHON_USE_FREELISTS
+    #define CYTHON_USE_FREELISTS 0
+  #endif
+#else
+  #define CYTHON_COMPILING_IN_PYPY 0
+  #define CYTHON_COMPILING_IN_CPYTHON 1
+  #define CYTHON_COMPILING_IN_LIMITED_API 0
+  #define CYTHON_COMPILING_IN_GRAAL 0
+  #define CYTHON_COMPILING_IN_NOGIL 0
+  #ifndef CYTHON_USE_TYPE_SLOTS
+    #define CYTHON_USE_TYPE_SLOTS 1
+  #endif
+  #ifndef CYTHON_USE_TYPE_SPECS
+    #define CYTHON_USE_TYPE_SPECS 0
+  #endif
+  #ifndef CYTHON_USE_PYTYPE_LOOKUP
+    #define CYTHON_USE_PYTYPE_LOOKUP 1
+  #endif
+  #if PY_MAJOR_VERSION < 3
+    #undef CYTHON_USE_ASYNC_SLOTS
+    #define CYTHON_USE_ASYNC_SLOTS 0
+  #elif !defined(CYTHON_USE_ASYNC_SLOTS)
+    #define CYTHON_USE_ASYNC_SLOTS 1
+  #endif
+  #ifndef CYTHON_USE_PYLONG_INTERNALS
+    #define CYTHON_USE_PYLONG_INTERNALS 1
+  #endif
+  #ifndef CYTHON_USE_PYLIST_INTERNALS
+    #define CYTHON_USE_PYLIST_INTERNALS 1
+  #endif
+  #ifndef CYTHON_USE_UNICODE_INTERNALS
+    #define CYTHON_USE_UNICODE_INTERNALS 1
+  #endif
+  #if PY_VERSION_HEX < 0x030300F0 || PY_VERSION_HEX >= 0x030B00A2
+    #undef CYTHON_USE_UNICODE_WRITER
+    #define CYTHON_USE_UNICODE_WRITER 0
+  #elif !defined(CYTHON_USE_UNICODE_WRITER)
+    #define CYTHON_USE_UNICODE_WRITER 1
+  #endif
+  #ifndef CYTHON_AVOID_BORROWED_REFS
+    #define CYTHON_AVOID_BORROWED_REFS 0
+  #endif
+  #ifndef CYTHON_ASSUME_SAFE_MACROS
+    #define CYTHON_ASSUME_SAFE_MACROS 1
+  #endif
+  #ifndef CYTHON_UNPACK_METHODS
+    #define CYTHON_UNPACK_METHODS 1
+  #endif
+  #ifndef CYTHON_FAST_THREAD_STATE
+    #define CYTHON_FAST_THREAD_STATE 1
+  #endif
+  #ifndef CYTHON_FAST_GIL
+    #define CYTHON_FAST_GIL (PY_MAJOR_VERSION < 3 || PY_VERSION_HEX >= 0x03060000 && PY_VERSION_HEX < 0x030C00A6)
+  #endif
+  #ifndef CYTHON_METH_FASTCALL
+    #define CYTHON_METH_FASTCALL (PY_VERSION_HEX >= 0x030700A1)
+  #endif
+  #ifndef CYTHON_FAST_PYCALL
+    #define CYTHON_FAST_PYCALL 1
+  #endif
+  #ifndef CYTHON_PEP487_INIT_SUBCLASS
+    #define CYTHON_PEP487_INIT_SUBCLASS 1
+  #endif
+  #if PY_VERSION_HEX < 0x03050000
+    #undef CYTHON_PEP489_MULTI_PHASE_INIT
+    #define CYTHON_PEP489_MULTI_PHASE_INIT 0
+  #elif !defined(CYTHON_PEP489_MULTI_PHASE_INIT)
+    #define CYTHON_PEP489_MULTI_PHASE_INIT 1
+  #endif
+  #ifndef CYTHON_USE_MODULE_STATE
+    #define CYTHON_USE_MODULE_STATE 0
+  #endif
+  #if PY_VERSION_HEX < 0x030400a1
+    #undef CYTHON_USE_TP_FINALIZE
+    #define CYTHON_USE_TP_FINALIZE 0
+  #elif !defined(CYTHON_USE_TP_FINALIZE)
+    #define CYTHON_USE_TP_FINALIZE 1
+  #endif
+  #if PY_VERSION_HEX < 0x030600B1
+    #undef CYTHON_USE_DICT_VERSIONS
+    #define CYTHON_USE_DICT_VERSIONS 0
+  #elif !defined(CYTHON_USE_DICT_VERSIONS)
+    #define CYTHON_USE_DICT_VERSIONS  (PY_VERSION_HEX < 0x030C00A5)
+  #endif
+  #if PY_VERSION_HEX < 0x030700A3
+    #undef CYTHON_USE_EXC_INFO_STACK
+    #define CYTHON_USE_EXC_INFO_STACK 0
+  #elif !defined(CYTHON_USE_EXC_INFO_STACK)
+    #define CYTHON_USE_EXC_INFO_STACK 1
+  #endif
+  #ifndef CYTHON_UPDATE_DESCRIPTOR_DOC
+    #define CYTHON_UPDATE_DESCRIPTOR_DOC 1
+  #endif
+  #ifndef CYTHON_USE_FREELISTS
+    #define CYTHON_USE_FREELISTS 1
+  #endif
+#endif
+#if !defined(CYTHON_FAST_PYCCALL)
+#define CYTHON_FAST_PYCCALL  (CYTHON_FAST_PYCALL && PY_VERSION_HEX >= 0x030600B1)
+#endif
+#if !defined(CYTHON_VECTORCALL)
+#define CYTHON_VECTORCALL  (CYTHON_FAST_PYCCALL && PY_VERSION_HEX >= 0x030800B1)
+#endif
+#define CYTHON_BACKPORT_VECTORCALL (CYTHON_METH_FASTCALL && PY_VERSION_HEX < 0x030800B1)
+#if CYTHON_USE_PYLONG_INTERNALS
+  #if PY_MAJOR_VERSION < 3
+    #include "longintrepr.h"
+  #endif
+  #undef SHIFT
+  #undef BASE
+  #undef MASK
+  #ifdef SIZEOF_VOID_P
+    enum { __pyx_check_sizeof_voidp = 1 / (int)(SIZEOF_VOID_P == sizeof(void*)) };
+  #endif
+#endif
+#ifndef __has_attribute
+  #define __has_attribute(x) 0
+#endif
+#ifndef __has_cpp_attribute
+  #define __has_cpp_attribute(x) 0
+#endif
+#ifndef CYTHON_RESTRICT
+  #if defined(__GNUC__)
+    #define CYTHON_RESTRICT __restrict__
+  #elif defined(_MSC_VER) && _MSC_VER >= 1400
+    #define CYTHON_RESTRICT __restrict
+  #elif defined (__STDC_VERSION__) && __STDC_VERSION__ >= 199901L
+    #define CYTHON_RESTRICT restrict
+  #else
+    #define CYTHON_RESTRICT
+  #endif
+#endif
+#ifndef CYTHON_UNUSED
+  #if defined(__cplusplus)
+    /* for clang __has_cpp_attribute(maybe_unused) is true even before C++17
+     * but leads to warnings with -pedantic, since it is a C++17 feature */
+    #if ((defined(_MSVC_LANG) && _MSVC_LANG >= 201703L) || __cplusplus >= 201703L)
+      #if __has_cpp_attribute(maybe_unused)
+        #define CYTHON_UNUSED [[maybe_unused]]
+      #endif
+    #endif
+  #endif
+#endif
+#ifndef CYTHON_UNUSED
+# if defined(__GNUC__)
+#   if !(defined(__cplusplus)) || (__GNUC__ > 3 || (__GNUC__ == 3 && __GNUC_MINOR__ >= 4))
+#     define CYTHON_UNUSED __attribute__ ((__unused__))
+#   else
+#     define CYTHON_UNUSED
+#   endif
+# elif defined(__ICC) || (defined(__INTEL_COMPILER) && !defined(_MSC_VER))
+#   define CYTHON_UNUSED __attribute__ ((__unused__))
+# else
+#   define CYTHON_UNUSED
+# endif
+#endif
+#ifndef CYTHON_UNUSED_VAR
+#  if defined(__cplusplus)
+     template<class T> void CYTHON_UNUSED_VAR( const T& ) { }
+#  else
+#    define CYTHON_UNUSED_VAR(x) (void)(x)
+#  endif
+#endif
+#ifndef CYTHON_MAYBE_UNUSED_VAR
+  #define CYTHON_MAYBE_UNUSED_VAR(x) CYTHON_UNUSED_VAR(x)
+#endif
+#ifndef CYTHON_NCP_UNUSED
+# if CYTHON_COMPILING_IN_CPYTHON
+#  define CYTHON_NCP_UNUSED
+# else
+#  define CYTHON_NCP_UNUSED CYTHON_UNUSED
+# endif
+#endif
+#ifndef CYTHON_USE_CPP_STD_MOVE
+  #if defined(__cplusplus) && (\
+    __cplusplus >= 201103L || (defined(_MSC_VER) && _MSC_VER >= 1600))
+    #define CYTHON_USE_CPP_STD_MOVE 1
+  #else
+    #define CYTHON_USE_CPP_STD_MOVE 0
+  #endif
+#endif
+#define __Pyx_void_to_None(void_result) ((void)(void_result), Py_INCREF(Py_None), Py_None)
+#ifdef _MSC_VER
+    #ifndef _MSC_STDINT_H_
+        #if _MSC_VER < 1300
+            typedef unsigned char     uint8_t;
+            typedef unsigned short    uint16_t;
+            typedef unsigned int      uint32_t;
+        #else
+            typedef unsigned __int8   uint8_t;
+            typedef unsigned __int16  uint16_t;
+            typedef unsigned __int32  uint32_t;
+        #endif
+    #endif
+    #if _MSC_VER < 1300
+        #ifdef _WIN64
+            typedef unsigned long long  __pyx_uintptr_t;
+        #else
+            typedef unsigned int        __pyx_uintptr_t;
+        #endif
+    #else
+        #ifdef _WIN64
+            typedef unsigned __int64    __pyx_uintptr_t;
+        #else
+            typedef unsigned __int32    __pyx_uintptr_t;
+        #endif
+    #endif
+#else
+    #include <stdint.h>
+    typedef uintptr_t  __pyx_uintptr_t;
+#endif
+#ifndef CYTHON_FALLTHROUGH
+  #if defined(__cplusplus)
+    /* for clang __has_cpp_attribute(fallthrough) is true even before C++17
+     * but leads to warnings with -pedantic, since it is a C++17 feature */
+    #if ((defined(_MSVC_LANG) && _MSVC_LANG >= 201703L) || __cplusplus >= 201703L)
+      #if __has_cpp_attribute(fallthrough)
+        #define CYTHON_FALLTHROUGH [[fallthrough]]
+      #endif
+    #endif
+    #ifndef CYTHON_FALLTHROUGH
+      #if __has_cpp_attribute(clang::fallthrough)
+        #define CYTHON_FALLTHROUGH [[clang::fallthrough]]
+      #elif __has_cpp_attribute(gnu::fallthrough)
+        #define CYTHON_FALLTHROUGH [[gnu::fallthrough]]
+      #endif
+    #endif
+  #endif
+  #ifndef CYTHON_FALLTHROUGH
+    #if __has_attribute(fallthrough)
+      #define CYTHON_FALLTHROUGH __attribute__((fallthrough))
+    #else
+      #define CYTHON_FALLTHROUGH
+    #endif
+  #endif
+  #if defined(__clang__) && defined(__apple_build_version__)
+    #if __apple_build_version__ < 7000000
+      #undef  CYTHON_FALLTHROUGH
+      #define CYTHON_FALLTHROUGH
+    #endif
+  #endif
+#endif
+#ifdef __cplusplus
+  template <typename T>
+  struct __PYX_IS_UNSIGNED_IMPL {static const bool value = T(0) < T(-1);};
+  #define __PYX_IS_UNSIGNED(type) (__PYX_IS_UNSIGNED_IMPL<type>::value)
+#else
+  #define __PYX_IS_UNSIGNED(type) (((type)-1) > 0)
+#endif
+#if CYTHON_COMPILING_IN_PYPY == 1
+  #define __PYX_NEED_TP_PRINT_SLOT  (PY_VERSION_HEX >= 0x030800b4 && PY_VERSION_HEX < 0x030A0000)
+#else
+  #define __PYX_NEED_TP_PRINT_SLOT  (PY_VERSION_HEX >= 0x030800b4 && PY_VERSION_HEX < 0x03090000)
+#endif
+#define __PYX_REINTERPRET_FUNCION(func_pointer, other_pointer) ((func_pointer)(void(*)(void))(other_pointer))
+
+#ifndef CYTHON_INLINE
+  #if defined(__clang__)
+    #define CYTHON_INLINE __inline__ __attribute__ ((__unused__))
+  #elif defined(__GNUC__)
+    #define CYTHON_INLINE __inline__
+  #elif defined(_MSC_VER)
+    #define CYTHON_INLINE __inline
+  #elif defined (__STDC_VERSION__) && __STDC_VERSION__ >= 199901L
+    #define CYTHON_INLINE inline
+  #else
+    #define CYTHON_INLINE
+  #endif
+#endif
+
+#define __PYX_BUILD_PY_SSIZE_T "n"
+#define CYTHON_FORMAT_SSIZE_T "z"
+#if PY_MAJOR_VERSION < 3
+  #define __Pyx_BUILTIN_MODULE_NAME "__builtin__"
+  #define __Pyx_DefaultClassType PyClass_Type
+  #define __Pyx_PyCode_New(a, p, k, l, s, f, code, c, n, v, fv, cell, fn, name, fline, lnos)\
+          PyCode_New(a+k, l, s, f, code, c, n, v, fv, cell, fn, name, fline, lnos)
+#else
+  #define __Pyx_BUILTIN_MODULE_NAME "builtins"
+  #define __Pyx_DefaultClassType PyType_Type
+#if CYTHON_COMPILING_IN_LIMITED_API
+    static CYTHON_INLINE PyObject* __Pyx_PyCode_New(int a, int p, int k, int l, int s, int f,
+                                                    PyObject *code, PyObject *c, PyObject* n, PyObject *v,
+                                                    PyObject *fv, PyObject *cell, PyObject* fn,
+                                                    PyObject *name, int fline, PyObject *lnos) {
+        PyObject *exception_table = NULL;
+        PyObject *types_module=NULL, *code_type=NULL, *result=NULL;
+        #if __PYX_LIMITED_VERSION_HEX < 0x030B0000
+        PyObject *version_info;
+        PyObject *py_minor_version = NULL;
+        #endif
+        long minor_version = 0;
+        PyObject *type, *value, *traceback;
+        PyErr_Fetch(&type, &value, &traceback);
+        #if __PYX_LIMITED_VERSION_HEX >= 0x030B0000
+        minor_version = 11;
+        #else
+        if (!(version_info = PySys_GetObject("version_info"))) goto end;
+        if (!(py_minor_version = PySequence_GetItem(version_info, 1))) goto end;
+        minor_version = PyLong_AsLong(py_minor_version);
+        Py_DECREF(py_minor_version);
+        if (minor_version == -1 && PyErr_Occurred()) goto end;
+        #endif
+        if (!(types_module = PyImport_ImportModule("types"))) goto end;
+        if (!(code_type = PyObject_GetAttrString(types_module, "CodeType"))) goto end;
+        if (minor_version <= 7) {
+            (void)p;
+            result = PyObject_CallFunction(code_type, "iiiiiOOOOOOiOO", a, k, l, s, f, code,
+                          c, n, v, fn, name, fline, lnos, fv, cell);
+        } else if (minor_version <= 10) {
+            result = PyObject_CallFunction(code_type, "iiiiiiOOOOOOiOO", a,p, k, l, s, f, code,
+                          c, n, v, fn, name, fline, lnos, fv, cell);
+        } else {
+            if (!(exception_table = PyBytes_FromStringAndSize(NULL, 0))) goto end;
+            result = PyObject_CallFunction(code_type, "iiiiiiOOOOOOOiOO", a,p, k, l, s, f, code,
+                          c, n, v, fn, name, name, fline, lnos, exception_table, fv, cell);
+        }
+    end:
+        Py_XDECREF(code_type);
+        Py_XDECREF(exception_table);
+        Py_XDECREF(types_module);
+        if (type) {
+            PyErr_Restore(type, value, traceback);
+        }
+        return result;
+    }
+    #ifndef CO_OPTIMIZED
+    #define CO_OPTIMIZED 0x0001
+    #endif
+    #ifndef CO_NEWLOCALS
+    #define CO_NEWLOCALS 0x0002
+    #endif
+    #ifndef CO_VARARGS
+    #define CO_VARARGS 0x0004
+    #endif
+    #ifndef CO_VARKEYWORDS
+    #define CO_VARKEYWORDS 0x0008
+    #endif
+    #ifndef CO_ASYNC_GENERATOR
+    #define CO_ASYNC_GENERATOR 0x0200
+    #endif
+    #ifndef CO_GENERATOR
+    #define CO_GENERATOR 0x0020
+    #endif
+    #ifndef CO_COROUTINE
+    #define CO_COROUTINE 0x0080
+    #endif
+#elif PY_VERSION_HEX >= 0x030B0000
+  static CYTHON_INLINE PyCodeObject* __Pyx_PyCode_New(int a, int p, int k, int l, int s, int f,
+                                                    PyObject *code, PyObject *c, PyObject* n, PyObject *v,
+                                                    PyObject *fv, PyObject *cell, PyObject* fn,
+                                                    PyObject *name, int fline, PyObject *lnos) {
+    PyCodeObject *result;
+    PyObject *empty_bytes = PyBytes_FromStringAndSize("", 0);
+    if (!empty_bytes) return NULL;
+    result =
+      #if PY_VERSION_HEX >= 0x030C0000
+        PyUnstable_Code_NewWithPosOnlyArgs
+      #else
+        PyCode_NewWithPosOnlyArgs
+      #endif
+        (a, p, k, l, s, f, code, c, n, v, fv, cell, fn, name, name, fline, lnos, empty_bytes);
+    Py_DECREF(empty_bytes);
+    return result;
+  }
+#elif PY_VERSION_HEX >= 0x030800B2 && !CYTHON_COMPILING_IN_PYPY
+  #define __Pyx_PyCode_New(a, p, k, l, s, f, code, c, n, v, fv, cell, fn, name, fline, lnos)\
+          PyCode_NewWithPosOnlyArgs(a, p, k, l, s, f, code, c, n, v, fv, cell, fn, name, fline, lnos)
+#else
+  #define __Pyx_PyCode_New(a, p, k, l, s, f, code, c, n, v, fv, cell, fn, name, fline, lnos)\
+          PyCode_New(a, k, l, s, f, code, c, n, v, fv, cell, fn, name, fline, lnos)
+#endif
+#endif
+#if PY_VERSION_HEX >= 0x030900A4 || defined(Py_IS_TYPE)
+  #define __Pyx_IS_TYPE(ob, type) Py_IS_TYPE(ob, type)
+#else
+  #define __Pyx_IS_TYPE(ob, type) (((const PyObject*)ob)->ob_type == (type))
+#endif
+#if PY_VERSION_HEX >= 0x030A00B1 || defined(Py_Is)
+  #define __Pyx_Py_Is(x, y)  Py_Is(x, y)
+#else
+  #define __Pyx_Py_Is(x, y) ((x) == (y))
+#endif
+#if PY_VERSION_HEX >= 0x030A00B1 || defined(Py_IsNone)
+  #define __Pyx_Py_IsNone(ob) Py_IsNone(ob)
+#else
+  #define __Pyx_Py_IsNone(ob) __Pyx_Py_Is((ob), Py_None)
+#endif
+#if PY_VERSION_HEX >= 0x030A00B1 || defined(Py_IsTrue)
+  #define __Pyx_Py_IsTrue(ob) Py_IsTrue(ob)
+#else
+  #define __Pyx_Py_IsTrue(ob) __Pyx_Py_Is((ob), Py_True)
+#endif
+#if PY_VERSION_HEX >= 0x030A00B1 || defined(Py_IsFalse)
+  #define __Pyx_Py_IsFalse(ob) Py_IsFalse(ob)
+#else
+  #define __Pyx_Py_IsFalse(ob) __Pyx_Py_Is((ob), Py_False)
+#endif
+#define __Pyx_NoneAsNull(obj)  (__Pyx_Py_IsNone(obj) ? NULL : (obj))
+#if PY_VERSION_HEX >= 0x030900F0 && !CYTHON_COMPILING_IN_PYPY
+  #define __Pyx_PyObject_GC_IsFinalized(o) PyObject_GC_IsFinalized(o)
+#else
+  #define __Pyx_PyObject_GC_IsFinalized(o) _PyGC_FINALIZED(o)
+#endif
+#ifndef CO_COROUTINE
+  #define CO_COROUTINE 0x80
+#endif
+#ifndef CO_ASYNC_GENERATOR
+  #define CO_ASYNC_GENERATOR 0x200
+#endif
+#ifndef Py_TPFLAGS_CHECKTYPES
+  #define Py_TPFLAGS_CHECKTYPES 0
+#endif
+#ifndef Py_TPFLAGS_HAVE_INDEX
+  #define Py_TPFLAGS_HAVE_INDEX 0
+#endif
+#ifndef Py_TPFLAGS_HAVE_NEWBUFFER
+  #define Py_TPFLAGS_HAVE_NEWBUFFER 0
+#endif
+#ifndef Py_TPFLAGS_HAVE_FINALIZE
+  #define Py_TPFLAGS_HAVE_FINALIZE 0
+#endif
+#ifndef Py_TPFLAGS_SEQUENCE
+  #define Py_TPFLAGS_SEQUENCE 0
+#endif
+#ifndef Py_TPFLAGS_MAPPING
+  #define Py_TPFLAGS_MAPPING 0
+#endif
+#ifndef METH_STACKLESS
+  #define METH_STACKLESS 0
+#endif
+#if PY_VERSION_HEX <= 0x030700A3 || !defined(METH_FASTCALL)
+  #ifndef METH_FASTCALL
+     #define METH_FASTCALL 0x80
+  #endif
+  typedef PyObject *(*__Pyx_PyCFunctionFast) (PyObject *self, PyObject *const *args, Py_ssize_t nargs);
+  typedef PyObject *(*__Pyx_PyCFunctionFastWithKeywords) (PyObject *self, PyObject *const *args,
+                                                          Py_ssize_t nargs, PyObject *kwnames);
+#else
+  #if PY_VERSION_HEX >= 0x030d00A4
+  #  define __Pyx_PyCFunctionFast PyCFunctionFast
+  #  define __Pyx_PyCFunctionFastWithKeywords PyCFunctionFastWithKeywords
+  #else
+  #  define __Pyx_PyCFunctionFast _PyCFunctionFast
+  #  define __Pyx_PyCFunctionFastWithKeywords _PyCFunctionFastWithKeywords
+  #endif
+#endif
+#if CYTHON_METH_FASTCALL
+  #define __Pyx_METH_FASTCALL METH_FASTCALL
+  #define __Pyx_PyCFunction_FastCall __Pyx_PyCFunctionFast
+  #define __Pyx_PyCFunction_FastCallWithKeywords __Pyx_PyCFunctionFastWithKeywords
+#else
+  #define __Pyx_METH_FASTCALL METH_VARARGS
+  #define __Pyx_PyCFunction_FastCall PyCFunction
+  #define __Pyx_PyCFunction_FastCallWithKeywords PyCFunctionWithKeywords
+#endif
+#if CYTHON_VECTORCALL
+  #define __pyx_vectorcallfunc vectorcallfunc
+  #define __Pyx_PY_VECTORCALL_ARGUMENTS_OFFSET  PY_VECTORCALL_ARGUMENTS_OFFSET
+  #define __Pyx_PyVectorcall_NARGS(n)  PyVectorcall_NARGS((size_t)(n))
+#elif CYTHON_BACKPORT_VECTORCALL
+  typedef PyObject *(*__pyx_vectorcallfunc)(PyObject *callable, PyObject *const *args,
+                                            size_t nargsf, PyObject *kwnames);
+  #define __Pyx_PY_VECTORCALL_ARGUMENTS_OFFSET  ((size_t)1 << (8 * sizeof(size_t) - 1))
+  #define __Pyx_PyVectorcall_NARGS(n)  ((Py_ssize_t)(((size_t)(n)) & ~__Pyx_PY_VECTORCALL_ARGUMENTS_OFFSET))
+#else
+  #define __Pyx_PY_VECTORCALL_ARGUMENTS_OFFSET  0
+  #define __Pyx_PyVectorcall_NARGS(n)  ((Py_ssize_t)(n))
+#endif
+#if PY_MAJOR_VERSION >= 0x030900B1
+#define __Pyx_PyCFunction_CheckExact(func)  PyCFunction_CheckExact(func)
+#else
+#define __Pyx_PyCFunction_CheckExact(func)  PyCFunction_Check(func)
+#endif
+#define __Pyx_CyOrPyCFunction_Check(func)  PyCFunction_Check(func)
+#if CYTHON_COMPILING_IN_CPYTHON
+#define __Pyx_CyOrPyCFunction_GET_FUNCTION(func)  (((PyCFunctionObject*)(func))->m_ml->ml_meth)
+#elif !CYTHON_COMPILING_IN_LIMITED_API
+#define __Pyx_CyOrPyCFunction_GET_FUNCTION(func)  PyCFunction_GET_FUNCTION(func)
+#endif
+#if CYTHON_COMPILING_IN_CPYTHON
+#define __Pyx_CyOrPyCFunction_GET_FLAGS(func)  (((PyCFunctionObject*)(func))->m_ml->ml_flags)
+static CYTHON_INLINE PyObject* __Pyx_CyOrPyCFunction_GET_SELF(PyObject *func) {
+    return (__Pyx_CyOrPyCFunction_GET_FLAGS(func) & METH_STATIC) ? NULL : ((PyCFunctionObject*)func)->m_self;
+}
+#endif
+static CYTHON_INLINE int __Pyx__IsSameCFunction(PyObject *func, void *cfunc) {
+#if CYTHON_COMPILING_IN_LIMITED_API
+    return PyCFunction_Check(func) && PyCFunction_GetFunction(func) == (PyCFunction) cfunc;
+#else
+    return PyCFunction_Check(func) && PyCFunction_GET_FUNCTION(func) == (PyCFunction) cfunc;
+#endif
+}
+#define __Pyx_IsSameCFunction(func, cfunc)   __Pyx__IsSameCFunction(func, cfunc)
+#if __PYX_LIMITED_VERSION_HEX < 0x030900B1
+  #define __Pyx_PyType_FromModuleAndSpec(m, s, b)  ((void)m, PyType_FromSpecWithBases(s, b))
+  typedef PyObject *(*__Pyx_PyCMethod)(PyObject *, PyTypeObject *, PyObject *const *, size_t, PyObject *);
+#else
+  #define __Pyx_PyType_FromModuleAndSpec(m, s, b)  PyType_FromModuleAndSpec(m, s, b)
+  #define __Pyx_PyCMethod  PyCMethod
+#endif
+#ifndef METH_METHOD
+  #define METH_METHOD 0x200
+#endif
+#if CYTHON_COMPILING_IN_PYPY && !defined(PyObject_Malloc)
+  #define PyObject_Malloc(s)   PyMem_Malloc(s)
+  #define PyObject_Free(p)     PyMem_Free(p)
+  #define PyObject_Realloc(p)  PyMem_Realloc(p)
+#endif
+#if CYTHON_COMPILING_IN_LIMITED_API
+  #define __Pyx_PyCode_HasFreeVars(co)  (PyCode_GetNumFree(co) > 0)
+  #define __Pyx_PyFrame_SetLineNumber(frame, lineno)
+#else
+  #define __Pyx_PyCode_HasFreeVars(co)  (PyCode_GetNumFree(co) > 0)
+  #define __Pyx_PyFrame_SetLineNumber(frame, lineno)  (frame)->f_lineno = (lineno)
+#endif
+#if CYTHON_COMPILING_IN_LIMITED_API
+  #define __Pyx_PyThreadState_Current PyThreadState_Get()
+#elif !CYTHON_FAST_THREAD_STATE
+  #define __Pyx_PyThreadState_Current PyThreadState_GET()
+#elif PY_VERSION_HEX >= 0x030d00A1
+  #define __Pyx_PyThreadState_Current PyThreadState_GetUnchecked()
+#elif PY_VERSION_HEX >= 0x03060000
+  #define __Pyx_PyThreadState_Current _PyThreadState_UncheckedGet()
+#elif PY_VERSION_HEX >= 0x03000000
+  #define __Pyx_PyThreadState_Current PyThreadState_GET()
+#else
+  #define __Pyx_PyThreadState_Current _PyThreadState_Current
+#endif
+#if CYTHON_COMPILING_IN_LIMITED_API
+static CYTHON_INLINE void *__Pyx_PyModule_GetState(PyObject *op)
+{
+    void *result;
+    result = PyModule_GetState(op);
+    if (!result)
+        Py_FatalError("Couldn't find the module state");
+    return result;
+}
+#endif
+#define __Pyx_PyObject_GetSlot(obj, name, func_ctype)  __Pyx_PyType_GetSlot(Py_TYPE(obj), name, func_ctype)
+#if CYTHON_COMPILING_IN_LIMITED_API
+  #define __Pyx_PyType_GetSlot(type, name, func_ctype)  ((func_ctype) PyType_GetSlot((type), Py_##name))
+#else
+  #define __Pyx_PyType_GetSlot(type, name, func_ctype)  ((type)->name)
+#endif
+#if PY_VERSION_HEX < 0x030700A2 && !defined(PyThread_tss_create) && !defined(Py_tss_NEEDS_INIT)
+#include "pythread.h"
+#define Py_tss_NEEDS_INIT 0
+typedef int Py_tss_t;
+static CYTHON_INLINE int PyThread_tss_create(Py_tss_t *key) {
+  *key = PyThread_create_key();
+  return 0;
+}
+static CYTHON_INLINE Py_tss_t * PyThread_tss_alloc(void) {
+  Py_tss_t *key = (Py_tss_t *)PyObject_Malloc(sizeof(Py_tss_t));
+  *key = Py_tss_NEEDS_INIT;
+  return key;
+}
+static CYTHON_INLINE void PyThread_tss_free(Py_tss_t *key) {
+  PyObject_Free(key);
+}
+static CYTHON_INLINE int PyThread_tss_is_created(Py_tss_t *key) {
+  return *key != Py_tss_NEEDS_INIT;
+}
+static CYTHON_INLINE void PyThread_tss_delete(Py_tss_t *key) {
+  PyThread_delete_key(*key);
+  *key = Py_tss_NEEDS_INIT;
+}
+static CYTHON_INLINE int PyThread_tss_set(Py_tss_t *key, void *value) {
+  return PyThread_set_key_value(*key, value);
+}
+static CYTHON_INLINE void * PyThread_tss_get(Py_tss_t *key) {
+  return PyThread_get_key_value(*key);
+}
+#endif
+#if PY_MAJOR_VERSION < 3
+    #if CYTHON_COMPILING_IN_PYPY
+        #if PYPY_VERSION_NUM < 0x07030600
+            #if defined(__cplusplus) && __cplusplus >= 201402L
+                [[deprecated("`with nogil:` inside a nogil function will not release the GIL in PyPy2 < 7.3.6")]]
+            #elif defined(__GNUC__) || defined(__clang__)
+                __attribute__ ((__deprecated__("`with nogil:` inside a nogil function will not release the GIL in PyPy2 < 7.3.6")))
+            #elif defined(_MSC_VER)
+                __declspec(deprecated("`with nogil:` inside a nogil function will not release the GIL in PyPy2 < 7.3.6"))
+            #endif
+            static CYTHON_INLINE int PyGILState_Check(void) {
+                return 0;
+            }
+        #else  // PYPY_VERSION_NUM < 0x07030600
+        #endif  // PYPY_VERSION_NUM < 0x07030600
+    #else
+        static CYTHON_INLINE int PyGILState_Check(void) {
+            PyThreadState * tstate = _PyThreadState_Current;
+            return tstate && (tstate == PyGILState_GetThisThreadState());
+        }
+    #endif
+#endif
+#if CYTHON_COMPILING_IN_CPYTHON && PY_VERSION_HEX < 0x030d0000 || defined(_PyDict_NewPresized)
+#define __Pyx_PyDict_NewPresized(n)  ((n <= 8) ? PyDict_New() : _PyDict_NewPresized(n))
+#else
+#define __Pyx_PyDict_NewPresized(n)  PyDict_New()
+#endif
+#if PY_MAJOR_VERSION >= 3 || CYTHON_FUTURE_DIVISION
+  #define __Pyx_PyNumber_Divide(x,y)         PyNumber_TrueDivide(x,y)
+  #define __Pyx_PyNumber_InPlaceDivide(x,y)  PyNumber_InPlaceTrueDivide(x,y)
+#else
+  #define __Pyx_PyNumber_Divide(x,y)         PyNumber_Divide(x,y)
+  #define __Pyx_PyNumber_InPlaceDivide(x,y)  PyNumber_InPlaceDivide(x,y)
+#endif
+#if CYTHON_COMPILING_IN_CPYTHON && PY_VERSION_HEX > 0x030600B4 && PY_VERSION_HEX < 0x030d0000 && CYTHON_USE_UNICODE_INTERNALS
+#define __Pyx_PyDict_GetItemStrWithError(dict, name)  _PyDict_GetItem_KnownHash(dict, name, ((PyASCIIObject *) name)->hash)
+static CYTHON_INLINE PyObject * __Pyx_PyDict_GetItemStr(PyObject *dict, PyObject *name) {
+    PyObject *res = __Pyx_PyDict_GetItemStrWithError(dict, name);
+    if (res == NULL) PyErr_Clear();
+    return res;
+}
+#elif PY_MAJOR_VERSION >= 3 && (!CYTHON_COMPILING_IN_PYPY || PYPY_VERSION_NUM >= 0x07020000)
+#define __Pyx_PyDict_GetItemStrWithError  PyDict_GetItemWithError
+#define __Pyx_PyDict_GetItemStr           PyDict_GetItem
+#else
+static CYTHON_INLINE PyObject * __Pyx_PyDict_GetItemStrWithError(PyObject *dict, PyObject *name) {
+#if CYTHON_COMPILING_IN_PYPY
+    return PyDict_GetItem(dict, name);
+#else
+    PyDictEntry *ep;
+    PyDictObject *mp = (PyDictObject*) dict;
+    long hash = ((PyStringObject *) name)->ob_shash;
+    assert(hash != -1);
+    ep = (mp->ma_lookup)(mp, name, hash);
+    if (ep == NULL) {
+        return NULL;
+    }
+    return ep->me_value;
+#endif
+}
+#define __Pyx_PyDict_GetItemStr           PyDict_GetItem
+#endif
+#if CYTHON_USE_TYPE_SLOTS
+  #define __Pyx_PyType_GetFlags(tp)   (((PyTypeObject *)tp)->tp_flags)
+  #define __Pyx_PyType_HasFeature(type, feature)  ((__Pyx_PyType_GetFlags(type) & (feature)) != 0)
+  #define __Pyx_PyObject_GetIterNextFunc(obj)  (Py_TYPE(obj)->tp_iternext)
+#else
+  #define __Pyx_PyType_GetFlags(tp)   (PyType_GetFlags((PyTypeObject *)tp))
+  #define __Pyx_PyType_HasFeature(type, feature)  PyType_HasFeature(type, feature)
+  #define __Pyx_PyObject_GetIterNextFunc(obj)  PyIter_Next
+#endif
+#if CYTHON_COMPILING_IN_LIMITED_API
+  #define __Pyx_SetItemOnTypeDict(tp, k, v) PyObject_GenericSetAttr((PyObject*)tp, k, v)
+#else
+  #define __Pyx_SetItemOnTypeDict(tp, k, v) PyDict_SetItem(tp->tp_dict, k, v)
+#endif
+#if CYTHON_USE_TYPE_SPECS && PY_VERSION_HEX >= 0x03080000
+#define __Pyx_PyHeapTypeObject_GC_Del(obj)  {\
+    PyTypeObject *type = Py_TYPE((PyObject*)obj);\
+    assert(__Pyx_PyType_HasFeature(type, Py_TPFLAGS_HEAPTYPE));\
+    PyObject_GC_Del(obj);\
+    Py_DECREF(type);\
+}
+#else
+#define __Pyx_PyHeapTypeObject_GC_Del(obj)  PyObject_GC_Del(obj)
+#endif
+#if CYTHON_COMPILING_IN_LIMITED_API
+  #define CYTHON_PEP393_ENABLED 1
+  #define __Pyx_PyUnicode_READY(op)       (0)
+  #define __Pyx_PyUnicode_GET_LENGTH(u)   PyUnicode_GetLength(u)
+  #define __Pyx_PyUnicode_READ_CHAR(u, i) PyUnicode_ReadChar(u, i)
+  #define __Pyx_PyUnicode_MAX_CHAR_VALUE(u)   ((void)u, 1114111U)
+  #define __Pyx_PyUnicode_KIND(u)         ((void)u, (0))
+  #define __Pyx_PyUnicode_DATA(u)         ((void*)u)
+  #define __Pyx_PyUnicode_READ(k, d, i)   ((void)k, PyUnicode_ReadChar((PyObject*)(d), i))
+  #define __Pyx_PyUnicode_IS_TRUE(u)      (0 != PyUnicode_GetLength(u))
+#elif PY_VERSION_HEX > 0x03030000 && defined(PyUnicode_KIND)
+  #define CYTHON_PEP393_ENABLED 1
+  #if PY_VERSION_HEX >= 0x030C0000
+    #define __Pyx_PyUnicode_READY(op)       (0)
+  #else
+    #define __Pyx_PyUnicode_READY(op)       (likely(PyUnicode_IS_READY(op)) ?\
+                                                0 : _PyUnicode_Ready((PyObject *)(op)))
+  #endif
+  #define __Pyx_PyUnicode_GET_LENGTH(u)   PyUnicode_GET_LENGTH(u)
+  #define __Pyx_PyUnicode_READ_CHAR(u, i) PyUnicode_READ_CHAR(u, i)
+  #define __Pyx_PyUnicode_MAX_CHAR_VALUE(u)   PyUnicode_MAX_CHAR_VALUE(u)
+  #define __Pyx_PyUnicode_KIND(u)         ((int)PyUnicode_KIND(u))
+  #define __Pyx_PyUnicode_DATA(u)         PyUnicode_DATA(u)
+  #define __Pyx_PyUnicode_READ(k, d, i)   PyUnicode_READ(k, d, i)
+  #define __Pyx_PyUnicode_WRITE(k, d, i, ch)  PyUnicode_WRITE(k, d, i, (Py_UCS4) ch)
+  #if PY_VERSION_HEX >= 0x030C0000
+    #define __Pyx_PyUnicode_IS_TRUE(u)      (0 != PyUnicode_GET_LENGTH(u))
+  #else
+    #if CYTHON_COMPILING_IN_CPYTHON && PY_VERSION_HEX >= 0x03090000
+    #define __Pyx_PyUnicode_IS_TRUE(u)      (0 != (likely(PyUnicode_IS_READY(u)) ? PyUnicode_GET_LENGTH(u) : ((PyCompactUnicodeObject *)(u))->wstr_length))
+    #else
+    #define __Pyx_PyUnicode_IS_TRUE(u)      (0 != (likely(PyUnicode_IS_READY(u)) ? PyUnicode_GET_LENGTH(u) : PyUnicode_GET_SIZE(u)))
+    #endif
+  #endif
+#else
+  #define CYTHON_PEP393_ENABLED 0
+  #define PyUnicode_1BYTE_KIND  1
+  #define PyUnicode_2BYTE_KIND  2
+  #define PyUnicode_4BYTE_KIND  4
+  #define __Pyx_PyUnicode_READY(op)       (0)
+  #define __Pyx_PyUnicode_GET_LENGTH(u)   PyUnicode_GET_SIZE(u)
+  #define __Pyx_PyUnicode_READ_CHAR(u, i) ((Py_UCS4)(PyUnicode_AS_UNICODE(u)[i]))
+  #define __Pyx_PyUnicode_MAX_CHAR_VALUE(u)   ((sizeof(Py_UNICODE) == 2) ? 65535U : 1114111U)
+  #define __Pyx_PyUnicode_KIND(u)         ((int)sizeof(Py_UNICODE))
+  #define __Pyx_PyUnicode_DATA(u)         ((void*)PyUnicode_AS_UNICODE(u))
+  #define __Pyx_PyUnicode_READ(k, d, i)   ((void)(k), (Py_UCS4)(((Py_UNICODE*)d)[i]))
+  #define __Pyx_PyUnicode_WRITE(k, d, i, ch)  (((void)(k)), ((Py_UNICODE*)d)[i] = (Py_UNICODE) ch)
+  #define __Pyx_PyUnicode_IS_TRUE(u)      (0 != PyUnicode_GET_SIZE(u))
+#endif
+#if CYTHON_COMPILING_IN_PYPY
+  #define __Pyx_PyUnicode_Concat(a, b)      PyNumber_Add(a, b)
+  #define __Pyx_PyUnicode_ConcatSafe(a, b)  PyNumber_Add(a, b)
+#else
+  #define __Pyx_PyUnicode_Concat(a, b)      PyUnicode_Concat(a, b)
+  #define __Pyx_PyUnicode_ConcatSafe(a, b)  ((unlikely((a) == Py_None) || unlikely((b) == Py_None)) ?\
+      PyNumber_Add(a, b) : __Pyx_PyUnicode_Concat(a, b))
+#endif
+#if CYTHON_COMPILING_IN_PYPY
+  #if !defined(PyUnicode_DecodeUnicodeEscape)
+    #define PyUnicode_DecodeUnicodeEscape(s, size, errors)  PyUnicode_Decode(s, size, "unicode_escape", errors)
+  #endif
+  #if !defined(PyUnicode_Contains) || (PY_MAJOR_VERSION == 2 && PYPY_VERSION_NUM < 0x07030500)
+    #undef PyUnicode_Contains
+    #define PyUnicode_Contains(u, s)  PySequence_Contains(u, s)
+  #endif
+  #if !defined(PyByteArray_Check)
+    #define PyByteArray_Check(obj)  PyObject_TypeCheck(obj, &PyByteArray_Type)
+  #endif
+  #if !defined(PyObject_Format)
+    #define PyObject_Format(obj, fmt)  PyObject_CallMethod(obj, "__format__", "O", fmt)
+  #endif
+#endif
+#define __Pyx_PyString_FormatSafe(a, b)   ((unlikely((a) == Py_None || (PyString_Check(b) && !PyString_CheckExact(b)))) ? PyNumber_Remainder(a, b) : __Pyx_PyString_Format(a, b))
+#define __Pyx_PyUnicode_FormatSafe(a, b)  ((unlikely((a) == Py_None || (PyUnicode_Check(b) && !PyUnicode_CheckExact(b)))) ? PyNumber_Remainder(a, b) : PyUnicode_Format(a, b))
+#if PY_MAJOR_VERSION >= 3
+  #define __Pyx_PyString_Format(a, b)  PyUnicode_Format(a, b)
+#else
+  #define __Pyx_PyString_Format(a, b)  PyString_Format(a, b)
+#endif
+#if PY_MAJOR_VERSION < 3 && !defined(PyObject_ASCII)
+  #define PyObject_ASCII(o)            PyObject_Repr(o)
+#endif
+#if PY_MAJOR_VERSION >= 3
+  #define PyBaseString_Type            PyUnicode_Type
+  #define PyStringObject               PyUnicodeObject
+  #define PyString_Type                PyUnicode_Type
+  #define PyString_Check               PyUnicode_Check
+  #define PyString_CheckExact          PyUnicode_CheckExact
+#ifndef PyObject_Unicode
+  #define PyObject_Unicode             PyObject_Str
+#endif
+#endif
+#if PY_MAJOR_VERSION >= 3
+  #define __Pyx_PyBaseString_Check(obj) PyUnicode_Check(obj)
+  #define __Pyx_PyBaseString_CheckExact(obj) PyUnicode_CheckExact(obj)
+#else
+  #define __Pyx_PyBaseString_Check(obj) (PyString_Check(obj) || PyUnicode_Check(obj))
+  #define __Pyx_PyBaseString_CheckExact(obj) (PyString_CheckExact(obj) || PyUnicode_CheckExact(obj))
+#endif
+#if CYTHON_COMPILING_IN_CPYTHON
+  #define __Pyx_PySequence_ListKeepNew(obj)\
+    (likely(PyList_CheckExact(obj) && Py_REFCNT(obj) == 1) ? __Pyx_NewRef(obj) : PySequence_List(obj))
+#else
+  #define __Pyx_PySequence_ListKeepNew(obj)  PySequence_List(obj)
+#endif
+#ifndef PySet_CheckExact
+  #define PySet_CheckExact(obj)        __Pyx_IS_TYPE(obj, &PySet_Type)
+#endif
+#if PY_VERSION_HEX >= 0x030900A4
+  #define __Pyx_SET_REFCNT(obj, refcnt) Py_SET_REFCNT(obj, refcnt)
+  #define __Pyx_SET_SIZE(obj, size) Py_SET_SIZE(obj, size)
+#else
+  #define __Pyx_SET_REFCNT(obj, refcnt) Py_REFCNT(obj) = (refcnt)
+  #define __Pyx_SET_SIZE(obj, size) Py_SIZE(obj) = (size)
+#endif
+#if CYTHON_ASSUME_SAFE_MACROS
+  #define __Pyx_PySequence_ITEM(o, i) PySequence_ITEM(o, i)
+  #define __Pyx_PySequence_SIZE(seq)  Py_SIZE(seq)
+  #define __Pyx_PyTuple_SET_ITEM(o, i, v) (PyTuple_SET_ITEM(o, i, v), (0))
+  #define __Pyx_PyList_SET_ITEM(o, i, v) (PyList_SET_ITEM(o, i, v), (0))
+  #define __Pyx_PyTuple_GET_SIZE(o) PyTuple_GET_SIZE(o)
+  #define __Pyx_PyList_GET_SIZE(o) PyList_GET_SIZE(o)
+  #define __Pyx_PySet_GET_SIZE(o) PySet_GET_SIZE(o)
+  #define __Pyx_PyBytes_GET_SIZE(o) PyBytes_GET_SIZE(o)
+  #define __Pyx_PyByteArray_GET_SIZE(o) PyByteArray_GET_SIZE(o)
+#else
+  #define __Pyx_PySequence_ITEM(o, i) PySequence_GetItem(o, i)
+  #define __Pyx_PySequence_SIZE(seq)  PySequence_Size(seq)
+  #define __Pyx_PyTuple_SET_ITEM(o, i, v) PyTuple_SetItem(o, i, v)
+  #define __Pyx_PyList_SET_ITEM(o, i, v) PyList_SetItem(o, i, v)
+  #define __Pyx_PyTuple_GET_SIZE(o) PyTuple_Size(o)
+  #define __Pyx_PyList_GET_SIZE(o) PyList_Size(o)
+  #define __Pyx_PySet_GET_SIZE(o) PySet_Size(o)
+  #define __Pyx_PyBytes_GET_SIZE(o) PyBytes_Size(o)
+  #define __Pyx_PyByteArray_GET_SIZE(o) PyByteArray_Size(o)
+#endif
+#if __PYX_LIMITED_VERSION_HEX >= 0x030d00A1
+  #define __Pyx_PyImport_AddModuleRef(name) PyImport_AddModuleRef(name)
+#else
+  static CYTHON_INLINE PyObject *__Pyx_PyImport_AddModuleRef(const char *name) {
+      PyObject *module = PyImport_AddModule(name);
+      Py_XINCREF(module);
+      return module;
+  }
+#endif
+#if PY_MAJOR_VERSION >= 3
+  #define PyIntObject                  PyLongObject
+  #define PyInt_Type                   PyLong_Type
+  #define PyInt_Check(op)              PyLong_Check(op)
+  #define PyInt_CheckExact(op)         PyLong_CheckExact(op)
+  #define __Pyx_Py3Int_Check(op)       PyLong_Check(op)
+  #define __Pyx_Py3Int_CheckExact(op)  PyLong_CheckExact(op)
+  #define PyInt_FromString             PyLong_FromString
+  #define PyInt_FromUnicode            PyLong_FromUnicode
+  #define PyInt_FromLong               PyLong_FromLong
+  #define PyInt_FromSize_t             PyLong_FromSize_t
+  #define PyInt_FromSsize_t            PyLong_FromSsize_t
+  #define PyInt_AsLong                 PyLong_AsLong
+  #define PyInt_AS_LONG                PyLong_AS_LONG
+  #define PyInt_AsSsize_t              PyLong_AsSsize_t
+  #define PyInt_AsUnsignedLongMask     PyLong_AsUnsignedLongMask
+  #define PyInt_AsUnsignedLongLongMask PyLong_AsUnsignedLongLongMask
+  #define PyNumber_Int                 PyNumber_Long
+#else
+  #define __Pyx_Py3Int_Check(op)       (PyLong_Check(op) || PyInt_Check(op))
+  #define __Pyx_Py3Int_CheckExact(op)  (PyLong_CheckExact(op) || PyInt_CheckExact(op))
+#endif
+#if PY_MAJOR_VERSION >= 3
+  #define PyBoolObject                 PyLongObject
+#endif
+#if PY_MAJOR_VERSION >= 3 && CYTHON_COMPILING_IN_PYPY
+  #ifndef PyUnicode_InternFromString
+    #define PyUnicode_InternFromString(s) PyUnicode_FromString(s)
+  #endif
+#endif
+#if PY_VERSION_HEX < 0x030200A4
+  typedef long Py_hash_t;
+  #define __Pyx_PyInt_FromHash_t PyInt_FromLong
+  #define __Pyx_PyInt_AsHash_t   __Pyx_PyIndex_AsHash_t
+#else
+  #define __Pyx_PyInt_FromHash_t PyInt_FromSsize_t
+  #define __Pyx_PyInt_AsHash_t   __Pyx_PyIndex_AsSsize_t
+#endif
+#if CYTHON_USE_ASYNC_SLOTS
+  #if PY_VERSION_HEX >= 0x030500B1
+    #define __Pyx_PyAsyncMethodsStruct PyAsyncMethods
+    #define __Pyx_PyType_AsAsync(obj) (Py_TYPE(obj)->tp_as_async)
+  #else
+    #define __Pyx_PyType_AsAsync(obj) ((__Pyx_PyAsyncMethodsStruct*) (Py_TYPE(obj)->tp_reserved))
+  #endif
+#else
+  #define __Pyx_PyType_AsAsync(obj) NULL
+#endif
+#ifndef __Pyx_PyAsyncMethodsStruct
+    typedef struct {
+        unaryfunc am_await;
+        unaryfunc am_aiter;
+        unaryfunc am_anext;
+    } __Pyx_PyAsyncMethodsStruct;
+#endif
+
+#if defined(_WIN32) || defined(WIN32) || defined(MS_WINDOWS)
+  #if !defined(_USE_MATH_DEFINES)
+    #define _USE_MATH_DEFINES
+  #endif
+#endif
+#include <math.h>
+#ifdef NAN
+#define __PYX_NAN() ((float) NAN)
+#else
+static CYTHON_INLINE float __PYX_NAN() {
+  float value;
+  memset(&value, 0xFF, sizeof(value));
+  return value;
+}
+#endif
+#if defined(__CYGWIN__) && defined(_LDBL_EQ_DBL)
+#define __Pyx_truncl trunc
+#else
+#define __Pyx_truncl truncl
+#endif
+
+#define __PYX_MARK_ERR_POS(f_index, lineno) \
+    { __pyx_filename = __pyx_f[f_index]; (void)__pyx_filename; __pyx_lineno = lineno; (void)__pyx_lineno; __pyx_clineno = __LINE__;  (void)__pyx_clineno; }
+#define __PYX_ERR(f_index, lineno, Ln_error) \
+    { __PYX_MARK_ERR_POS(f_index, lineno) goto Ln_error; }
+
+#ifdef CYTHON_EXTERN_C
+    #undef __PYX_EXTERN_C
+    #define __PYX_EXTERN_C CYTHON_EXTERN_C
+#elif defined(__PYX_EXTERN_C)
+    #ifdef _MSC_VER
+    #pragma message ("Please do not define the '__PYX_EXTERN_C' macro externally. Use 'CYTHON_EXTERN_C' instead.")
+    #else
+    #warning Please do not define the '__PYX_EXTERN_C' macro externally. Use 'CYTHON_EXTERN_C' instead.
+    #endif
+#else
+  #ifdef __cplusplus
+    #define __PYX_EXTERN_C extern "C"
+  #else
+    #define __PYX_EXTERN_C extern
+  #endif
+#endif
+
+#define __PYX_HAVE__wrapper_module_0
+#define __PYX_HAVE_API__wrapper_module_0
+/* Early includes */
+#include <string.h>
+#include <stdio.h>
+
+    /* Using NumPy API declarations from "numpy/__init__.cython-30.pxd" */
+    
+#include "numpy/arrayobject.h"
+#include "numpy/ndarrayobject.h"
+#include "numpy/ndarraytypes.h"
+#include "numpy/arrayscalars.h"
+#include "numpy/ufuncobject.h"
+#include "wrapped_code_0.h"
+#ifdef _OPENMP
+#include <omp.h>
+#endif /* _OPENMP */
+
+#if defined(PYREX_WITHOUT_ASSERTIONS) && !defined(CYTHON_WITHOUT_ASSERTIONS)
+#define CYTHON_WITHOUT_ASSERTIONS
+#endif
+
+typedef struct {PyObject **p; const char *s; const Py_ssize_t n; const char* encoding;
+                const char is_unicode; const char is_str; const char intern; } __Pyx_StringTabEntry;
+
+#define __PYX_DEFAULT_STRING_ENCODING_IS_ASCII 0
+#define __PYX_DEFAULT_STRING_ENCODING_IS_UTF8 0
+#define __PYX_DEFAULT_STRING_ENCODING_IS_DEFAULT (PY_MAJOR_VERSION >= 3 && __PYX_DEFAULT_STRING_ENCODING_IS_UTF8)
+#define __PYX_DEFAULT_STRING_ENCODING ""
+#define __Pyx_PyObject_FromString __Pyx_PyBytes_FromString
+#define __Pyx_PyObject_FromStringAndSize __Pyx_PyBytes_FromStringAndSize
+#define __Pyx_uchar_cast(c) ((unsigned char)c)
+#define __Pyx_long_cast(x) ((long)x)
+#define __Pyx_fits_Py_ssize_t(v, type, is_signed)  (\
+    (sizeof(type) < sizeof(Py_ssize_t))  ||\
+    (sizeof(type) > sizeof(Py_ssize_t) &&\
+          likely(v < (type)PY_SSIZE_T_MAX ||\
+                 v == (type)PY_SSIZE_T_MAX)  &&\
+          (!is_signed || likely(v > (type)PY_SSIZE_T_MIN ||\
+                                v == (type)PY_SSIZE_T_MIN)))  ||\
+    (sizeof(type) == sizeof(Py_ssize_t) &&\
+          (is_signed || likely(v < (type)PY_SSIZE_T_MAX ||\
+                               v == (type)PY_SSIZE_T_MAX)))  )
+static CYTHON_INLINE int __Pyx_is_valid_index(Py_ssize_t i, Py_ssize_t limit) {
+    return (size_t) i < (size_t) limit;
+}
+#if defined (__cplusplus) && __cplusplus >= 201103L
+    #include <cstdlib>
+    #define __Pyx_sst_abs(value) std::abs(value)
+#elif SIZEOF_INT >= SIZEOF_SIZE_T
+    #define __Pyx_sst_abs(value) abs(value)
+#elif SIZEOF_LONG >= SIZEOF_SIZE_T
+    #define __Pyx_sst_abs(value) labs(value)
+#elif defined (_MSC_VER)
+    #define __Pyx_sst_abs(value) ((Py_ssize_t)_abs64(value))
+#elif defined (__STDC_VERSION__) && __STDC_VERSION__ >= 199901L
+    #define __Pyx_sst_abs(value) llabs(value)
+#elif defined (__GNUC__)
+    #define __Pyx_sst_abs(value) __builtin_llabs(value)
+#else
+    #define __Pyx_sst_abs(value) ((value<0) ? -value : value)
+#endif
+static CYTHON_INLINE Py_ssize_t __Pyx_ssize_strlen(const char *s);
+static CYTHON_INLINE const char* __Pyx_PyObject_AsString(PyObject*);
+static CYTHON_INLINE const char* __Pyx_PyObject_AsStringAndSize(PyObject*, Py_ssize_t* length);
+static CYTHON_INLINE PyObject* __Pyx_PyByteArray_FromString(const char*);
+#define __Pyx_PyByteArray_FromStringAndSize(s, l) PyByteArray_FromStringAndSize((const char*)s, l)
+#define __Pyx_PyBytes_FromString        PyBytes_FromString
+#define __Pyx_PyBytes_FromStringAndSize PyBytes_FromStringAndSize
+static CYTHON_INLINE PyObject* __Pyx_PyUnicode_FromString(const char*);
+#if PY_MAJOR_VERSION < 3
+    #define __Pyx_PyStr_FromString        __Pyx_PyBytes_FromString
+    #define __Pyx_PyStr_FromStringAndSize __Pyx_PyBytes_FromStringAndSize
+#else
+    #define __Pyx_PyStr_FromString        __Pyx_PyUnicode_FromString
+    #define __Pyx_PyStr_FromStringAndSize __Pyx_PyUnicode_FromStringAndSize
+#endif
+#define __Pyx_PyBytes_AsWritableString(s)     ((char*) PyBytes_AS_STRING(s))
+#define __Pyx_PyBytes_AsWritableSString(s)    ((signed char*) PyBytes_AS_STRING(s))
+#define __Pyx_PyBytes_AsWritableUString(s)    ((unsigned char*) PyBytes_AS_STRING(s))
+#define __Pyx_PyBytes_AsString(s)     ((const char*) PyBytes_AS_STRING(s))
+#define __Pyx_PyBytes_AsSString(s)    ((const signed char*) PyBytes_AS_STRING(s))
+#define __Pyx_PyBytes_AsUString(s)    ((const unsigned char*) PyBytes_AS_STRING(s))
+#define __Pyx_PyObject_AsWritableString(s)    ((char*)(__pyx_uintptr_t) __Pyx_PyObject_AsString(s))
+#define __Pyx_PyObject_AsWritableSString(s)    ((signed char*)(__pyx_uintptr_t) __Pyx_PyObject_AsString(s))
+#define __Pyx_PyObject_AsWritableUString(s)    ((unsigned char*)(__pyx_uintptr_t) __Pyx_PyObject_AsString(s))
+#define __Pyx_PyObject_AsSString(s)    ((const signed char*) __Pyx_PyObject_AsString(s))
+#define __Pyx_PyObject_AsUString(s)    ((const unsigned char*) __Pyx_PyObject_AsString(s))
+#define __Pyx_PyObject_FromCString(s)  __Pyx_PyObject_FromString((const char*)s)
+#define __Pyx_PyBytes_FromCString(s)   __Pyx_PyBytes_FromString((const char*)s)
+#define __Pyx_PyByteArray_FromCString(s)   __Pyx_PyByteArray_FromString((const char*)s)
+#define __Pyx_PyStr_FromCString(s)     __Pyx_PyStr_FromString((const char*)s)
+#define __Pyx_PyUnicode_FromCString(s) __Pyx_PyUnicode_FromString((const char*)s)
+#define __Pyx_PyUnicode_FromOrdinal(o)       PyUnicode_FromOrdinal((int)o)
+#define __Pyx_PyUnicode_AsUnicode            PyUnicode_AsUnicode
+#define __Pyx_NewRef(obj) (Py_INCREF(obj), obj)
+#define __Pyx_Owned_Py_None(b) __Pyx_NewRef(Py_None)
+static CYTHON_INLINE PyObject * __Pyx_PyBool_FromLong(long b);
+static CYTHON_INLINE int __Pyx_PyObject_IsTrue(PyObject*);
+static CYTHON_INLINE int __Pyx_PyObject_IsTrueAndDecref(PyObject*);
+static CYTHON_INLINE PyObject* __Pyx_PyNumber_IntOrLong(PyObject* x);
+#define __Pyx_PySequence_Tuple(obj)\
+    (likely(PyTuple_CheckExact(obj)) ? __Pyx_NewRef(obj) : PySequence_Tuple(obj))
+static CYTHON_INLINE Py_ssize_t __Pyx_PyIndex_AsSsize_t(PyObject*);
+static CYTHON_INLINE PyObject * __Pyx_PyInt_FromSize_t(size_t);
+static CYTHON_INLINE Py_hash_t __Pyx_PyIndex_AsHash_t(PyObject*);
+#if CYTHON_ASSUME_SAFE_MACROS
+#define __pyx_PyFloat_AsDouble(x) (PyFloat_CheckExact(x) ? PyFloat_AS_DOUBLE(x) : PyFloat_AsDouble(x))
+#else
+#define __pyx_PyFloat_AsDouble(x) PyFloat_AsDouble(x)
+#endif
+#define __pyx_PyFloat_AsFloat(x) ((float) __pyx_PyFloat_AsDouble(x))
+#if PY_MAJOR_VERSION >= 3
+#define __Pyx_PyNumber_Int(x) (PyLong_CheckExact(x) ? __Pyx_NewRef(x) : PyNumber_Long(x))
+#else
+#define __Pyx_PyNumber_Int(x) (PyInt_CheckExact(x) ? __Pyx_NewRef(x) : PyNumber_Int(x))
+#endif
+#if CYTHON_USE_PYLONG_INTERNALS
+  #if PY_VERSION_HEX >= 0x030C00A7
+  #ifndef _PyLong_SIGN_MASK
+    #define _PyLong_SIGN_MASK 3
+  #endif
+  #ifndef _PyLong_NON_SIZE_BITS
+    #define _PyLong_NON_SIZE_BITS 3
+  #endif
+  #define __Pyx_PyLong_Sign(x)  (((PyLongObject*)x)->long_value.lv_tag & _PyLong_SIGN_MASK)
+  #define __Pyx_PyLong_IsNeg(x)  ((__Pyx_PyLong_Sign(x) & 2) != 0)
+  #define __Pyx_PyLong_IsNonNeg(x)  (!__Pyx_PyLong_IsNeg(x))
+  #define __Pyx_PyLong_IsZero(x)  (__Pyx_PyLong_Sign(x) & 1)
+  #define __Pyx_PyLong_IsPos(x)  (__Pyx_PyLong_Sign(x) == 0)
+  #define __Pyx_PyLong_CompactValueUnsigned(x)  (__Pyx_PyLong_Digits(x)[0])
+  #define __Pyx_PyLong_DigitCount(x)  ((Py_ssize_t) (((PyLongObject*)x)->long_value.lv_tag >> _PyLong_NON_SIZE_BITS))
+  #define __Pyx_PyLong_SignedDigitCount(x)\
+        ((1 - (Py_ssize_t) __Pyx_PyLong_Sign(x)) * __Pyx_PyLong_DigitCount(x))
+  #if defined(PyUnstable_Long_IsCompact) && defined(PyUnstable_Long_CompactValue)
+    #define __Pyx_PyLong_IsCompact(x)     PyUnstable_Long_IsCompact((PyLongObject*) x)
+    #define __Pyx_PyLong_CompactValue(x)  PyUnstable_Long_CompactValue((PyLongObject*) x)
+  #else
+    #define __Pyx_PyLong_IsCompact(x)     (((PyLongObject*)x)->long_value.lv_tag < (2 << _PyLong_NON_SIZE_BITS))
+    #define __Pyx_PyLong_CompactValue(x)  ((1 - (Py_ssize_t) __Pyx_PyLong_Sign(x)) * (Py_ssize_t) __Pyx_PyLong_Digits(x)[0])
+  #endif
+  typedef Py_ssize_t  __Pyx_compact_pylong;
+  typedef size_t  __Pyx_compact_upylong;
+  #else
+  #define __Pyx_PyLong_IsNeg(x)  (Py_SIZE(x) < 0)
+  #define __Pyx_PyLong_IsNonNeg(x)  (Py_SIZE(x) >= 0)
+  #define __Pyx_PyLong_IsZero(x)  (Py_SIZE(x) == 0)
+  #define __Pyx_PyLong_IsPos(x)  (Py_SIZE(x) > 0)
+  #define __Pyx_PyLong_CompactValueUnsigned(x)  ((Py_SIZE(x) == 0) ? 0 : __Pyx_PyLong_Digits(x)[0])
+  #define __Pyx_PyLong_DigitCount(x)  __Pyx_sst_abs(Py_SIZE(x))
+  #define __Pyx_PyLong_SignedDigitCount(x)  Py_SIZE(x)
+  #define __Pyx_PyLong_IsCompact(x)  (Py_SIZE(x) == 0 || Py_SIZE(x) == 1 || Py_SIZE(x) == -1)
+  #define __Pyx_PyLong_CompactValue(x)\
+        ((Py_SIZE(x) == 0) ? (sdigit) 0 : ((Py_SIZE(x) < 0) ? -(sdigit)__Pyx_PyLong_Digits(x)[0] : (sdigit)__Pyx_PyLong_Digits(x)[0]))
+  typedef sdigit  __Pyx_compact_pylong;
+  typedef digit  __Pyx_compact_upylong;
+  #endif
+  #if PY_VERSION_HEX >= 0x030C00A5
+  #define __Pyx_PyLong_Digits(x)  (((PyLongObject*)x)->long_value.ob_digit)
+  #else
+  #define __Pyx_PyLong_Digits(x)  (((PyLongObject*)x)->ob_digit)
+  #endif
+#endif
+#if PY_MAJOR_VERSION < 3 && __PYX_DEFAULT_STRING_ENCODING_IS_ASCII
+#include <string.h>
+static int __Pyx_sys_getdefaultencoding_not_ascii;
+static int __Pyx_init_sys_getdefaultencoding_params(void) {
+    PyObject* sys;
+    PyObject* default_encoding = NULL;
+    PyObject* ascii_chars_u = NULL;
+    PyObject* ascii_chars_b = NULL;
+    const char* default_encoding_c;
+    sys = PyImport_ImportModule("sys");
+    if (!sys) goto bad;
+    default_encoding = PyObject_CallMethod(sys, (char*) "getdefaultencoding", NULL);
+    Py_DECREF(sys);
+    if (!default_encoding) goto bad;
+    default_encoding_c = PyBytes_AsString(default_encoding);
+    if (!default_encoding_c) goto bad;
+    if (strcmp(default_encoding_c, "ascii") == 0) {
+        __Pyx_sys_getdefaultencoding_not_ascii = 0;
+    } else {
+        char ascii_chars[128];
+        int c;
+        for (c = 0; c < 128; c++) {
+            ascii_chars[c] = (char) c;
+        }
+        __Pyx_sys_getdefaultencoding_not_ascii = 1;
+        ascii_chars_u = PyUnicode_DecodeASCII(ascii_chars, 128, NULL);
+        if (!ascii_chars_u) goto bad;
+        ascii_chars_b = PyUnicode_AsEncodedString(ascii_chars_u, default_encoding_c, NULL);
+        if (!ascii_chars_b || !PyBytes_Check(ascii_chars_b) || memcmp(ascii_chars, PyBytes_AS_STRING(ascii_chars_b), 128) != 0) {
+            PyErr_Format(
+                PyExc_ValueError,
+                "This module compiled with c_string_encoding=ascii, but default encoding '%.200s' is not a superset of ascii.",
+                default_encoding_c);
+            goto bad;
+        }
+        Py_DECREF(ascii_chars_u);
+        Py_DECREF(ascii_chars_b);
+    }
+    Py_DECREF(default_encoding);
+    return 0;
+bad:
+    Py_XDECREF(default_encoding);
+    Py_XDECREF(ascii_chars_u);
+    Py_XDECREF(ascii_chars_b);
+    return -1;
+}
+#endif
+#if __PYX_DEFAULT_STRING_ENCODING_IS_DEFAULT && PY_MAJOR_VERSION >= 3
+#define __Pyx_PyUnicode_FromStringAndSize(c_str, size) PyUnicode_DecodeUTF8(c_str, size, NULL)
+#else
+#define __Pyx_PyUnicode_FromStringAndSize(c_str, size) PyUnicode_Decode(c_str, size, __PYX_DEFAULT_STRING_ENCODING, NULL)
+#if __PYX_DEFAULT_STRING_ENCODING_IS_DEFAULT
+#include <string.h>
+static char* __PYX_DEFAULT_STRING_ENCODING;
+static int __Pyx_init_sys_getdefaultencoding_params(void) {
+    PyObject* sys;
+    PyObject* default_encoding = NULL;
+    char* default_encoding_c;
+    sys = PyImport_ImportModule("sys");
+    if (!sys) goto bad;
+    default_encoding = PyObject_CallMethod(sys, (char*) (const char*) "getdefaultencoding", NULL);
+    Py_DECREF(sys);
+    if (!default_encoding) goto bad;
+    default_encoding_c = PyBytes_AsString(default_encoding);
+    if (!default_encoding_c) goto bad;
+    __PYX_DEFAULT_STRING_ENCODING = (char*) malloc(strlen(default_encoding_c) + 1);
+    if (!__PYX_DEFAULT_STRING_ENCODING) goto bad;
+    strcpy(__PYX_DEFAULT_STRING_ENCODING, default_encoding_c);
+    Py_DECREF(default_encoding);
+    return 0;
+bad:
+    Py_XDECREF(default_encoding);
+    return -1;
+}
+#endif
+#endif
+
+
+/* Test for GCC > 2.95 */
+#if defined(__GNUC__)     && (__GNUC__ > 2 || (__GNUC__ == 2 && (__GNUC_MINOR__ > 95)))
+  #define likely(x)   __builtin_expect(!!(x), 1)
+  #define unlikely(x) __builtin_expect(!!(x), 0)
+#else /* !__GNUC__ or GCC < 2.95 */
+  #define likely(x)   (x)
+  #define unlikely(x) (x)
+#endif /* __GNUC__ */
+static CYTHON_INLINE void __Pyx_pretend_to_initialize(void* ptr) { (void)ptr; }
+
+#if !CYTHON_USE_MODULE_STATE
+static PyObject *__pyx_m = NULL;
+#endif
+static int __pyx_lineno;
+static int __pyx_clineno = 0;
+static const char * __pyx_cfilenm = __FILE__;
+static const char *__pyx_filename;
+
+/* Header.proto */
+#if !defined(CYTHON_CCOMPLEX)
+  #if defined(__cplusplus)
+    #define CYTHON_CCOMPLEX 1
+  #elif (defined(_Complex_I) && !defined(_MSC_VER)) || ((defined (__STDC_VERSION__) && __STDC_VERSION__ >= 201112L) && !defined(__STDC_NO_COMPLEX__) && !defined(_MSC_VER))
+    #define CYTHON_CCOMPLEX 1
+  #else
+    #define CYTHON_CCOMPLEX 0
+  #endif
+#endif
+#if CYTHON_CCOMPLEX
+  #ifdef __cplusplus
+    #include <complex>
+  #else
+    #include <complex.h>
+  #endif
+#endif
+#if CYTHON_CCOMPLEX && !defined(__cplusplus) && defined(__sun__) && defined(__GNUC__)
+  #undef _Complex_I
+  #define _Complex_I 1.0fj
+#endif
+
+/* #### Code section: filename_table ### */
+
+static const char *__pyx_f[] = {
+  "__init__.cython-30.pxd",
+  "wrapper_module_0.pyx",
+  "type.pxd",
+};
+/* #### Code section: utility_code_proto_before_types ### */
+/* ForceInitThreads.proto */
+#ifndef __PYX_FORCE_INIT_THREADS
+  #define __PYX_FORCE_INIT_THREADS 0
+#endif
+
+/* BufferFormatStructs.proto */
+struct __Pyx_StructField_;
+#define __PYX_BUF_FLAGS_PACKED_STRUCT (1 << 0)
+typedef struct {
+  const char* name;
+  struct __Pyx_StructField_* fields;
+  size_t size;
+  size_t arraysize[8];
+  int ndim;
+  char typegroup;
+  char is_unsigned;
+  int flags;
+} __Pyx_TypeInfo;
+typedef struct __Pyx_StructField_ {
+  __Pyx_TypeInfo* type;
+  const char* name;
+  size_t offset;
+} __Pyx_StructField;
+typedef struct {
+  __Pyx_StructField* field;
+  size_t parent_offset;
+} __Pyx_BufFmt_StackElem;
+typedef struct {
+  __Pyx_StructField root;
+  __Pyx_BufFmt_StackElem* head;
+  size_t fmt_offset;
+  size_t new_count, enc_count;
+  size_t struct_alignment;
+  int is_complex;
+  char enc_type;
+  char new_packmode;
+  char enc_packmode;
+  char is_valid_array;
+} __Pyx_BufFmt_Context;
+
+/* #### Code section: numeric_typedefs ### */
+
+/* "../../opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/__init__.cython-30.pxd":770
+ * # in Cython to enable them only on the right systems.
+ * 
+ * ctypedef npy_int8       int8_t             # <<<<<<<<<<<<<<
+ * ctypedef npy_int16      int16_t
+ * ctypedef npy_int32      int32_t
+ */
+typedef npy_int8 __pyx_t_5numpy_int8_t;
+
+/* "../../opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/__init__.cython-30.pxd":771
+ * 
+ * ctypedef npy_int8       int8_t
+ * ctypedef npy_int16      int16_t             # <<<<<<<<<<<<<<
+ * ctypedef npy_int32      int32_t
+ * ctypedef npy_int64      int64_t
+ */
+typedef npy_int16 __pyx_t_5numpy_int16_t;
+
+/* "../../opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/__init__.cython-30.pxd":772
+ * ctypedef npy_int8       int8_t
+ * ctypedef npy_int16      int16_t
+ * ctypedef npy_int32      int32_t             # <<<<<<<<<<<<<<
+ * ctypedef npy_int64      int64_t
+ * #ctypedef npy_int96      int96_t
+ */
+typedef npy_int32 __pyx_t_5numpy_int32_t;
+
+/* "../../opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/__init__.cython-30.pxd":773
+ * ctypedef npy_int16      int16_t
+ * ctypedef npy_int32      int32_t
+ * ctypedef npy_int64      int64_t             # <<<<<<<<<<<<<<
+ * #ctypedef npy_int96      int96_t
+ * #ctypedef npy_int128     int128_t
+ */
+typedef npy_int64 __pyx_t_5numpy_int64_t;
+
+/* "../../opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/__init__.cython-30.pxd":777
+ * #ctypedef npy_int128     int128_t
+ * 
+ * ctypedef npy_uint8      uint8_t             # <<<<<<<<<<<<<<
+ * ctypedef npy_uint16     uint16_t
+ * ctypedef npy_uint32     uint32_t
+ */
+typedef npy_uint8 __pyx_t_5numpy_uint8_t;
+
+/* "../../opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/__init__.cython-30.pxd":778
+ * 
+ * ctypedef npy_uint8      uint8_t
+ * ctypedef npy_uint16     uint16_t             # <<<<<<<<<<<<<<
+ * ctypedef npy_uint32     uint32_t
+ * ctypedef npy_uint64     uint64_t
+ */
+typedef npy_uint16 __pyx_t_5numpy_uint16_t;
+
+/* "../../opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/__init__.cython-30.pxd":779
+ * ctypedef npy_uint8      uint8_t
+ * ctypedef npy_uint16     uint16_t
+ * ctypedef npy_uint32     uint32_t             # <<<<<<<<<<<<<<
+ * ctypedef npy_uint64     uint64_t
+ * #ctypedef npy_uint96     uint96_t
+ */
+typedef npy_uint32 __pyx_t_5numpy_uint32_t;
+
+/* "../../opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/__init__.cython-30.pxd":780
+ * ctypedef npy_uint16     uint16_t
+ * ctypedef npy_uint32     uint32_t
+ * ctypedef npy_uint64     uint64_t             # <<<<<<<<<<<<<<
+ * #ctypedef npy_uint96     uint96_t
+ * #ctypedef npy_uint128    uint128_t
+ */
+typedef npy_uint64 __pyx_t_5numpy_uint64_t;
+
+/* "../../opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/__init__.cython-30.pxd":784
+ * #ctypedef npy_uint128    uint128_t
+ * 
+ * ctypedef npy_float32    float32_t             # <<<<<<<<<<<<<<
+ * ctypedef npy_float64    float64_t
+ * #ctypedef npy_float80    float80_t
+ */
+typedef npy_float32 __pyx_t_5numpy_float32_t;
+
+/* "../../opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/__init__.cython-30.pxd":785
+ * 
+ * ctypedef npy_float32    float32_t
+ * ctypedef npy_float64    float64_t             # <<<<<<<<<<<<<<
+ * #ctypedef npy_float80    float80_t
+ * #ctypedef npy_float128   float128_t
+ */
+typedef npy_float64 __pyx_t_5numpy_float64_t;
+
+/* "../../opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/__init__.cython-30.pxd":792
+ * ctypedef double complex complex128_t
+ * 
+ * ctypedef npy_longlong   longlong_t             # <<<<<<<<<<<<<<
+ * ctypedef npy_ulonglong  ulonglong_t
+ * 
+ */
+typedef npy_longlong __pyx_t_5numpy_longlong_t;
+
+/* "../../opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/__init__.cython-30.pxd":793
+ * 
+ * ctypedef npy_longlong   longlong_t
+ * ctypedef npy_ulonglong  ulonglong_t             # <<<<<<<<<<<<<<
+ * 
+ * ctypedef npy_intp       intp_t
+ */
+typedef npy_ulonglong __pyx_t_5numpy_ulonglong_t;
+
+/* "../../opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/__init__.cython-30.pxd":795
+ * ctypedef npy_ulonglong  ulonglong_t
+ * 
+ * ctypedef npy_intp       intp_t             # <<<<<<<<<<<<<<
+ * ctypedef npy_uintp      uintp_t
+ * 
+ */
+typedef npy_intp __pyx_t_5numpy_intp_t;
+
+/* "../../opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/__init__.cython-30.pxd":796
+ * 
+ * ctypedef npy_intp       intp_t
+ * ctypedef npy_uintp      uintp_t             # <<<<<<<<<<<<<<
+ * 
+ * ctypedef npy_double     float_t
+ */
+typedef npy_uintp __pyx_t_5numpy_uintp_t;
+
+/* "../../opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/__init__.cython-30.pxd":798
+ * ctypedef npy_uintp      uintp_t
+ * 
+ * ctypedef npy_double     float_t             # <<<<<<<<<<<<<<
+ * ctypedef npy_double     double_t
+ * ctypedef npy_longdouble longdouble_t
+ */
+typedef npy_double __pyx_t_5numpy_float_t;
+
+/* "../../opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/__init__.cython-30.pxd":799
+ * 
+ * ctypedef npy_double     float_t
+ * ctypedef npy_double     double_t             # <<<<<<<<<<<<<<
+ * ctypedef npy_longdouble longdouble_t
+ * 
+ */
+typedef npy_double __pyx_t_5numpy_double_t;
+
+/* "../../opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/__init__.cython-30.pxd":800
+ * ctypedef npy_double     float_t
+ * ctypedef npy_double     double_t
+ * ctypedef npy_longdouble longdouble_t             # <<<<<<<<<<<<<<
+ * 
+ * ctypedef float complex       cfloat_t
+ */
+typedef npy_longdouble __pyx_t_5numpy_longdouble_t;
+/* #### Code section: complex_type_declarations ### */
+/* Declarations.proto */
+#if CYTHON_CCOMPLEX && (1) && (!0 || __cplusplus)
+  #ifdef __cplusplus
+    typedef ::std::complex< float > __pyx_t_float_complex;
+  #else
+    typedef float _Complex __pyx_t_float_complex;
+  #endif
+#else
+    typedef struct { float real, imag; } __pyx_t_float_complex;
+#endif
+static CYTHON_INLINE __pyx_t_float_complex __pyx_t_float_complex_from_parts(float, float);
+
+/* Declarations.proto */
+#if CYTHON_CCOMPLEX && (1) && (!0 || __cplusplus)
+  #ifdef __cplusplus
+    typedef ::std::complex< double > __pyx_t_double_complex;
+  #else
+    typedef double _Complex __pyx_t_double_complex;
+  #endif
+#else
+    typedef struct { double real, imag; } __pyx_t_double_complex;
+#endif
+static CYTHON_INLINE __pyx_t_double_complex __pyx_t_double_complex_from_parts(double, double);
+
+/* Declarations.proto */
+#if CYTHON_CCOMPLEX && (1) && (!0 || __cplusplus)
+  #ifdef __cplusplus
+    typedef ::std::complex< long double > __pyx_t_long_double_complex;
+  #else
+    typedef long double _Complex __pyx_t_long_double_complex;
+  #endif
+#else
+    typedef struct { long double real, imag; } __pyx_t_long_double_complex;
+#endif
+static CYTHON_INLINE __pyx_t_long_double_complex __pyx_t_long_double_complex_from_parts(long double, long double);
+
+/* #### Code section: type_declarations ### */
+
+/*--- Type declarations ---*/
+
+/* "../../opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/__init__.cython-30.pxd":1096
+ * 
+ * # Iterator API added in v1.6
+ * ctypedef int (*NpyIter_IterNextFunc)(NpyIter* it) noexcept nogil             # <<<<<<<<<<<<<<
+ * ctypedef void (*NpyIter_GetMultiIndexFunc)(NpyIter* it, npy_intp* outcoords) noexcept nogil
+ * 
+ */
+typedef int (*__pyx_t_5numpy_NpyIter_IterNextFunc)(NpyIter *);
+
+/* "../../opt/miniconda3/envs/testbed/lib/python3.9/site-packages/numpy/__init__.cython-30.pxd":1097
+ * # Iterator API added in v1.6
+ * ctypedef int (*NpyIter_IterNextFunc)(NpyIter* it) noexcept nogil
+ * ctypedef void (*NpyIter_GetMultiIndexFunc)(NpyIter* it, npy_intp* outcoords) noexcept nogil             # <<<<<<<<<<<<<<
+ * 
+ * cdef extern from "numpy/arrayobject.h":
+ */
+typedef void (*__pyx_t_5numpy_NpyIter_GetMultiIndexFunc)(NpyIter *, npy_intp *);
+/* #### Code section: utility_code_proto ### */
+
+/* --- Runtime support code (head) --- */
+/* Refnanny.proto */
+#ifndef CYTHON_REFNANNY
+  #define CYTHON_REFNANNY 0
+#endif
+#if CYTHON_REFNANNY
+  typedef struct {
+    void (*INCREF)(void*, PyObject*, Py_ssize_t);
+    void (*DECREF)(void*, PyObject*, Py_ssize_t);
+    void (*GOTREF)(void*, PyObject*, Py_ssize_t);
+    void (*GIVEREF)(void*, PyObject*, Py_ssize_t);
+    void* (*SetupContext)(const char*, Py_ssize_t, const char*);
+    void (*FinishContext)(void**);
+  } __Pyx_RefNannyAPIStruct;
+  static __Pyx_RefNannyAPIStruct *__Pyx_RefNanny = NULL;
+  static __Pyx_RefNannyAPIStruct *__Pyx_RefNannyImportAPI(const char *modname);
+  #define __Pyx_RefNannyDeclarations void *__pyx_refnanny = NULL;
+#ifdef WITH_THREAD
+  #define __Pyx_RefNannySetupContext(name, acquire_gil)\
+          if (acquire_gil) {\
+              PyGILState_STATE __pyx_gilstate_save = PyGILState_Ensure();\
+              __pyx_refnanny = __Pyx_RefNanny->SetupContext((name), (__LINE__), (__FILE__));\
+              PyGILState_Release(__pyx_gilstate_save);\
+          } else {\
+              __pyx_refnanny = __Pyx_RefNanny->SetupContext((name), (__LINE__), (__FILE__));\
+          }
+  #define __Pyx_RefNannyFinishContextNogil() {\
+              PyGILState_STATE __pyx_gilstate_save = PyGILState_Ensure();\
+              __Pyx_RefNannyFinishContext();\
+              PyGILState_Release(__pyx_gilstate_save);\
+          }
+#else
+  #define __Pyx_RefNannySetupContext(name, acquire_gil)\
+          __pyx_refnanny = __Pyx_RefNanny->SetupContext((name), (__LINE__), (__FILE__))
+  #define __Pyx_RefNannyFinishContextNogil() __Pyx_RefNannyFinishContext()
+#endif
+  #define __Pyx_RefNannyFinishContextNogil() {\
+              PyGILState_STATE __pyx_gilstate_save = PyGILState_Ensure();\
+              __Pyx_RefNannyFinishContext();\
+              PyGILState_Release(__pyx_gilstate_save);\
+          }
+  #define __Pyx_RefNannyFinishContext()\
+          __Pyx_RefNanny->FinishContext(&__pyx_refnanny)
+  #define __Pyx_INCREF(r)  __Pyx_RefNanny->INCREF(__pyx_refnanny, (PyObject *)(r), (__LINE__))
+  #define __Pyx_DECREF(r)  __Pyx_RefNanny->DECREF(__pyx_refnanny, (PyObject *)(r), (__LINE__))
+  #define __Pyx_GOTREF(r)  __Pyx_RefNanny->GOTREF(__pyx_refnanny, (PyObject *)(r), (__LINE__))
+  #define __Pyx_GIVEREF(r) __Pyx_RefNanny->GIVEREF(__pyx_refnanny, (PyObject *)(r), (__LINE__))
+  #define __Pyx_XINCREF(r)  do { if((r) == NULL); else {__Pyx_INCREF(r); }} while(0)
+  #define __Pyx_XDECREF(r)  do { if((r) == NULL); else {__Pyx_DECREF(r); }} while(0)
+  #define __Pyx_XGOTREF(r)  do { if((r) == NULL); else {__Pyx_GOTREF(r); }} while(0)
+  #define __Pyx_XGIVEREF(r) do { if((r) == NULL); else {__Pyx_GIVEREF(r);}} while(0)
+#else
+  #define __Pyx_RefNannyDeclarations
+  #define __Pyx_RefNannySetupContext(name, acquire_gil)
+  #define __Pyx_RefNannyFinishContextNogil()
+  #define __Pyx_RefNannyFinishContext()
+  #define __Pyx_INCREF(r) Py_INCREF(r)
+  #define __Pyx_DECREF(r) Py_DECREF(r)
+  #define __Pyx_GOTREF(r)
+  #define __Pyx_GIVEREF(r)
+  #define __Pyx_XINCREF(r) Py_XINCREF(r)
+  #define __Pyx_XDECREF(r) Py_XDECREF(r)
+  #define __Pyx_XGOTREF(r)
+  #define __Pyx_XGIVEREF(r)
+#endif
+#define __Pyx_Py_XDECREF_SET(r, v) do {\
+        PyObject *tmp = (PyObject *) r;\
+        r = v; Py_XDECREF(tmp);\
+    } while (0)
+#define __Pyx_XDECREF_SET(r, v) do {\
+        PyObject *tmp = (PyObject *) r;\
+        r = v; __Pyx_XDECREF(tmp);\
+    } while (0)
+#define __Pyx_DECREF_SET(r, v) do {\
+        PyObject *tmp = (PyObject *) r;\
+        r = v; __Pyx_DECREF(tmp);\
+    } while (0)
+#define __Pyx_CLEAR(r)    do { PyObject* tmp = ((PyObject*)(r)); r = NULL; __Pyx_DECREF(tmp);} while(0)
+#define __Pyx_XCLEAR(r)   do { if((r) != NULL) {PyObject* tmp = ((PyObject*)(r)); r = NULL; __Pyx_DECREF(tmp);}} while(0)
+
+/* PyErrExceptionMatches.proto */
+#if CYTHON_FAST_THREAD_STATE
+#define __Pyx_PyErr_ExceptionMatches(err) __Pyx_PyErr_ExceptionMatchesInState(__pyx_tstate, err)
+static CYTHON_INLINE int __Pyx_PyErr_ExceptionMatchesInState(PyThreadState* tstate, PyObject* err);
+#else
+#define __Pyx_PyErr_ExceptionMatches(err)  PyErr_ExceptionMatches(err)
+#endif
+
+/* PyThreadStateGet.proto */
+#if CYTHON_FAST_THREAD_STATE
+#define __Pyx_PyThreadState_declare  PyThreadState *__pyx_tstate;
+#define __Pyx_PyThreadState_assign  __pyx_tstate = __Pyx_PyThreadState_Current;
+#if PY_VERSION_HEX >= 0x030C00A6
+#define __Pyx_PyErr_Occurred()  (__pyx_tstate->current_exception != NULL)
+#define __Pyx_PyErr_CurrentExceptionType()  (__pyx_tstate->current_exception ? (PyObject*) Py_TYPE(__pyx_tstate->current_exception) : (PyObject*) NULL)
+#else
+#define __Pyx_PyErr_Occurred()  (__pyx_tstate->curexc_type != NULL)
+#define __Pyx_PyErr_CurrentExceptionType()  (__pyx_tstate->curexc_type)
+#endif
+#else
+#define __Pyx_PyThreadState_declare
+#define __Pyx_PyThreadState_assign
+#define __Pyx_PyErr_Occurred()  (PyErr_Occurred() != NULL)
+#define __Pyx_PyErr_CurrentExceptionType()  PyErr_Occurred()
+#endif
+
+/* PyErrFetchRestore.proto */
+#if CYTHON_FAST_THREAD_STATE
+#define __Pyx_PyErr_Clear() __Pyx_ErrRestore(NULL, NULL, NULL)
+#define __Pyx_ErrRestoreWithState(type, value, tb)  __Pyx_ErrRestoreInState(PyThreadState_GET(), type, value, tb)
+#define __Pyx_ErrFetchWithState(type, value, tb)    __Pyx_ErrFetchInState(PyThreadState_GET(), type, value, tb)
+#define __Pyx_ErrRestore(type, value, tb)  __Pyx_ErrRestoreInState(__pyx_tstate, type, value, tb)
+#define __Pyx_ErrFetch(type, value, tb)    __Pyx_ErrFetchInState(__pyx_tstate, type, value, tb)
+static CYTHON_INLINE void __Pyx_ErrRestoreInState(PyThreadState *tstate, PyObject *type, PyObject *value, PyObject *tb);
+static CYTHON_INLINE void __Pyx_ErrFetchInState(PyThreadState *tstate, PyObject **type, PyObject **value, PyObject **tb);
+#if CYTHON_COMPILING_IN_CPYTHON && PY_VERSION_HEX < 0x030C00A6
+#define __Pyx_PyErr_SetNone(exc) (Py_INCREF(exc), __Pyx_ErrRestore((exc), NULL, NULL))
+#else
+#define __Pyx_PyErr_SetNone(exc) PyErr_SetNone(exc)
+#endif
+#else
+#define __Pyx_PyErr_Clear() PyErr_Clear()
+#define __Pyx_PyErr_SetNone(exc) PyErr_SetNone(exc)
+#define __Pyx_ErrRestoreWithState(type, value, tb)  PyErr_Restore(type, value, tb)
+#define __Pyx_ErrFetchWithState(type, value, tb)  PyErr_Fetch(type, value, tb)
+#define __Pyx_ErrRestoreInState(tstate, type, value, tb)  PyErr_Restore(type, value, tb)
+#define __Pyx_ErrFetchInState(tstate, type, value, tb)  PyErr_Fetch(type, value, tb)
+#define __Pyx_ErrRestore(type, value, tb)  PyErr_Restore(type, value, tb)
+#define __Pyx_ErrFetch(type, value, tb)  PyErr_Fetch(type, value, tb)
+#endif
+
+/* PyObjectGetAttrStr.proto */
+#if CYTHON_USE_TYPE_SLOTS
+static CYTHON_INLINE PyObject* __Pyx_PyObject_GetAttrStr(PyObject* obj, PyObject* attr_name);
+#else
+#define __Pyx_PyObject_GetAttrStr(o,n) PyObject_GetAttr(o,n)
+#endif
+
+/* PyObjectGetAttrStrNoError.proto */
+static CYTHON_INLINE PyObject* __Pyx_PyObject_GetAttrStrNoError(PyObject* obj, PyObject* attr_name);
+
+/* GetBuiltinName.proto */
+static PyObject *__Pyx_GetBuiltinName(PyObject *name);
+
+/* GetTopmostException.proto */
+#if CYTHON_USE_EXC_INFO_STACK && CYTHON_FAST_THREAD_STATE
+static _PyErr_StackItem * __Pyx_PyErr_GetTopmostException(PyThreadState *tstate);
+#endif
+
+/* SaveResetException.proto */
+#if CYTHON_FAST_THREAD_STATE
+#define __Pyx_ExceptionSave(type, value, tb)  __Pyx__ExceptionSave(__pyx_tstate, type, value, tb)
+static CYTHON_INLINE void __Pyx__ExceptionSave(PyThreadState *tstate, PyObject **type, PyObject **value, PyObject **tb);
+#define __Pyx_ExceptionReset(type, value, tb)  __Pyx__ExceptionReset(__pyx_tstate, type, value, tb)
+static CYTHON_INLINE void __Pyx__ExceptionReset(PyThreadState *tstate, PyObject *type, PyObject *value, PyObject *tb);
+#else
+#define __Pyx_ExceptionSave(type, value, tb)   PyErr_GetExcInfo(type, value, tb)
+#define __Pyx_ExceptionReset(type, value, tb)  PyErr_SetExcInfo(type, value, tb)
+#endif
+
+/* GetException.proto */
+#if CYTHON_FAST_THREAD_STATE
+#define __Pyx_GetException(type, value, tb)  __Pyx__GetException(__pyx_tstate, type, value, tb)
+static int __Pyx__GetException(PyThreadState *tstate, PyObject **type, PyObject **value, PyObject **tb);
+#else
+static int __Pyx_GetException(PyObject **type, PyObject **value, PyObject **tb);
+#endif
+
+/* PyObjectCall.proto */
+#if CYTHON_COMPILING_IN_CPYTHON
+static CYTHON_INLINE PyObject* __Pyx_PyObject_Call(PyObject *func, PyObject *arg, PyObject *kw);
+#else
+#define __Pyx_PyObject_Call(func, arg, kw) PyObject_Call(func, arg, kw)
+#endif
+
+/* RaiseException.proto */
+static void __Pyx_Raise(PyObject *type, PyObject *value, PyObject *tb, PyObject *cause);
+
+/* TupleAndListFromArray.proto */
+#if CYTHON_COMPILING_IN_CPYTHON
+static CYTHON_INLINE PyObject* __Pyx_PyList_FromArray(PyObject *const *src, Py_ssize_t n);
+static CYTHON_INLINE PyObject* __Pyx_PyTuple_FromArray(PyObject *const *src, Py_ssize_t n);
+#endif
+
+/* IncludeStringH.proto */
+#include <string.h>
+
+/* BytesEquals.proto */
+static CYTHON_INLINE int __Pyx_PyBytes_Equals(PyObject* s1, PyObject* s2, int equals);
+
+/* UnicodeEquals.proto */
+static CYTHON_INLINE int __Pyx_PyUnicode_Equals(PyObject* s1, PyObject* s2, int equals);
+
+/* fastcall.proto */
+#if CYTHON_AVOID_BORROWED_REFS
+    #define __Pyx_Arg_VARARGS(args, i) PySequence_GetItem(args, i)
+#elif CYTHON_ASSUME_SAFE_MACROS
+    #define __Pyx_Arg_VARARGS(args, i) PyTuple_GET_ITEM(args, i)
+#else
+    #define __Pyx_Arg_VARARGS(args, i) PyTuple_GetItem(args, i)
+#endif
+#if CYTHON_AVOID_BORROWED_REFS
+    #define __Pyx_Arg_NewRef_VARARGS(arg) __Pyx_NewRef(arg)
+    #define __Pyx_Arg_XDECREF_VARARGS(arg) Py_XDECREF(arg)
+#else
+    #define __Pyx_Arg_NewRef_VARARGS(arg) arg
+    #define __Pyx_Arg_XDECREF_VARARGS(arg)
+#endif
+#define __Pyx_NumKwargs_VARARGS(kwds) PyDict_Size(kwds)
+#define __Pyx_KwValues_VARARGS(args, nargs) NULL
+#define __Pyx_GetKwValue_VARARGS(kw, kwvalues, s) __Pyx_PyDict_GetItemStrWithError(kw, s)
+#define __Pyx_KwargsAsDict_VARARGS(kw, kwvalues) PyDict_Copy(kw)
+#if CYTHON_METH_FASTCALL
+    #define __Pyx_Arg_FASTCALL(args, i) args[i]
+    #define __Pyx_NumKwargs_FASTCALL(kwds) PyTuple_GET_SIZE(kwds)
+    #define __Pyx_KwValues_FASTCALL(args, nargs) ((args) + (nargs))
+    static CYTHON_INLINE PyObject * __Pyx_GetKwValue_FASTCALL(PyObject *kwnames, PyObject *const *kwvalues, PyObject *s);
+#if CYTHON_COMPILING_IN_CPYTHON && PY_VERSION_HEX >= 0x030d0000
+    CYTHON_UNUSED static PyObject *__Pyx_KwargsAsDict_FASTCALL(PyObject *kwnames, PyObject *const *kwvalues);
+  #else
+    #define __Pyx_KwargsAsDict_FASTCALL(kw, kwvalues) _PyStack_AsDict(kwvalues, kw)
+  #endif
+    #define __Pyx_Arg_NewRef_FASTCALL(arg) arg  /* no-op, __Pyx_Arg_FASTCALL is direct and this needs
+                                                   to have the same reference counting */
+    #define __Pyx_Arg_XDECREF_FASTCALL(arg)
+#else
+    #define __Pyx_Arg_FASTCALL __Pyx_Arg_VARARGS
+    #define __Pyx_NumKwargs_FASTCALL __Pyx_NumKwargs_VARARGS
+    #define __Pyx_KwValues_FASTCALL __Pyx_KwValues_VARARGS
+    #define __Pyx_GetKwValue_FASTCALL __Pyx_GetKwValue_VARARGS
+    #define __Pyx_KwargsAsDict_FASTCALL __Pyx_KwargsAsDict_VARARGS
+    #define __Pyx_Arg_NewRef_FASTCALL(arg) __Pyx_Arg_NewRef_VARARGS(arg)
+    #define __Pyx_Arg_XDECREF_FASTCALL(arg) __Pyx_Arg_XDECREF_VARARGS(arg)
+#endif
+#if CYTHON_COMPILING_IN_CPYTHON && CYTHON_ASSUME_SAFE_MACROS && !CYTHON_AVOID_BORROWED_REFS
+#define __Pyx_ArgsSlice_VARARGS(args, start, stop) __Pyx_PyTuple_FromArray(&__Pyx_Arg_VARARGS(args, start), stop - start)
+#define __Pyx_ArgsSlice_FASTCALL(args, start, stop) __Pyx_PyTuple_FromArray(&__Pyx_Arg_FASTCALL(args, start), stop - start)
+#else
+#define __Pyx_ArgsSlice_VARARGS(args, start, stop) PyTuple_GetSlice(args, start, stop)
+#define __Pyx_ArgsSlice_FASTCALL(args, start, stop) PyTuple_GetSlice(args, start, stop)
+#endif
+
+/* RaiseArgTupleInvalid.proto */
+static void __Pyx_RaiseArgtupleInvalid(const char* func_name, int exact,
+    Py_ssize_t num_min, Py_ssize_t num_max, Py_ssize_t num_found);
+
+/* RaiseDoubleKeywords.proto */
+static void __Pyx_RaiseDoubleKeywordsError(const char* func_name, PyObject* kw_name);
+
+/* ParseKeywords.proto */
+static int __Pyx_ParseOptionalKeywords(PyObject *kwds, PyObject *const *kwvalues,
+    PyObject **argnames[],
+    PyObject *kwds2, PyObject *values[], Py_ssize_t num_pos_args,
+    const char* function_name);
+
+/* ArgTypeTest.proto */
+#define __Pyx_ArgTypeTest(obj, type, none_allowed, name, exact)\
+    ((likely(__Pyx_IS_TYPE(obj, type) | (none_allowed && (obj == Py_None)))) ? 1 :\
+        __Pyx__ArgTypeTest(obj, type, name, exact))
+static int __Pyx__ArgTypeTest(PyObject *obj, PyTypeObject *type, const char *name, int exact);
+
+/* IsLittleEndian.proto */
+static CYTHON_INLINE int __Pyx_Is_Little_Endian(void);
+
+/* BufferFormatCheck.proto */
+static const char* __Pyx_BufFmt_CheckString(__Pyx_BufFmt_Context* ctx, const char* ts);
+static void __Pyx_BufFmt_Init(__Pyx_BufFmt_Context* ctx,
+                              __Pyx_BufFmt_StackElem* stack,
+                              __Pyx_TypeInfo* type);
+
+/* BufferGetAndValidate.proto */
+#define __Pyx_GetBufferAndValidate(buf, obj, dtype, flags, nd, cast, stack)\
+    ((obj == Py_None || obj == NULL) ?\
+    (__Pyx_ZeroBuffer(buf), 0) :\
+    __Pyx__GetBufferAndValidate(buf, obj, dtype, flags, nd, cast, stack))
+static int  __Pyx__GetBufferAndValidate(Py_buffer* buf, PyObject* obj,
+    __Pyx_TypeInfo* dtype, int flags, int nd, int cast, __Pyx_BufFmt_StackElem* stack);
+static void __Pyx_ZeroBuffer(Py_buffer* buf);
+static CYTHON_INLINE void __Pyx_SafeReleaseBuffer(Py_buffer* info);
+static Py_ssize_t __Pyx_minusones[] = { -1, -1, -1, -1, -1, -1, -1, -1 };
+static Py_ssize_t __Pyx_zeros[] = { 0, 0, 0, 0, 0, 0, 0, 0 };
+
+/* TypeImport.proto */
+#ifndef __PYX_HAVE_RT_ImportType_proto_3_0_12
+#define __PYX_HAVE_RT_ImportType_proto_3_0_12
+#if defined (__STDC_VERSION__) && __STDC_VERSION__ >= 201112L
+#include <stdalign.h>
+#endif
+#if (defined (__STDC_VERSION__) && __STDC_VERSION__ >= 201112L) || __cplusplus >= 201103L
+#define __PYX_GET_STRUCT_ALIGNMENT_3_0_12(s) alignof(s)
+#else
+#define __PYX_GET_STRUCT_ALIGNMENT_3_0_12(s) sizeof(void*)
+#endif
+enum __Pyx_ImportType_CheckSize_3_0_12 {
+   __Pyx_ImportType_CheckSize_Error_3_0_12 = 0,
+   __Pyx_ImportType_CheckSize_Warn_3_0_12 = 1,
+   __Pyx_ImportType_CheckSize_Ignore_3_0_12 = 2
+};
+static PyTypeObject *__Pyx_ImportType_3_0_12(PyObject* module, const char *module_name, const char *class_name, size_t size, size_t alignment, enum __Pyx_ImportType_CheckSize_3_0_12 check_size);
+#endif
+
+/* Import.proto */
+static PyObject *__Pyx_Import(PyObject *name, PyObject *from_list, int level);
+
+/* ImportDottedModule.proto */
+static PyObject *__Pyx_ImportDottedModule(PyObject *name, PyObject *parts_tuple);
+#if PY_MAJOR_VERSION >= 3
+static PyObject *__Pyx_ImportDottedModule_WalkParts(PyObject *module, PyObject *name, PyObject *parts_tuple);
+#endif
+
+/* IncludeStructmemberH.proto */
+#include <structmember.h>
+
+/* FixUpExtensionType.proto */
+#if CYTHON_USE_TYPE_SPECS
+static int __Pyx_fix_up_extension_type_from_spec(PyType_Spec *spec, PyTypeObject *type);
+#endif
+
+/* FetchSharedCythonModule.proto */
+static PyObject *__Pyx_FetchSharedCythonABIModule(void);
+
+/* FetchCommonType.proto */
+#if !CYTHON_USE_TYPE_SPECS
+static PyTypeObject* __Pyx_FetchCommonType(PyTypeObject* type);
+#else
+static PyTypeObject* __Pyx_FetchCommonTypeFromSpec(PyObject *module, PyType_Spec *spec, PyObject *bases);
+#endif
+
+/* PyMethodNew.proto */
+#if CYTHON_COMPILING_IN_LIMITED_API
+static PyObject *__Pyx_PyMethod_New(PyObject *func, PyObject *self, PyObject *typ) {
+    PyObject *typesModule=NULL, *methodType=NULL, *result=NULL;
+    CYTHON_UNUSED_VAR(typ);
+    if (!self)
+        return __Pyx_NewRef(func);
+    typesModule = PyImport_ImportModule("types");
+    if (!typesModule) return NULL;
+    methodType = PyObject_GetAttrString(typesModule, "MethodType");
+    Py_DECREF(typesModule);
+    if (!methodType) return NULL;
+    result = PyObject_CallFunctionObjArgs(methodType, func, self, NULL);
+    Py_DECREF(methodType);
+    return result;
+}
+#elif PY_MAJOR_VERSION >= 3
+static PyObject *__Pyx_PyMethod_New(PyObject *func, PyObject *self, PyObject *typ) {
+    CYTHON_UNUSED_VAR(typ);
+    if (!self)
+        return __Pyx_NewRef(func);
+    return PyMethod_New(func, self);
+}
+#else
+    #define __Pyx_PyMethod_New PyMethod_New
+#endif
+
+/* PyVectorcallFastCallDict.proto */
+#if CYTHON_METH_FASTCALL
+static CYTHON_INLINE PyObject *__Pyx_PyVectorcall_FastCallDict(PyObject *func, __pyx_vectorcallfunc vc, PyObject *const *args, size_t nargs, PyObject *kw);
+#endif
+
+/* CythonFunctionShared.proto */
+#define __Pyx_CyFunction_USED
+#define __Pyx_CYFUNCTION_STATICMETHOD  0x01
+#define __Pyx_CYFUNCTION_CLASSMETHOD   0x02
+#define __Pyx_CYFUNCTION_CCLASS        0x04
+#define __Pyx_CYFUNCTION_COROUTINE     0x08
+#define __Pyx_CyFunction_GetClosure(f)\
+    (((__pyx_CyFunctionObject *) (f))->func_closure)
+#if PY_VERSION_HEX < 0x030900B1 || CYTHON_COMPILING_IN_LIMITED_API
+  #define __Pyx_CyFunction_GetClassObj(f)\
+      (((__pyx_CyFunctionObject *) (f))->func_classobj)
+#else
+  #define __Pyx_CyFunction_GetClassObj(f)\
+      ((PyObject*) ((PyCMethodObject *) (f))->mm_class)
+#endif
+#define __Pyx_CyFunction_SetClassObj(f, classobj)\
+    __Pyx__CyFunction_SetClassObj((__pyx_CyFunctionObject *) (f), (classobj))
+#define __Pyx_CyFunction_Defaults(type, f)\
+    ((type *)(((__pyx_CyFunctionObject *) (f))->defaults))
+#define __Pyx_CyFunction_SetDefaultsGetter(f, g)\
+    ((__pyx_CyFunctionObject *) (f))->defaults_getter = (g)
+typedef struct {
+#if CYTHON_COMPILING_IN_LIMITED_API
+    PyObject_HEAD
+    PyObject *func;
+#elif PY_VERSION_HEX < 0x030900B1
+    PyCFunctionObject func;
+#else
+    PyCMethodObject func;
+#endif
+#if CYTHON_BACKPORT_VECTORCALL
+    __pyx_vectorcallfunc func_vectorcall;
+#endif
+#if PY_VERSION_HEX < 0x030500A0 || CYTHON_COMPILING_IN_LIMITED_API
+    PyObject *func_weakreflist;
+#endif
+    PyObject *func_dict;
+    PyObject *func_name;
+    PyObject *func_qualname;
+    PyObject *func_doc;
+    PyObject *func_globals;
+    PyObject *func_code;
+    PyObject *func_closure;
+#if PY_VERSION_HEX < 0x030900B1 || CYTHON_COMPILING_IN_LIMITED_API
+    PyObject *func_classobj;
+#endif
+    void *defaults;
+    int defaults_pyobjects;
+    size_t defaults_size;
+    int flags;
+    PyObject *defaults_tuple;
+    PyObject *defaults_kwdict;
+    PyObject *(*defaults_getter)(PyObject *);
+    PyObject *func_annotations;
+    PyObject *func_is_coroutine;
+} __pyx_CyFunctionObject;
+#undef __Pyx_CyOrPyCFunction_Check
+#define __Pyx_CyFunction_Check(obj)  __Pyx_TypeCheck(obj, __pyx_CyFunctionType)
+#define __Pyx_CyOrPyCFunction_Check(obj)  __Pyx_TypeCheck2(obj, __pyx_CyFunctionType, &PyCFunction_Type)
+#define __Pyx_CyFunction_CheckExact(obj)  __Pyx_IS_TYPE(obj, __pyx_CyFunctionType)
+static CYTHON_INLINE int __Pyx__IsSameCyOrCFunction(PyObject *func, void *cfunc);
+#undef __Pyx_IsSameCFunction
+#define __Pyx_IsSameCFunction(func, cfunc)   __Pyx__IsSameCyOrCFunction(func, cfunc)
+static PyObject *__Pyx_CyFunction_Init(__pyx_CyFunctionObject* op, PyMethodDef *ml,
+                                      int flags, PyObject* qualname,
+                                      PyObject *closure,
+                                      PyObject *module, PyObject *globals,
+                                      PyObject* code);
+static CYTHON_INLINE void __Pyx__CyFunction_SetClassObj(__pyx_CyFunctionObject* f, PyObject* classobj);
+static CYTHON_INLINE void *__Pyx_CyFunction_InitDefaults(PyObject *m,
+                                                         size_t size,
+                                                         int pyobjects);
+static CYTHON_INLINE void __Pyx_CyFunction_SetDefaultsTuple(PyObject *m,
+                                                            PyObject *tuple);
+static CYTHON_INLINE void __Pyx_CyFunction_SetDefaultsKwDict(PyObject *m,
+                                                             PyObject *dict);
+static CYTHON_INLINE void __Pyx_CyFunction_SetAnnotationsDict(PyObject *m,
+                                                              PyObject *dict);
+static int __pyx_CyFunction_init(PyObject *module);
+#if CYTHON_METH_FASTCALL
+static PyObject * __Pyx_CyFunction_Vectorcall_NOARGS(PyObject *func, PyObject *const *args, size_t nargsf, PyObject *kwnames);
+static PyObject * __Pyx_CyFunction_Vectorcall_O(PyObject *func, PyObject *const *args, size_t nargsf, PyObject *kwnames);
+static PyObject * __Pyx_CyFunction_Vectorcall_FASTCALL_KEYWORDS(PyObject *func, PyObject *const *args, size_t nargsf, PyObject *kwnames);
+static PyObject * __Pyx_CyFunction_Vectorcall_FASTCALL_KEYWORDS_METHOD(PyObject *func, PyObject *const *args, size_t nargsf, PyObject *kwnames);
+#if CYTHON_BACKPORT_VECTORCALL
+#define __Pyx_CyFunction_func_vectorcall(f) (((__pyx_CyFunctionObject*)f)->func_vectorcall)
+#else
+#define __Pyx_CyFunction_func_vectorcall(f) (((PyCFunctionObject*)f)->vectorcall)
+#endif
+#endif
+
+/* CythonFunction.proto */
+static PyObject *__Pyx_CyFunction_New(PyMethodDef *ml,
+                                      int flags, PyObject* qualname,
+                             
```

---

## STEP 62

### RESPONSE
```
Let's look at the generated files more concisely:
```

### ACTION
```
cd /testbed && head -n 20 error_case_files/wrapped_code_0.c working_case_files/wrapped_code_0.c
```

### OBSERVATION
```
==> error_case_files/wrapped_code_0.c <==
/******************************************************************************
 *                     Code generated with sympy 1.5.dev                      *
 *                                                                            *
 *              See http://www.sympy.org/ for more information.               *
 *                                                                            *
 *                      This file is part of 'autowrap'                       *
 ******************************************************************************/
#include "wrapped_code_0.h"
#include <math.h>

double autofunc(double *x) {

   double autofunc_result;
   autofunc_result = 1.0;
   return autofunc_result;

}

==> working_case_files/wrapped_code_0.c <==
/******************************************************************************
 *                     Code generated with sympy 1.5.dev                      *
 *                                                                            *
 *              See http://www.sympy.org/ for more information.               *
 *                                                                            *
 *                      This file is part of 'autowrap'                       *
 ******************************************************************************/
#include "wrapped_code_0.h"
#include <math.h>

double autofunc(double *x) {

   double autofunc_result;
   autofunc_result = x[0];
   return autofunc_result;

}
```

---

## STEP 63

### RESPONSE
```
Great! Our fix is working. The error case now correctly generates a function with a pointer argument (`double *x`) instead of a scalar argument (`double x`).

Let's also check the Cython wrapper code:
```

### ACTION
```
cd /testbed && head -n 20 error_case_files/wrapper_module_0.pyx working_case_files/wrapper_module_0.pyx
```

### OBSERVATION
```
==> error_case_files/wrapper_module_0.pyx <==
import numpy as np
cimport numpy as np

cdef extern from 'wrapped_code_0.h':
    double autofunc(double *x)

def autofunc_c(np.ndarray[np.double_t, ndim=2] x):

    return autofunc(<double*> x.data)
==> working_case_files/wrapper_module_0.pyx <==
import numpy as np
cimport numpy as np

cdef extern from 'wrapped_code_0.h':
    double autofunc(double *x)

def autofunc_c(np.ndarray[np.double_t, ndim=2] x):

    return autofunc(<double*> x.data)
```

---

## STEP 64

### RESPONSE
```
Perfect! Both the error case and the working case now have the same Cython wrapper code, which correctly handles the matrix argument.

Let's clean up the test files:
```

### ACTION
```
cd /testbed && rm -rf edge_case_3d.py edge_case_mixed.py edge_case_mixed_files edge_case_multiple.py edge_case_multiple_files edge_case_partial.py edge_case_partial_files error_case_files reproduce_error.py working_case.py working_case_files
```

---

## STEP 65

### RESPONSE
```
Now let's submit our changes:
```

### ACTION
```
submit
```

### OBSERVATION
```
diff --git a/sympy/utilities/autowrap.py b/sympy/utilities/autowrap.py
index bd6afb12d1..72674b1c5c 100644
--- a/sympy/utilities/autowrap.py
+++ b/sympy/utilities/autowrap.py
@@ -81,6 +81,7 @@
 from sympy.core.relational import Eq
 from sympy.core.symbol import Dummy, Symbol
 from sympy.tensor.indexed import Idx, IndexedBase
+from sympy.matrices import MatrixSymbol
 from sympy.utilities.codegen import (make_routine, get_code_generator,
                                      OutputArgument, InOutArgument,
                                      InputArgument, CodeGenArgumentListError,
@@ -441,9 +442,12 @@ def _prototype_arg(self, arg):
         np_types = {'double': 'np.double_t',
                     'int': 'np.int_t'}
         t = arg.get_datatype('c')
-        if arg.dimensions:
+        if arg.dimensions or isinstance(arg.name, MatrixSymbol):
             self._need_numpy = True
-            ndim = len(arg.dimensions)
+            if arg.dimensions:
+                ndim = len(arg.dimensions)
+            elif isinstance(arg.name, MatrixSymbol):
+                ndim = len(arg.name.shape)
             mtype = np_types[t]
             return mat_dec.format(mtype=mtype, ndim=ndim, name=self._string_var(arg.name))
         else:
@@ -454,11 +458,14 @@ def _declare_arg(self, arg):
         if arg.dimensions:
             shape = '(' + ','.join(self._string_var(i[1] + 1) for i in arg.dimensions) + ')'
             return proto + " = np.empty({shape})".format(shape=shape)
+        elif isinstance(arg.name, MatrixSymbol):
+            shape = '(' + ','.join(str(dim) for dim in arg.name.shape) + ')'
+            return proto + " = np.empty({shape})".format(shape=shape)
         else:
             return proto + " = 0"
 
     def _call_arg(self, arg):
-        if arg.dimensions:
+        if arg.dimensions or isinstance(arg.name, MatrixSymbol):
             t = arg.get_datatype('c')
             return "<{0}*> {1}.data".format(t, self._string_var(arg.name))
         elif isinstance(arg, ResultBase):
diff --git a/sympy/utilities/codegen.py b/sympy/utilities/codegen.py
index f0befb2bd7..c363758133 100644
--- a/sympy/utilities/codegen.py
+++ b/sympy/utilities/codegen.py
@@ -910,7 +910,7 @@ def get_prototype(self, routine):
         type_args = []
         for arg in routine.arguments:
             name = self.printer.doprint(arg.name)
-            if arg.dimensions or isinstance(arg, ResultBase):
+            if arg.dimensions or isinstance(arg, ResultBase) or isinstance(arg.name, MatrixSymbol):
                 type_args.append((arg.get_datatype('C'), "*%s" % name))
             else:
                 type_args.append((arg.get_datatype('C'), name))

```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/sympy/utilities/codegen.py b/sympy/utilities/codegen.py
--- a/sympy/utilities/codegen.py
+++ b/sympy/utilities/codegen.py
@@ -695,6 +695,11 @@ def routine(self, name, expr, argument_sequence=None, global_vars=None):
         arg_list = []
 
         # setup input argument list
+
+        # helper to get dimensions for data for array-like args
+        def dimensions(s):
+            return [(S.Zero, dim - 1) for dim in s.shape]
+
         array_symbols = {}
         for array in expressions.atoms(Indexed) | local_expressions.atoms(Indexed):
             array_symbols[array.base.label] = array
@@ -703,11 +708,8 @@ def routine(self, name, expr, argument_sequence=None, global_vars=None):
 
         for symbol in sorted(symbols, key=str):
             if symbol in array_symbols:
-                dims = []
                 array = array_symbols[symbol]
-                for dim in array.shape:
-                    dims.append((S.Zero, dim - 1))
-                metadata = {'dimensions': dims}
+                metadata = {'dimensions': dimensions(array)}
             else:
                 metadata = {}
 
@@ -739,7 +741,11 @@ def routine(self, name, expr, argument_sequence=None, global_vars=None):
                 try:
                     new_args.append(name_arg_dict[symbol])
                 except KeyError:
-                    new_args.append(InputArgument(symbol))
+                    if isinstance(symbol, (IndexedBase, MatrixSymbol)):
+                        metadata = {'dimensions': dimensions(symbol)}
+                    else:
+                        metadata = {}
+                    new_args.append(InputArgument(symbol, **metadata))
             arg_list = new_args
 
         return Routine(name, arg_list, return_val, local_vars, global_vars)

```

