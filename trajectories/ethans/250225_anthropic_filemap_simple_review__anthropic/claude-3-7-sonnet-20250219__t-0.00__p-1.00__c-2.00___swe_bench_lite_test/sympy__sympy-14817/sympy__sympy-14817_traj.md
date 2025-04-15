# TRAJECTORY ANALYSIS

## Instance ID: sympy__sympy-14817

## Problem Statement
```
Error pretty printing MatAdd
```py
>>> pprint(MatrixSymbol('x', n, n) + MatrixSymbol('y*', n, n))
Traceback (most recent call last):
  File "./sympy/core/sympify.py", line 368, in sympify
    expr = parse_expr(a, local_dict=locals, transformations=transformations, evaluate=evaluate)
  File "./sympy/parsing/sympy_parser.py", line 950, in parse_expr
    return eval_expr(code, local_dict, global_dict)
  File "./sympy/parsing/sympy_parser.py", line 863, in eval_expr
    code, global_dict, local_dict)  # take local objects in preference
  File "<string>", line 1
    Symbol ('y' )*
                 ^
SyntaxError: unexpected EOF while parsing

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "./sympy/printing/pretty/pretty.py", line 2371, in pretty_print
    use_unicode_sqrt_char=use_unicode_sqrt_char))
  File "./sympy/printing/pretty/pretty.py", line 2331, in pretty
    return pp.doprint(expr)
  File "./sympy/printing/pretty/pretty.py", line 62, in doprint
    return self._print(expr).render(**self._settings)
  File "./sympy/printing/printer.py", line 274, in _print
    return getattr(self, printmethod)(expr, *args, **kwargs)
  File "./sympy/printing/pretty/pretty.py", line 828, in _print_MatAdd
    if S(item.args[0]).is_negative:
  File "./sympy/core/sympify.py", line 370, in sympify
    raise SympifyError('could not parse %r' % a, exc)
sympy.core.sympify.SympifyError: Sympify of expression 'could not parse 'y*'' failed, because of exception being raised:
SyntaxError: unexpected EOF while parsing (<string>, line 1)
```

The code shouldn't be using sympify to handle string arguments from MatrixSymbol.

I don't even understand what the code is doing. Why does it omit the `+` when the first argument is negative? This seems to assume that the arguments of MatAdd have a certain form, and that they will always print a certain way if they are negative. 

```

## STEP 1

### RESPONSE
```
I'll help you implement the necessary changes to fix the issue with pretty printing MatAdd expressions. Let's follow the steps you outlined.

## Step 1: Find and read relevant code

First, let's explore the repository structure to locate the relevant files mentioned in the PR description.
```

### ACTION
```
find /testbed -name "pretty.py" | grep -v "__pycache__"
```

### OBSERVATION
```
/testbed/sympy/printing/pretty/pretty.py
```

---

## STEP 2

### RESPONSE
```
Let's examine the `_print_MatAdd` method in the pretty.py file, which is mentioned in the error traceback:
```

### ACTION
```
str_replace_editor view /testbed/sympy/printing/pretty/pretty.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 from __future__ import print_function, division
     2 
     3 import itertools
     4 
     5 from sympy.core import S
     6 from sympy.core.containers import Tuple
     7 from sympy.core.function import _coeff_isneg
     8 from sympy.core.mod import Mod
     9 from sympy.core.mul import Mul
    10 from sympy.core.numbers import Rational
    11 from sympy.core.power import Pow
    12 from sympy.core.relational import Equality
    13 from sympy.core.symbol import Symbol
    14 from sympy.printing.precedence import PRECEDENCE, precedence, precedence_traditional
    15 from sympy.utilities import group
    16 from sympy.utilities.iterables import has_variety
    17 from sympy.core.sympify import SympifyError
    18 from sympy.core.compatibility import range
    19 from sympy.core.add import Add
    20 
    21 from sympy.printing.printer import Printer
    22 from sympy.printing.str import sstr
    23 from sympy.printing.conventions import requires_partial
    24 
    25 from .stringpict import prettyForm, stringPict
    26 from .pretty_symbology import xstr, hobj, vobj, xobj, xsym, pretty_symbol, \
    27     pretty_atom, pretty_use_unicode, pretty_try_use_unicode, greek_unicode, U, \
    28     annotated
    29 
    30 from sympy.utilities import default_sort_key
    31 
    32 # rename for usage from outside
    33 pprint_use_unicode = pretty_use_unicode
    34 pprint_try_use_unicode = pretty_try_use_unicode
    35 
    36 
    37 class PrettyPrinter(Printer):
    38     """Printer, which converts an expression into 2D ASCII-art figure."""
    39     printmethod = "_pretty"
    40 
    41     _default_settings = {
    42         "order": None,
    43         "full_prec": "auto",
    44         "use_unicode": None,
    45         "wrap_line": True,
    46         "num_columns": None,
    47         "use_unicode_sqrt_char": True,
    48     }
    49 
    50     def __init__(self, settings=None):
    51         Printer.__init__(self, settings)
    52         self.emptyPrinter = lambda x: prettyForm(xstr(x))
    53 
    54     @property
    55     def _use_unicode(self):
    56         if self._settings['use_unicode']:
    57             return True
    58         else:
    59             return pretty_use_unicode()
    60 
    61     def doprint(self, expr):
    62         return self._print(expr).render(**self._settings)
    63 
    64     # empty op so _print(stringPict) returns the same
    65     def _print_stringPict(self, e):
    66         return e
    67 
    68     def _print_basestring(self, e):
    69         return prettyForm(e)
    70 
    71     def _print_atan2(self, e):
    72         pform = prettyForm(*self._print_seq(e.args).parens())
    73         pform = prettyForm(*pform.left('atan2'))
    74         return pform
    75 
    76     def _print_Symbol(self, e):
    77         symb = pretty_symbol(e.name)
    78         return prettyForm(symb)
    79     _print_RandomSymbol = _print_Symbol
    80 
    81     def _print_Float(self, e):
    82         # we will use StrPrinter's Float printer, but we need to handle the
    83         # full_prec ourselves, according to the self._print_level
    84         full_prec = self._settings["full_prec"]
    85         if full_prec == "auto":
    86             full_prec = self._print_level == 1
    87         return prettyForm(sstr(e, full_prec=full_prec))
    88 
    89     def _print_Cross(self, e):
    90 ... eliding lines 90-99 ...
   100 
   101     def _print_Curl(self, e):
   102 ... eliding lines 102-108 ...
   109 
   110     def _print_Divergence(self, e):
   111 ... eliding lines 111-117 ...
   118 
   119     def _print_Dot(self, e):
   120 ... eliding lines 120-129 ...
   130 
   131     def _print_Gradient(self, e):
   132 ... eliding lines 132-138 ...
   139 
   140     def _print_Atom(self, e):
   141         try:
   142             # print atoms like Exp1 or Pi
   143             return prettyForm(pretty_atom(e.__class__.__name__))
   144         except KeyError:
   145             return self.emptyPrinter(e)
   146 
   147     # Infinity inherits from Number, so we have to override _print_XXX order
   148     _print_Infinity = _print_Atom
   149     _print_NegativeInfinity = _print_Atom
   150     _print_EmptySet = _print_Atom
   151     _print_Naturals = _print_Atom
   152     _print_Naturals0 = _print_Atom
   153     _print_Integers = _print_Atom
   154     _print_Complexes = _print_Atom
   155 
   156     def _print_Reals(self, e):
   157         if self._use_unicode:
   158             return self._print_Atom(e)
   159         else:
   160             inf_list = ['-oo', 'oo']
   161             return self._print_seq(inf_list, '(', ')')
   162 
   163     def _print_subfactorial(self, e):
   164 ... eliding lines 164-170 ...
   171 
   172     def _print_factorial(self, e):
   173 ... eliding lines 173-179 ...
   180 
   181     def _print_factorial2(self, e):
   182 ... eliding lines 182-188 ...
   189 
   190     def _print_binomial(self, e):
   191 ... eliding lines 191-204 ...
   205 
   206     def _print_Relational(self, e):
   207 ... eliding lines 207-212 ...
   213 
   214     def _print_Not(self, e):
   215 ... eliding lines 215-229 ...
   230 
   231     def __print_Boolean(self, e, char, sort=True):
   232 ... eliding lines 232-250 ...
   251 
   252     def _print_And(self, e):
   253         if self._use_unicode:
   254             return self.__print_Boolean(e, u"\N{LOGICAL AND}")
   255         else:
   256             return self._print_Function(e, sort=True)
   257 
   258     def _print_Or(self, e):
   259         if self._use_unicode:
   260             return self.__print_Boolean(e, u"\N{LOGICAL OR}")
   261         else:
   262             return self._print_Function(e, sort=True)
   263 
   264     def _print_Xor(self, e):
   265         if self._use_unicode:
   266             return self.__print_Boolean(e, u"\N{XOR}")
   267         else:
   268             return self._print_Function(e, sort=True)
   269 
   270     def _print_Nand(self, e):
   271         if self._use_unicode:
   272             return self.__print_Boolean(e, u"\N{NAND}")
   273         else:
   274             return self._print_Function(e, sort=True)
   275 
   276     def _print_Nor(self, e):
   277         if self._use_unicode:
   278             return self.__print_Boolean(e, u"\N{NOR}")
   279         else:
   280             return self._print_Function(e, sort=True)
   281 
   282     def _print_Implies(self, e, altchar=None):
   283         if self._use_unicode:
   284             return self.__print_Boolean(e, altchar or u"\N{RIGHTWARDS ARROW}", sort=False)
   285         else:
   286             return self._print_Function(e)
   287 
   288     def _print_Equivalent(self, e, altchar=None):
   289         if self._use_unicode:
   290             return self.__print_Boolean(e, altchar or u"\N{LEFT RIGHT DOUBLE ARROW}")
   291         else:
   292             return self._print_Function(e, sort=True)
   293 
   294     def _print_conjugate(self, e):
   295         pform = self._print(e.args[0])
   296         return prettyForm( *pform.above( hobj('_', pform.width())) )
   297 
   298     def _print_Abs(self, e):
   299         pform = self._print(e.args[0])
   300         pform = prettyForm(*pform.parens('|', '|'))
   301         return pform
   302     _print_Determinant = _print_Abs
   303 
   304     def _print_floor(self, e):
   305 ... eliding lines 305-310 ...
   311 
   312     def _print_ceiling(self, e):
   313 ... eliding lines 313-318 ...
   319 
   320     def _print_Derivative(self, deriv):
   321 ... eliding lines 321-355 ...
   356 
   357     def _print_Cycle(self, dc):
   358 ... eliding lines 358-374 ...
   375 
   376     def _print_PDF(self, pdf):
   377 ... eliding lines 377-391 ...
   392 
   393     def _print_Integral(self, integral):
   394 ... eliding lines 394-467 ...
   468 
   469     def _print_Product(self, expr):
   470 ... eliding lines 470-522 ...
   523 
   524     def _print_Sum(self, expr):
   525 ... eliding lines 525-623 ...
   528 ... eliding lines 528-567 ...
   529 ... eliding lines 529-538 ...
   624 
   625     def _print_Limit(self, l):
   626 ... eliding lines 626-651 ...
   652 
   653     def _print_matrix_contents(self, e):
   654 ... eliding lines 654-720 ...
   721 
   722     def _print_MatrixBase(self, e):
   723         D = self._print_matrix_contents(e)
   724         D.baseline = D.height()//2
   725         D = prettyForm(*D.parens('[', ']'))
   726         return D
   727     _print_ImmutableMatrix = _print_MatrixBase
   728     _print_Matrix = _print_MatrixBase
   729 
   730     def _print_TensorProduct(self, expr):
   731         # This should somehow share the code with _print_WedgeProduct:
   732         circled_times = "\u2297"
   733         return self._print_seq(expr.args, None, None, circled_times,
   734             parenthesize=lambda x: precedence_traditional(x) <= PRECEDENCE["Mul"])
   735 
   736     def _print_WedgeProduct(self, expr):
   737         # This should somehow share the code with _print_TensorProduct:
   738         wedge_symbol = u"\u2227"
   739         return self._print_seq(expr.args, None, None, wedge_symbol,
   740             parenthesize=lambda x: precedence_traditional(x) <= PRECEDENCE["Mul"])
   741 
   742     def _print_Trace(self, e):
   743         D = self._print(e.arg)
   744         D = prettyForm(*D.parens('(',')'))
   745         D.baseline = D.height()//2
   746         D = prettyForm(*D.left('\n'*(0) + 'tr'))
   747         return D
   748 
   749 
   750     def _print_MatrixElement(self, expr):
   751 ... eliding lines 751-769 ...
   770 
   771 
   772     def _print_MatrixSlice(self, m):
   773         # XXX works only for applied functions
   774 ... eliding lines 774-794 ...
   776 ... eliding lines 776-783 ...
   795 
   796     def _print_Transpose(self, expr):
   797 ... eliding lines 797-802 ...
   803 
   804     def _print_Adjoint(self, expr):
   805 ... eliding lines 805-814 ...
   815 
   816     def _print_BlockMatrix(self, B):
   817         if B.blocks.shape == (1, 1):
   818             return self._print(B.blocks[0, 0])
   819         return self._print(B.blocks)
   820 
   821     def _print_MatAdd(self, expr):
   822 ... eliding lines 822-835 ...
   836 
   837     def _print_MatMul(self, expr):
   838 ... eliding lines 838-847 ...
   848 
   849     def _print_DotProduct(self, expr):
   850         args = list(expr.args)
   851 
   852         for i, a in enumerate(args):
   853             args[i] = self._print(a)
   854         return prettyForm.__mul__(*args)
   855 
   856     def _print_MatPow(self, expr):
   857 ... eliding lines 857-862 ...
   863 
   864     def _print_HadamardProduct(self, expr):
   865 ... eliding lines 865-871 ...
   872 
   873     def _print_KroneckerProduct(self, expr):
   874 ... eliding lines 874-880 ...
   881 
   882     _print_MatrixSymbol = _print_Symbol
   883 
   884     def _print_FunctionMatrix(self, X):
   885         D = self._print(X.lamda.expr)
   886         D = prettyForm(*D.parens('[', ']'))
   887         return D
   888 
   889     def _print_BasisDependent(self, expr):
   890 ... eliding lines 890-987 ...
   988 
   989     def _print_NDimArray(self, expr):
   990 ... eliding lines 990-1016 ...
  1017 
  1018     _print_ImmutableDenseNDimArray = _print_NDimArray
  1019     _print_ImmutableSparseNDimArray = _print_NDimArray
  1020     _print_MutableDenseNDimArray = _print_NDimArray
  1021     _print_MutableSparseNDimArray = _print_NDimArray
  1022 
  1023     def _print_Piecewise(self, pexpr):
  1024 
  1025 ... eliding lines 1025-1077 ...
  1078 
  1079     def _print_ITE(self, ite):
  1080         from sympy.functions.elementary.piecewise import Piecewise
  1081         return self._print(ite.rewrite(Piecewise))
  1082 
  1083     def _hprint_vec(self, v):
  1084 ... eliding lines 1084-1096 ...
  1097 
  1098     def _hprint_vseparator(self, p1, p2):
  1099         tmp = prettyForm(*p1.right(p2))
  1100         sep = stringPict(vobj('|', tmp.height()), baseline=tmp.baseline)
  1101         return prettyForm(*p1.right(sep, p2))
  1102 
  1103     def _print_hyper(self, e):
  1104         # FIXME refactor Matrix, Piecewise, and this into a tabular environment
  1105 ... eliding lines 1105-1149 ...
  1150 
  1151     def _print_meijerg(self, e):
  1152         # FIXME refactor Matrix, Piecewise, and this into a tabular environment
  1153 
  1154 ... eliding lines 1154-1233 ...
  1209 ... eliding lines 1209-1215 ...
  1234 
  1235     def _print_ExpBase(self, e):
  1236         # TODO should exp_polar be printed differently?
  1237         #      what about exp_polar(0), exp_polar(1)?
  1238         base = prettyForm(pretty_atom('Exp1', 'e'))
  1239         return base ** self._print(e.args[0])
  1240 
  1241     def _print_Function(self, e, sort=False, func_name=None):
  1242         # optional argument func_name for supplying custom names
  1243         # XXX works only for applied functions
  1244 ... eliding lines 1244-1262 ...
  1263 
  1264     @property
  1265     def _special_function_classes(self):
  1266 ... eliding lines 1266-1276 ...
  1277 
  1278     def _print_FunctionClass(self, expr):
  1279 ... eliding lines 1279-1286 ...
  1287 
  1288     def _print_GeometryEntity(self, expr):
  1289         # GeometryEntity is based on Tuple but should not print like a Tuple
  1290         return self.emptyPrinter(expr)
  1291 
  1292     def _print_Lambda(self, e):
  1293 ... eliding lines 1293-1303 ...
  1304 
  1305     def _print_Order(self, expr):
  1306 ... eliding lines 1306-1324 ...
  1325 
  1326     def _print_SingularityFunction(self, e):
  1327 ... eliding lines 1327-1339 ...
  1340 
  1341     def _print_beta(self, e):
  1342         func_name = greek_unicode['Beta'] if self._use_unicode else 'B'
  1343         return self._print_Function(e, func_name=func_name)
  1344 
  1345     def _print_gamma(self, e):
  1346         func_name = greek_unicode['Gamma'] if self._use_unicode else 'Gamma'
  1347         return self._print_Function(e, func_name=func_name)
  1348 
  1349     def _print_uppergamma(self, e):
  1350         func_name = greek_unicode['Gamma'] if self._use_unicode else 'Gamma'
  1351         return self._print_Function(e, func_name=func_name)
  1352 
  1353     def _print_lowergamma(self, e):
  1354         func_name = greek_unicode['gamma'] if self._use_unicode else 'lowergamma'
  1355         return self._print_Function(e, func_name=func_name)
  1356 
  1357     def _print_DiracDelta(self, e):
  1358 ... eliding lines 1358-1374 ...
  1375 
  1376     def _print_expint(self, e):
  1377         from sympy import Function
  1378         if e.args[0].is_Integer and self._use_unicode:
  1379             return self._print_Function(Function('E_%s' % e.args[0])(e.args[1]))
  1380         return self._print_Function(e)
  1381 
  1382     def _print_Chi(self, e):
  1383         # This needs a special case since otherwise it comes out as greek
  1384         # letter chi...
  1385 ... eliding lines 1385-1395 ...
  1396 
  1397     def _print_elliptic_e(self, e):
  1398 ... eliding lines 1398-1406 ...
  1407 
  1408     def _print_elliptic_k(self, e):
  1409         pform = self._print(e.args[0])
  1410         pform = prettyForm(*pform.parens())
  1411         pform = prettyForm(*pform.left('K'))
  1412         return pform
  1413 
  1414     def _print_elliptic_f(self, e):
  1415 ... eliding lines 1415-1420 ...
  1421 
  1422     def _print_elliptic_pi(self, e):
  1423 ... eliding lines 1423-1435 ...
  1436 
  1437     def _print_GoldenRatio(self, expr):
  1438         if self._use_unicode:
  1439             return prettyForm(pretty_symbol('phi'))
  1440         return self._print(Symbol("GoldenRatio"))
  1441 
  1442     def _print_EulerGamma(self, expr):
  1443         if self._use_unicode:
  1444             <response clipped><NOTE>To save on context only part of this file has been shown to you. You should retry this tool after you have searched inside the file with `grep -n` in order to find the line numbers of what you are looking for.</NOTE>
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 3

### RESPONSE
```
Let's search for the `_print_MatAdd` method in the pretty.py file:
```

### ACTION
```
grep -n "_print_MatAdd" /testbed/sympy/printing/pretty/pretty.py
```

### OBSERVATION
```
821:    def _print_MatAdd(self, expr):
```

---

## STEP 4

### RESPONSE
```
Now let's look at the implementation of the `_print_MatAdd` method:
```

### ACTION
```
str_replace_editor view /testbed/sympy/printing/pretty/pretty.py  --view_range 821 835
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/printing/pretty/pretty.py:
   821	    def _print_MatAdd(self, expr):
   822	        s = None
   823	        for item in expr.args:
   824	            pform = self._print(item)
   825	            if s is None:
   826	                s = pform     # First element
   827	            else:
   828	                if S(item.args[0]).is_negative:
   829	                    s = prettyForm(*stringPict.next(s, ' '))
   830	                    pform = self._print(item)
   831	                else:
   832	                    s = prettyForm(*stringPict.next(s, ' + '))
   833	                s = prettyForm(*stringPict.next(s, pform))
   834	
   835	        return s
```

---

## STEP 5

### RESPONSE
```
Now I understand the issue. The problem is in the `_print_MatAdd` method, specifically in line 828 where it's using `S(item.args[0])` to check if the first argument is negative. This is causing a sympify error when the matrix symbol has a name with special characters like `y*`.

Let's also look at the `MatrixSymbol` class to understand how it's structured:
```

### ACTION
```
find /testbed -name "*.py" | xargs grep -l "class MatrixSymbol" | head -1
```

### OBSERVATION
```
/testbed/sympy/matrices/expressions/matexpr.py
```

---

## STEP 6

### ACTION
```
str_replace_editor view /testbed/sympy/matrices/expressions/matexpr.py  --view_range 1 100
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/matrices/expressions/matexpr.py:
     1	from __future__ import print_function, division
     2	
     3	from functools import wraps, reduce
     4	import collections
     5	
     6	from sympy.core import S, Symbol, Tuple, Integer, Basic, Expr, Eq
     7	from sympy.core.decorators import call_highest_priority
     8	from sympy.core.compatibility import range, SYMPY_INTS, default_sort_key
     9	from sympy.core.sympify import SympifyError, sympify
    10	from sympy.functions import conjugate, adjoint
    11	from sympy.functions.special.tensor_functions import KroneckerDelta
    12	from sympy.matrices import ShapeError
    13	from sympy.simplify import simplify
    14	from sympy.utilities.misc import filldedent
    15	
    16	
    17	def _sympifyit(arg, retval=None):
    18	    # This version of _sympifyit sympifies MutableMatrix objects
    19	    def deco(func):
    20	        @wraps(func)
    21	        def __sympifyit_wrapper(a, b):
    22	            try:
    23	                b = sympify(b, strict=True)
    24	                return func(a, b)
    25	            except SympifyError:
    26	                return retval
    27	
    28	        return __sympifyit_wrapper
    29	
    30	    return deco
    31	
    32	
    33	class MatrixExpr(Expr):
    34	    """ Superclass for Matrix Expressions
    35	
    36	    MatrixExprs represent abstract matrices, linear transformations represented
    37	    within a particular basis.
    38	
    39	    Examples
    40	    ========
    41	
    42	    >>> from sympy import MatrixSymbol
    43	    >>> A = MatrixSymbol('A', 3, 3)
    44	    >>> y = MatrixSymbol('y', 3, 1)
    45	    >>> x = (A.T*A).I * A * y
    46	
    47	    See Also
    48	    ========
    49	        MatrixSymbol
    50	        MatAdd
    51	        MatMul
    52	        Transpose
    53	        Inverse
    54	    """
    55	
    56	    # Should not be considered iterable by the
    57	    # sympy.core.compatibility.iterable function. Subclass that actually are
    58	    # iterable (i.e., explicit matrices) should set this to True.
    59	    _iterable = False
    60	
    61	    _op_priority = 11.0
    62	
    63	    is_Matrix = True
    64	    is_MatrixExpr = True
    65	    is_Identity = None
    66	    is_Inverse = False
    67	    is_Transpose = False
    68	    is_ZeroMatrix = False
    69	    is_MatAdd = False
    70	    is_MatMul = False
    71	
    72	    is_commutative = False
    73	    is_number = False
    74	    is_symbol = True
    75	
    76	    def __new__(cls, *args, **kwargs):
    77	        args = map(sympify, args)
    78	        return Basic.__new__(cls, *args, **kwargs)
    79	
    80	    # The following is adapted from the core Expr object
    81	    def __neg__(self):
    82	        return MatMul(S.NegativeOne, self).doit()
    83	
    84	    def __abs__(self):
    85	        raise NotImplementedError
    86	
    87	    @_sympifyit('other', NotImplemented)
    88	    @call_highest_priority('__radd__')
    89	    def __add__(self, other):
    90	        return MatAdd(self, other).doit()
    91	
    92	    @_sympifyit('other', NotImplemented)
    93	    @call_highest_priority('__add__')
    94	    def __radd__(self, other):
    95	        return MatAdd(other, self).doit()
    96	
    97	    @_sympifyit('other', NotImplemented)
    98	    @call_highest_priority('__rsub__')
    99	    def __sub__(self, other):
   100	        return MatAdd(self, -other).doit()
```

---

## STEP 7

### RESPONSE
```
Let's continue looking at the MatrixSymbol class:
```

### ACTION
```
grep -n "class MatrixSymbol" /testbed/sympy/matrices/expressions/matexpr.py
```

### OBSERVATION
```
643:class MatrixSymbol(MatrixExpr):
```

---

## STEP 8

### ACTION
```
str_replace_editor view /testbed/sympy/matrices/expressions/matexpr.py  --view_range 643 700
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/matrices/expressions/matexpr.py:
   643	class MatrixSymbol(MatrixExpr):
   644	    """Symbolic representation of a Matrix object
   645	
   646	    Creates a SymPy Symbol to represent a Matrix. This matrix has a shape and
   647	    can be included in Matrix Expressions
   648	
   649	    >>> from sympy import MatrixSymbol, Identity
   650	    >>> A = MatrixSymbol('A', 3, 4) # A 3 by 4 Matrix
   651	    >>> B = MatrixSymbol('B', 4, 3) # A 4 by 3 Matrix
   652	    >>> A.shape
   653	    (3, 4)
   654	    >>> 2*A*B + Identity(3)
   655	    I + 2*A*B
   656	    """
   657	    is_commutative = False
   658	    _diff_wrt = True
   659	
   660	    def __new__(cls, name, n, m):
   661	        n, m = sympify(n), sympify(m)
   662	        obj = Basic.__new__(cls, name, n, m)
   663	        return obj
   664	
   665	    def _hashable_content(self):
   666	        return(self.name, self.shape)
   667	
   668	    @property
   669	    def shape(self):
   670	        return self.args[1:3]
   671	
   672	    @property
   673	    def name(self):
   674	        return self.args[0]
   675	
   676	    def _eval_subs(self, old, new):
   677	        # only do substitutions in shape
   678	        shape = Tuple(*self.shape)._subs(old, new)
   679	        return MatrixSymbol(self.name, *shape)
   680	
   681	    def __call__(self, *args):
   682	        raise TypeError( "%s object is not callable" % self.__class__ )
   683	
   684	    def _entry(self, i, j, **kwargs):
   685	        return MatrixElement(self, i, j)
   686	
   687	    @property
   688	    def free_symbols(self):
   689	        return set((self,))
   690	
   691	    def doit(self, **hints):
   692	        if hints.get('deep', True):
   693	            return type(self)(self.name, self.args[1].doit(**hints),
   694	                    self.args[2].doit(**hints))
   695	        else:
   696	            return self
   697	
   698	    def _eval_simplify(self, **kwargs):
   699	        return self
   700
```

---

## STEP 9

### RESPONSE
```
Let's also look at the MatAdd class:
```

### ACTION
```
grep -n "class MatAdd" /testbed/sympy/matrices/expressions/matexpr.py
```

---

## STEP 10

### RESPONSE
```
Let's try to find the MatAdd class in other files:
```

### ACTION
```
find /testbed -name "*.py" | xargs grep -l "class MatAdd" | head -1
```

### OBSERVATION
```
/testbed/sympy/matrices/expressions/matadd.py
```

---

## STEP 11

### ACTION
```
str_replace_editor view /testbed/sympy/matrices/expressions/matadd.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/matrices/expressions/matadd.py:
     1	from __future__ import print_function, division
     2	
     3	from sympy.core.compatibility import reduce
     4	from operator import add
     5	
     6	from sympy.core import Add, Basic, sympify
     7	from sympy.functions import adjoint
     8	from sympy.matrices.matrices import MatrixBase
     9	from sympy.matrices.expressions.transpose import transpose
    10	from sympy.strategies import (rm_id, unpack, flatten, sort, condition,
    11	        exhaust, do_one, glom)
    12	from sympy.matrices.expressions.matexpr import MatrixExpr, ShapeError, ZeroMatrix
    13	from sympy.utilities import default_sort_key, sift
    14	from sympy.core.operations import AssocOp
    15	
    16	class MatAdd(MatrixExpr, AssocOp):
    17	    """A Sum of Matrix Expressions
    18	
    19	    MatAdd inherits from and operates like SymPy Add
    20	
    21	    >>> from sympy import MatAdd, MatrixSymbol
    22	    >>> A = MatrixSymbol('A', 5, 5)
    23	    >>> B = MatrixSymbol('B', 5, 5)
    24	    >>> C = MatrixSymbol('C', 5, 5)
    25	    >>> MatAdd(A, B, C)
    26	    A + B + C
    27	    """
    28	    is_MatAdd = True
    29	
    30	    def __new__(cls, *args, **kwargs):
    31	        args = list(map(sympify, args))
    32	        check = kwargs.get('check', True)
    33	
    34	        obj = Basic.__new__(cls, *args)
    35	        if check:
    36	            validate(*args)
    37	        return obj
    38	
    39	    @property
    40	    def shape(self):
    41	        return self.args[0].shape
    42	
    43	    def _entry(self, i, j, expand=None):
    44	        return Add(*[arg._entry(i, j) for arg in self.args])
    45	
    46	    def _eval_transpose(self):
    47	        return MatAdd(*[transpose(arg) for arg in self.args]).doit()
    48	
    49	    def _eval_adjoint(self):
    50	        return MatAdd(*[adjoint(arg) for arg in self.args]).doit()
    51	
    52	    def _eval_trace(self):
    53	        from .trace import trace
    54	        return Add(*[trace(arg) for arg in self.args]).doit()
    55	
    56	    def doit(self, **kwargs):
    57	        deep = kwargs.get('deep', True)
    58	        if deep:
    59	            args = [arg.doit(**kwargs) for arg in self.args]
    60	        else:
    61	            args = self.args
    62	        return canonicalize(MatAdd(*args))
    63	
    64	
    65	def validate(*args):
    66	    if not all(arg.is_Matrix for arg in args):
    67	        raise TypeError("Mix of Matrix and Scalar symbols")
    68	
    69	    A = args[0]
    70	    for B in args[1:]:
    71	        if A.shape != B.shape:
    72	            raise ShapeError("Matrices %s and %s are not aligned"%(A, B))
    73	
    74	factor_of = lambda arg: arg.as_coeff_mmul()[0]
    75	matrix_of = lambda arg: unpack(arg.as_coeff_mmul()[1])
    76	def combine(cnt, mat):
    77	    if cnt == 1:
    78	        return mat
    79	    else:
    80	        return cnt * mat
    81	
    82	
    83	def merge_explicit(matadd):
    84	    """ Merge explicit MatrixBase arguments
    85	
    86	    >>> from sympy import MatrixSymbol, eye, Matrix, MatAdd, pprint
    87	    >>> from sympy.matrices.expressions.matadd import merge_explicit
    88	    >>> A = MatrixSymbol('A', 2, 2)
    89	    >>> B = eye(2)
    90	    >>> C = Matrix([[1, 2], [3, 4]])
    91	    >>> X = MatAdd(A, B, C)
    92	    >>> pprint(X)
    93	        [1  0]   [1  2]
    94	    A + [    ] + [    ]
    95	        [0  1]   [3  4]
    96	    >>> pprint(merge_explicit(X))
    97	        [2  2]
    98	    A + [    ]
    99	        [3  5]
   100	    """
   101	    groups = sift(matadd.args, lambda arg: isinstance(arg, MatrixBase))
   102	    if len(groups[True]) > 1:
   103	        return MatAdd(*(groups[False] + [reduce(add, groups[True])]))
   104	    else:
   105	        return matadd
   106	
   107	
   108	rules = (rm_id(lambda x: x == 0 or isinstance(x, ZeroMatrix)),
   109	         unpack,
   110	         flatten,
   111	         glom(matrix_of, factor_of, combine),
   112	         merge_explicit,
   113	         sort(default_sort_key))
   114	
   115	canonicalize = exhaust(condition(lambda x: isinstance(x, MatAdd),
   116	                                 do_one(*rules)))
   117
```

---

## STEP 12

### RESPONSE
```
Now let's look at the `_coeff_isneg` function which is imported in pretty.py:
```

### ACTION
```
grep -r "_coeff_isneg" /testbed --include="*.py" | head -5
```

### OBSERVATION
```
/testbed/sympy/simplify/cse_main.py:from sympy.core.function import _coeff_isneg
/testbed/sympy/simplify/cse_main.py:        if _coeff_isneg(expr):
/testbed/sympy/simplify/cse_main.py:            if _coeff_isneg(exp):
/testbed/sympy/simplify/simplify.py:from sympy.core.function import expand_log, count_ops, _mexpand, _coeff_isneg, nfloat
/testbed/sympy/simplify/simplify.py:    if _coeff_isneg(expr):
grep: write error: Broken pipe
```

---

## STEP 13

### ACTION
```
find /testbed -name "*.py" | xargs grep -l "def _coeff_isneg" | head -1
```

### OBSERVATION
```
/testbed/sympy/core/function.py
```

---

## STEP 14

### ACTION
```
str_replace_editor view /testbed/sympy/core/function.py  --view_range 1 100
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/core/function.py:
     1	"""
     2	There are three types of functions implemented in SymPy:
     3	
     4	    1) defined functions (in the sense that they can be evaluated) like
     5	       exp or sin; they have a name and a body:
     6	           f = exp
     7	    2) undefined function which have a name but no body. Undefined
     8	       functions can be defined using a Function class as follows:
     9	           f = Function('f')
    10	       (the result will be a Function instance)
    11	    3) anonymous function (or lambda function) which have a body (defined
    12	       with dummy variables) but have no name:
    13	           f = Lambda(x, exp(x)*x)
    14	           f = Lambda((x, y), exp(x)*y)
    15	    The fourth type of functions are composites, like (sin + cos)(x); these work in
    16	    SymPy core, but are not yet part of SymPy.
    17	
    18	    Examples
    19	    ========
    20	
    21	    >>> import sympy
    22	    >>> f = sympy.Function("f")
    23	    >>> from sympy.abc import x
    24	    >>> f(x)
    25	    f(x)
    26	    >>> print(sympy.srepr(f(x).func))
    27	    Function('f')
    28	    >>> f(x).args
    29	    (x,)
    30	
    31	"""
    32	from __future__ import print_function, division
    33	
    34	from .add import Add
    35	from .assumptions import ManagedProperties, _assume_defined
    36	from .basic import Basic
    37	from .cache import cacheit
    38	from .compatibility import iterable, is_sequence, as_int, ordered
    39	from .decorators import _sympifyit
    40	from .expr import Expr, AtomicExpr
    41	from .numbers import Rational, Float
    42	from .operations import LatticeOp
    43	from .rules import Transform
    44	from .singleton import S
    45	from .sympify import sympify
    46	
    47	from sympy.core.containers import Tuple, Dict
    48	from sympy.core.logic import fuzzy_and
    49	from sympy.core.compatibility import string_types, with_metaclass, range
    50	from sympy.utilities import default_sort_key
    51	from sympy.utilities.misc import filldedent
    52	from sympy.utilities.iterables import uniq
    53	from sympy.core.evaluate import global_evaluate
    54	
    55	import sys
    56	
    57	import mpmath
    58	import mpmath.libmp as mlib
    59	
    60	import inspect
    61	import collections
    62	
    63	def _coeff_isneg(a):
    64	    """Return True if the leading Number is negative.
    65	
    66	    Examples
    67	    ========
    68	
    69	    >>> from sympy.core.function import _coeff_isneg
    70	    >>> from sympy import S, Symbol, oo, pi
    71	    >>> _coeff_isneg(-3*pi)
    72	    True
    73	    >>> _coeff_isneg(S(3))
    74	    False
    75	    >>> _coeff_isneg(-oo)
    76	    True
    77	    >>> _coeff_isneg(Symbol('n', negative=True)) # coeff is 1
    78	    False
    79	
    80	    """
    81	
    82	    if a.is_Mul:
    83	        a = a.args[0]
    84	    return a.is_Number and a.is_negative
    85	
    86	
    87	class PoleError(Exception):
    88	    pass
    89	
    90	
    91	class ArgumentIndexError(ValueError):
    92	    def __str__(self):
    93	        return ("Invalid operation with argument number %s for Function %s" %
    94	               (self.args[1], self.args[0]))
    95	
    96	def _getnargs(cls):
    97	    if hasattr(cls, 'eval'):
    98	        if sys.version_info < (3, ):
    99	            return _getnargs_old(cls.eval)
   100	        else:
```

---

## STEP 15

### RESPONSE
```
Now I have a good understanding of the issue. Let's create a script to reproduce the error:
```

### ACTION
```
str_replace_editor create /testbed/reproduce_error.py --file_text 'from sympy import MatrixSymbol, pprint, Symbol, init_printing

# Initialize pretty printing
init_printing()

# Define the matrix symbols
n = Symbol('"'"'n'"'"')
x = MatrixSymbol('"'"'x'"'"', n, n)
y_star = MatrixSymbol('"'"'y*'"'"', n, n)

# Try to pretty print the sum
print("Attempting to pretty print x + y*:")
pprint(x + y_star)'
```

### OBSERVATION
```
File created successfully at: /testbed/reproduce_error.py
```

---

## STEP 16

### RESPONSE
```
Let's run the script to reproduce the error:
```

### ACTION
```
cd /testbed && python reproduce_error.py
```

### OBSERVATION
```
ERROR:
  /testbed/sympy/core/basic.py:3: DeprecationWarning: Using or importing the ABCs from 'collections' instead of from 'collections.abc' is deprecated since Python 3.3, and in 3.10 it will stop working
    from collections import Mapping, defaultdict
  /testbed/sympy/core/expr.py:12: DeprecationWarning: Using or importing the ABCs from 'collections' instead of from 'collections.abc' is deprecated since Python 3.3, and in 3.10 it will stop working
    from collections import defaultdict, Iterable
  /testbed/sympy/core/containers.py:271: DeprecationWarning: Using or importing the ABCs from 'collections' instead of from 'collections.abc' is deprecated since Python 3.3, and in 3.10 it will stop working
    class OrderedSet(collections.MutableSet):
  /testbed/sympy/solvers/diophantine.py:3188: SyntaxWarning: "is" with a literal. Did you mean "=="?
    if feasible is 1:  # it's prime and k == 2
  /testbed/sympy/plotting/plot.py:28: DeprecationWarning: Using or importing the ABCs from 'collections' instead of from 'collections.abc' is deprecated since Python 3.3, and in 3.10 it will stop working
    from collections import Callable
  Attempting to pretty print x + y*:
  Traceback (most recent call last):
    File "/testbed/sympy/core/sympify.py", line 368, in sympify
      expr = parse_expr(a, local_dict=locals, transformations=transformations, evaluate=evaluate)
    File "/testbed/sympy/parsing/sympy_parser.py", line 950, in parse_expr
      return eval_expr(code, local_dict, global_dict)
    File "/testbed/sympy/parsing/sympy_parser.py", line 862, in eval_expr
      expr = eval(
    File "<string>", line 1
      Symbol ('y' )*
                   ^
  SyntaxError: unexpected EOF while parsing
  
  During handling of the above exception, another exception occurred:
  
  Traceback (most recent call last):
    File "/testbed/reproduce_error.py", line 13, in <module>
      pprint(x + y_star)
    File "/testbed/sympy/printing/pretty/pretty.py", line 2369, in pretty_print
      print(pretty(expr, wrap_line=wrap_line, num_columns=num_columns,
    File "/testbed/sympy/printing/pretty/pretty.py", line 2331, in pretty
      return pp.doprint(expr)
    File "/testbed/sympy/printing/pretty/pretty.py", line 62, in doprint
      return self._print(expr).render(**self._settings)
    File "/testbed/sympy/printing/printer.py", line 274, in _print
      return getattr(self, printmethod)(expr, *args, **kwargs)
    File "/testbed/sympy/printing/pretty/pretty.py", line 828, in _print_MatAdd
      if S(item.args[0]).is_negative:
    File "/testbed/sympy/core/sympify.py", line 370, in sympify
      raise SympifyError('could not parse %r' % a, exc)
  sympy.core.sympify.SympifyError: Sympify of expression 'could not parse 'y*'' failed, because of exception being raised:
  SyntaxError: unexpected EOF while parsing (<string>, line 1)
```

---

## STEP 17

### RESPONSE
```
Great, I've reproduced the error. Now I understand the issue better:

1. In the `_print_MatAdd` method, it's trying to check if the first argument of each term is negative using `S(item.args[0]).is_negative`.
2. When the matrix symbol has a name with special characters like `y*`, it tries to sympify the string `'y*'` which fails with a syntax error.

Let's fix the issue by modifying the `_print_MatAdd` method to use `_coeff_isneg` function instead of trying to sympify the matrix symbol name:
```

### ACTION
```
str_replace_editor str_replace /testbed/sympy/printing/pretty/pretty.py   --old_str '    def _print_MatAdd(self, expr):
        s = None
        for item in expr.args:
            pform = self._print(item)
            if s is None:
                s = pform     # First element
            else:
                if S(item.args[0]).is_negative:
                    s = prettyForm(*stringPict.next(s, '"'"' '"'"'))
                    pform = self._print(item)
                else:
                    s = prettyForm(*stringPict.next(s, '"'"' + '"'"'))
                s = prettyForm(*stringPict.next(s, pform))

        return s' --new_str '    def _print_MatAdd(self, expr):
        s = None
        for item in expr.args:
            pform = self._print(item)
            if s is None:
                s = pform     # First element
            else:
                if _coeff_isneg(item):
                    s = prettyForm(*stringPict.next(s, '"'"' '"'"'))
                    pform = self._print(item)
                else:
                    s = prettyForm(*stringPict.next(s, '"'"' + '"'"'))
                s = prettyForm(*stringPict.next(s, pform))

        return s'
```

### OBSERVATION
```
The file /testbed/sympy/printing/pretty/pretty.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/sympy/printing/pretty/pretty.py:
   816	    def _print_BlockMatrix(self, B):
   817	        if B.blocks.shape == (1, 1):
   818	            return self._print(B.blocks[0, 0])
   819	        return self._print(B.blocks)
   820	
   821	    def _print_MatAdd(self, expr):
   822	        s = None
   823	        for item in expr.args:
   824	            pform = self._print(item)
   825	            if s is None:
   826	                s = pform     # First element
   827	            else:
   828	                if _coeff_isneg(item):
   829	                    s = prettyForm(*stringPict.next(s, ' '))
   830	                    pform = self._print(item)
   831	                else:
   832	                    s = prettyForm(*stringPict.next(s, ' + '))
   833	                s = prettyForm(*stringPict.next(s, pform))
   834	
   835	        return s
   836	
   837	    def _print_MatMul(self, expr):
   838	        args = list(expr.args)
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 18

### RESPONSE
```
Now let's run our script again to see if the error is fixed:
```

### ACTION
```
cd /testbed && python reproduce_error.py
```

### OBSERVATION
```
/testbed/sympy/core/basic.py:3: DeprecationWarning: Using or importing the ABCs from 'collections' instead of from 'collections.abc' is deprecated since Python 3.3, and in 3.10 it will stop working
  from collections import Mapping, defaultdict
/testbed/sympy/core/expr.py:12: DeprecationWarning: Using or importing the ABCs from 'collections' instead of from 'collections.abc' is deprecated since Python 3.3, and in 3.10 it will stop working
  from collections import defaultdict, Iterable
/testbed/sympy/core/containers.py:271: DeprecationWarning: Using or importing the ABCs from 'collections' instead of from 'collections.abc' is deprecated since Python 3.3, and in 3.10 it will stop working
  class OrderedSet(collections.MutableSet):
/testbed/sympy/plotting/plot.py:28: DeprecationWarning: Using or importing the ABCs from 'collections' instead of from 'collections.abc' is deprecated since Python 3.3, and in 3.10 it will stop working
  from collections import Callable
Attempting to pretty print x + y*:
x + y*
```

---

## STEP 19

### RESPONSE
```
Great! The error is fixed. Now let's test with a few more edge cases to make sure our fix is robust:
```

### ACTION
```
str_replace_editor create /testbed/test_edge_cases.py --file_text 'from sympy import MatrixSymbol, pprint, Symbol, init_printing

# Initialize pretty printing
init_printing()

# Define the matrix symbols
n = Symbol('"'"'n'"'"')
x = MatrixSymbol('"'"'x'"'"', n, n)
y_star = MatrixSymbol('"'"'y*'"'"', n, n)
z_plus = MatrixSymbol('"'"'z+'"'"', n, n)
neg_a = -MatrixSymbol('"'"'a'"'"', n, n)
neg_b_star = -MatrixSymbol('"'"'b*'"'"', n, n)

# Test various combinations
print("1. x + y*:")
pprint(x + y_star)

print("\n2. x + z+:")
pprint(x + z_plus)

print("\n3. -a + x:")
pprint(neg_a + x)

print("\n4. -b* + x:")
pprint(neg_b_star + x)

print("\n5. x + y* + z+:")
pprint(x + y_star + z_plus)

print("\n6. -a + x + y*:")
pprint(neg_a + x + y_star)

print("\n7. x + (-a):")
pprint(x + neg_a)

print("\n8. x + (-b*):")
pprint(x + neg_b_star)'
```

### OBSERVATION
```
File created successfully at: /testbed/test_edge_cases.py
```

---

## STEP 20

### ACTION
```
cd /testbed && python test_edge_cases.py
```

### OBSERVATION
```
/testbed/sympy/core/basic.py:3: DeprecationWarning: Using or importing the ABCs from 'collections' instead of from 'collections.abc' is deprecated since Python 3.3, and in 3.10 it will stop working
  from collections import Mapping, defaultdict
/testbed/sympy/core/expr.py:12: DeprecationWarning: Using or importing the ABCs from 'collections' instead of from 'collections.abc' is deprecated since Python 3.3, and in 3.10 it will stop working
  from collections import defaultdict, Iterable
/testbed/sympy/core/containers.py:271: DeprecationWarning: Using or importing the ABCs from 'collections' instead of from 'collections.abc' is deprecated since Python 3.3, and in 3.10 it will stop working
  class OrderedSet(collections.MutableSet):
/testbed/sympy/plotting/plot.py:28: DeprecationWarning: Using or importing the ABCs from 'collections' instead of from 'collections.abc' is deprecated since Python 3.3, and in 3.10 it will stop working
  from collections import Callable
1. x + y*:
x + y*

2. x + z+:
x + z+

3. -a + x:
-a + x

4. -b* + x:
-b* + x

5. x + y* + z+:
x + y* + z+

6. -a + x + y*:
-a + x + y*

7. x + (-a):
-a + x

8. x + (-b*):
-b* + x
```

---

## STEP 21

### RESPONSE
```
Perfect! All the edge cases are working correctly. Let's summarize what we did:

1. We identified the issue in the `_print_MatAdd` method in `/testbed/sympy/printing/pretty/pretty.py`.
2. The problem was that it was using `S(item.args[0]).is_negative` to check if the coefficient is negative, which fails when the matrix symbol has a name with special characters like `y*`.
3. We fixed the issue by replacing `S(item.args[0]).is_negative` with `_coeff_isneg(item)`, which is a more robust way to check if the coefficient is negative.
4. We tested our fix with various edge cases, including matrix symbols with special characters and negative coefficients, and confirmed that it works correctly.

The fix is minimal and focused on the specific issue mentioned in the PR description. It avoids using sympify on string arguments from MatrixSymbol, which was the root cause of the error.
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
diff --git a/reproduce_error.py b/reproduce_error.py
new file mode 100644
index 0000000000..0a74a788cc
--- /dev/null
+++ b/reproduce_error.py
@@ -0,0 +1,13 @@
+from sympy import MatrixSymbol, pprint, Symbol, init_printing
+
+# Initialize pretty printing
+init_printing()
+
+# Define the matrix symbols
+n = Symbol('n')
+x = MatrixSymbol('x', n, n)
+y_star = MatrixSymbol('y*', n, n)
+
+# Try to pretty print the sum
+print("Attempting to pretty print x + y*:")
+pprint(x + y_star)
\ No newline at end of file
diff --git a/sympy/printing/pretty/pretty.py b/sympy/printing/pretty/pretty.py
index 0545797d5f..968bceac9d 100644
--- a/sympy/printing/pretty/pretty.py
+++ b/sympy/printing/pretty/pretty.py
@@ -825,7 +825,7 @@ def _print_MatAdd(self, expr):
             if s is None:
                 s = pform     # First element
             else:
-                if S(item.args[0]).is_negative:
+                if _coeff_isneg(item):
                     s = prettyForm(*stringPict.next(s, ' '))
                     pform = self._print(item)
                 else:
diff --git a/test_edge_cases.py b/test_edge_cases.py
new file mode 100644
index 0000000000..4c44417b7a
--- /dev/null
+++ b/test_edge_cases.py
@@ -0,0 +1,37 @@
+from sympy import MatrixSymbol, pprint, Symbol, init_printing
+
+# Initialize pretty printing
+init_printing()
+
+# Define the matrix symbols
+n = Symbol('n')
+x = MatrixSymbol('x', n, n)
+y_star = MatrixSymbol('y*', n, n)
+z_plus = MatrixSymbol('z+', n, n)
+neg_a = -MatrixSymbol('a', n, n)
+neg_b_star = -MatrixSymbol('b*', n, n)
+
+# Test various combinations
+print("1. x + y*:")
+pprint(x + y_star)
+
+print("\n2. x + z+:")
+pprint(x + z_plus)
+
+print("\n3. -a + x:")
+pprint(neg_a + x)
+
+print("\n4. -b* + x:")
+pprint(neg_b_star + x)
+
+print("\n5. x + y* + z+:")
+pprint(x + y_star + z_plus)
+
+print("\n6. -a + x + y*:")
+pprint(neg_a + x + y_star)
+
+print("\n7. x + (-a):")
+pprint(x + neg_a)
+
+print("\n8. x + (-b*):")
+pprint(x + neg_b_star)
\ No newline at end of file

</diff>
```

---

## STEP 22

### RESPONSE
```
Let me remove the test scripts and submit again:
```

### ACTION
```
rm /testbed/reproduce_error.py /testbed/test_edge_cases.py
```

---

## STEP 23

### ACTION
```
submit
```

### OBSERVATION
```
diff --git a/sympy/printing/pretty/pretty.py b/sympy/printing/pretty/pretty.py
index 0545797d5f..968bceac9d 100644
--- a/sympy/printing/pretty/pretty.py
+++ b/sympy/printing/pretty/pretty.py
@@ -825,7 +825,7 @@ def _print_MatAdd(self, expr):
             if s is None:
                 s = pform     # First element
             else:
-                if S(item.args[0]).is_negative:
+                if _coeff_isneg(item):
                     s = prettyForm(*stringPict.next(s, ' '))
                     pform = self._print(item)
                 else:

```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/sympy/printing/pretty/pretty.py b/sympy/printing/pretty/pretty.py
--- a/sympy/printing/pretty/pretty.py
+++ b/sympy/printing/pretty/pretty.py
@@ -825,7 +825,8 @@ def _print_MatAdd(self, expr):
             if s is None:
                 s = pform     # First element
             else:
-                if S(item.args[0]).is_negative:
+                coeff = item.as_coeff_mmul()[0]
+                if _coeff_isneg(S(coeff)):
                     s = prettyForm(*stringPict.next(s, ' '))
                     pform = self._print(item)
                 else:

```

