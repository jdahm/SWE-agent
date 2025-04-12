# TRAJECTORY ANALYSIS

## Instance ID: sympy__sympy-22005

## Problem Statement
```
detection of infinite solution request
```python
>>> solve_poly_system((x - 1,), x, y)
Traceback (most recent call last):
...
NotImplementedError:
only zero-dimensional systems supported (finite number of solutions)
>>> solve_poly_system((y - 1,), x, y)  <--- this is not handled correctly
[(1,)]
```
```diff
diff --git a/sympy/solvers/polysys.py b/sympy/solvers/polysys.py
index b9809fd4e9..674322d4eb 100644
--- a/sympy/solvers/polysys.py
+++ b/sympy/solvers/polysys.py
@@ -240,7 +240,7 @@ def _solve_reduced_system(system, gens, entry=False):
 
         univariate = list(filter(_is_univariate, basis))
 
-        if len(univariate) == 1:
+        if len(univariate) == 1 and len(gens) == 1:
             f = univariate.pop()
         else:
             raise NotImplementedError(filldedent('''
diff --git a/sympy/solvers/tests/test_polysys.py b/sympy/solvers/tests/test_polysys.py
index 58419f8762..9e674a6fe6 100644
--- a/sympy/solvers/tests/test_polysys.py
+++ b/sympy/solvers/tests/test_polysys.py
@@ -48,6 +48,10 @@ def test_solve_poly_system():
     raises(NotImplementedError, lambda: solve_poly_system(
         [z, -2*x*y**2 + x + y**2*z, y**2*(-z - 4) + 2]))
     raises(PolynomialError, lambda: solve_poly_system([1/x], x))
+    raises(NotImplementedError, lambda: solve_poly_system(
+        Poly(x - 1, x, y), (x, y)))
+    raises(NotImplementedError, lambda: solve_poly_system(
+        Poly(y - 1, x, y), (x, y)))
 
 
 def test_solve_biquadratic():
```

```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to locate the relevant files.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "test_" | grep -E "poly|solvers" | sort
```

### OBSERVATION
```
/testbed/sympy/combinatorics/polyhedron.py
/testbed/sympy/functions/special/polynomials.py
/testbed/sympy/geometry/polygon.py
/testbed/sympy/integrals/intpoly.py
/testbed/sympy/matrices/solvers.py
/testbed/sympy/polys/__init__.py
/testbed/sympy/polys/agca/__init__.py
/testbed/sympy/polys/agca/extensions.py
/testbed/sympy/polys/agca/homomorphisms.py
/testbed/sympy/polys/agca/ideals.py
/testbed/sympy/polys/agca/modules.py
/testbed/sympy/polys/agca/tests/__init__.py
/testbed/sympy/polys/benchmarks/__init__.py
/testbed/sympy/polys/benchmarks/bench_galoispolys.py
/testbed/sympy/polys/benchmarks/bench_groebnertools.py
/testbed/sympy/polys/benchmarks/bench_solvers.py
/testbed/sympy/polys/compatibility.py
/testbed/sympy/polys/constructor.py
/testbed/sympy/polys/densearith.py
/testbed/sympy/polys/densebasic.py
/testbed/sympy/polys/densetools.py
/testbed/sympy/polys/dispersion.py
/testbed/sympy/polys/distributedmodules.py
/testbed/sympy/polys/domainmatrix.py
/testbed/sympy/polys/domains/__init__.py
/testbed/sympy/polys/domains/algebraicfield.py
/testbed/sympy/polys/domains/characteristiczero.py
/testbed/sympy/polys/domains/complexfield.py
/testbed/sympy/polys/domains/compositedomain.py
/testbed/sympy/polys/domains/domain.py
/testbed/sympy/polys/domains/domainelement.py
/testbed/sympy/polys/domains/expressiondomain.py
/testbed/sympy/polys/domains/expressionrawdomain.py
/testbed/sympy/polys/domains/field.py
/testbed/sympy/polys/domains/finitefield.py
/testbed/sympy/polys/domains/fractionfield.py
/testbed/sympy/polys/domains/gaussiandomains.py
/testbed/sympy/polys/domains/gmpyfinitefield.py
/testbed/sympy/polys/domains/gmpyintegerring.py
/testbed/sympy/polys/domains/gmpyrationalfield.py
/testbed/sympy/polys/domains/groundtypes.py
/testbed/sympy/polys/domains/integerring.py
/testbed/sympy/polys/domains/modularinteger.py
/testbed/sympy/polys/domains/mpelements.py
/testbed/sympy/polys/domains/old_fractionfield.py
/testbed/sympy/polys/domains/old_polynomialring.py
/testbed/sympy/polys/domains/polynomialring.py
/testbed/sympy/polys/domains/pythonfinitefield.py
/testbed/sympy/polys/domains/pythonintegerring.py
/testbed/sympy/polys/domains/pythonrational.py
/testbed/sympy/polys/domains/pythonrationalfield.py
/testbed/sympy/polys/domains/quotientring.py
/testbed/sympy/polys/domains/rationalfield.py
/testbed/sympy/polys/domains/realfield.py
/testbed/sympy/polys/domains/ring.py
/testbed/sympy/polys/domains/simpledomain.py
/testbed/sympy/polys/domains/tests/__init__.py
/testbed/sympy/polys/euclidtools.py
/testbed/sympy/polys/factortools.py
/testbed/sympy/polys/fglmtools.py
/testbed/sympy/polys/fields.py
/testbed/sympy/polys/galoistools.py
/testbed/sympy/polys/groebnertools.py
/testbed/sympy/polys/heuristicgcd.py
/testbed/sympy/polys/matrices/__init__.py
/testbed/sympy/polys/matrices/ddm.py
/testbed/sympy/polys/matrices/dense.py
/testbed/sympy/polys/matrices/domainmatrix.py
/testbed/sympy/polys/matrices/domainscalar.py
/testbed/sympy/polys/matrices/eigen.py
/testbed/sympy/polys/matrices/exceptions.py
/testbed/sympy/polys/matrices/linsolve.py
/testbed/sympy/polys/matrices/normalforms.py
/testbed/sympy/polys/matrices/sdm.py
/testbed/sympy/polys/matrices/tests/__init__.py
/testbed/sympy/polys/modulargcd.py
/testbed/sympy/polys/monomials.py
/testbed/sympy/polys/multivariate_resultants.py
/testbed/sympy/polys/numberfields.py
/testbed/sympy/polys/orderings.py
/testbed/sympy/polys/orthopolys.py
/testbed/sympy/polys/partfrac.py
/testbed/sympy/polys/polyclasses.py
/testbed/sympy/polys/polyconfig.py
/testbed/sympy/polys/polyerrors.py
/testbed/sympy/polys/polyfuncs.py
/testbed/sympy/polys/polymatrix.py
/testbed/sympy/polys/polyoptions.py
/testbed/sympy/polys/polyquinticconst.py
/testbed/sympy/polys/polyroots.py
/testbed/sympy/polys/polytools.py
/testbed/sympy/polys/polyutils.py
/testbed/sympy/polys/rationaltools.py
/testbed/sympy/polys/ring_series.py
/testbed/sympy/polys/rings.py
/testbed/sympy/polys/rootisolation.py
/testbed/sympy/polys/rootoftools.py
/testbed/sympy/polys/solvers.py
/testbed/sympy/polys/specialpolys.py
/testbed/sympy/polys/sqfreetools.py
/testbed/sympy/polys/subresultants_qq_zz.py
/testbed/sympy/polys/tests/__init__.py
/testbed/sympy/solvers/__init__.py
/testbed/sympy/solvers/benchmarks/__init__.py
/testbed/sympy/solvers/benchmarks/bench_solvers.py
/testbed/sympy/solvers/bivariate.py
/testbed/sympy/solvers/decompogen.py
/testbed/sympy/solvers/deutils.py
/testbed/sympy/solvers/diophantine/__init__.py
/testbed/sympy/solvers/diophantine/diophantine.py
/testbed/sympy/solvers/diophantine/tests/__init__.py
/testbed/sympy/solvers/inequalities.py
/testbed/sympy/solvers/ode/__init__.py
/testbed/sympy/solvers/ode/hypergeometric.py
/testbed/sympy/solvers/ode/lie_group.py
/testbed/sympy/solvers/ode/nonhomogeneous.py
/testbed/sympy/solvers/ode/ode.py
/testbed/sympy/solvers/ode/riccati.py
/testbed/sympy/solvers/ode/single.py
/testbed/sympy/solvers/ode/subscheck.py
/testbed/sympy/solvers/ode/systems.py
/testbed/sympy/solvers/ode/tests/__init__.py
/testbed/sympy/solvers/pde.py
/testbed/sympy/solvers/polysys.py
/testbed/sympy/solvers/recurr.py
/testbed/sympy/solvers/solvers.py
/testbed/sympy/solvers/solveset.py
/testbed/sympy/solvers/tests/__init__.py
```

---

## STEP 2

### RESPONSE
```
Based on the PR description, we need to focus on the file `/testbed/sympy/solvers/polysys.py` since that's the file mentioned in the diff. Let's examine this file:
```

### ACTION
```
str_replace_editor view /testbed/sympy/solvers/polysys.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/solvers/polysys.py:
     1	"""Solvers of systems of polynomial equations. """
     2	
     3	from sympy.core import S
     4	from sympy.polys import Poly, groebner, roots
     5	from sympy.polys.polytools import parallel_poly_from_expr
     6	from sympy.polys.polyerrors import (ComputationFailed,
     7	    PolificationFailed, CoercionFailed)
     8	from sympy.simplify import rcollect
     9	from sympy.utilities import default_sort_key, postfixes
    10	from sympy.utilities.misc import filldedent
    11	
    12	
    13	class SolveFailed(Exception):
    14	    """Raised when solver's conditions weren't met. """
    15	
    16	
    17	def solve_poly_system(seq, *gens, **args):
    18	    """
    19	    Solve a system of polynomial equations.
    20	
    21	    Parameters
    22	    ==========
    23	
    24	    seq: a list/tuple/set
    25	        Listing all the equations that are needed to be solved
    26	    gens: generators
    27	        generators of the equations in seq for which we want the
    28	        solutions
    29	    args: Keyword arguments
    30	        Special options for solving the equations
    31	
    32	    Returns
    33	    =======
    34	
    35	    List[Tuple]
    36	        A List of tuples. Solutions for symbols that satisfy the
    37	        equations listed in seq
    38	
    39	    Examples
    40	    ========
    41	
    42	    >>> from sympy import solve_poly_system
    43	    >>> from sympy.abc import x, y
    44	
    45	    >>> solve_poly_system([x*y - 2*y, 2*y**2 - x**2], x, y)
    46	    [(0, 0), (2, -sqrt(2)), (2, sqrt(2))]
    47	
    48	    """
    49	    try:
    50	        polys, opt = parallel_poly_from_expr(seq, *gens, **args)
    51	    except PolificationFailed as exc:
    52	        raise ComputationFailed('solve_poly_system', len(seq), exc)
    53	
    54	    if len(polys) == len(opt.gens) == 2:
    55	        f, g = polys
    56	
    57	        if all(i <= 2 for i in f.degree_list() + g.degree_list()):
    58	            try:
    59	                return solve_biquadratic(f, g, opt)
    60	            except SolveFailed:
    61	                pass
    62	
    63	    return solve_generic(polys, opt)
    64	
    65	
    66	def solve_biquadratic(f, g, opt):
    67	    """Solve a system of two bivariate quadratic polynomial equations.
    68	
    69	    Parameters
    70	    ==========
    71	
    72	    f: a single Expr or Poly
    73	        First equation
    74	    g: a single Expr or Poly
    75	        Second Equation
    76	    opt: an Options object
    77	        For specifying keyword arguments and generators
    78	
    79	    Returns
    80	    =======
    81	
    82	    List[Tuple]
    83	        A List of tuples. Solutions for symbols that satisfy the
    84	        equations listed in seq.
    85	
    86	    Examples
    87	    ========
    88	
    89	    >>> from sympy.polys import Options, Poly
    90	    >>> from sympy.abc import x, y
    91	    >>> from sympy.solvers.polysys import solve_biquadratic
    92	    >>> NewOption = Options((x, y), {'domain': 'ZZ'})
    93	
    94	    >>> a = Poly(y**2 - 4 + x, y, x, domain='ZZ')
    95	    >>> b = Poly(y*2 + 3*x - 7, y, x, domain='ZZ')
    96	    >>> solve_biquadratic(a, b, NewOption)
    97	    [(1/3, 3), (41/27, 11/9)]
    98	
    99	    >>> a = Poly(y + x**2 - 3, y, x, domain='ZZ')
   100	    >>> b = Poly(-y + x - 4, y, x, domain='ZZ')
   101	    >>> solve_biquadratic(a, b, NewOption)
   102	    [(7/2 - sqrt(29)/2, -sqrt(29)/2 - 1/2), (sqrt(29)/2 + 7/2, -1/2 + \
   103	      sqrt(29)/2)]
   104	    """
   105	    G = groebner([f, g])
   106	
   107	    if len(G) == 1 and G[0].is_ground:
   108	        return None
   109	
   110	    if len(G) != 2:
   111	        raise SolveFailed
   112	
   113	    x, y = opt.gens
   114	    p, q = G
   115	    if not p.gcd(q).is_ground:
   116	        # not 0-dimensional
   117	        raise SolveFailed
   118	
   119	    p = Poly(p, x, expand=False)
   120	    p_roots = [rcollect(expr, y) for expr in roots(p).keys()]
   121	
   122	    q = q.ltrim(-1)
   123	    q_roots = list(roots(q).keys())
   124	
   125	    solutions = []
   126	
   127	    for q_root in q_roots:
   128	        for p_root in p_roots:
   129	            solution = (p_root.subs(y, q_root), q_root)
   130	            solutions.append(solution)
   131	
   132	    return sorted(solutions, key=default_sort_key)
   133	
   134	
   135	def solve_generic(polys, opt):
   136	    """
   137	    Solve a generic system of polynomial equations.
   138	
   139	    Returns all possible solutions over C[x_1, x_2, ..., x_m] of a
   140	    set F = { f_1, f_2, ..., f_n } of polynomial equations,  using
   141	    Groebner basis approach. For now only zero-dimensional systems
   142	    are supported, which means F can have at most a finite number
   143	    of solutions.
   144	
   145	    The algorithm works by the fact that, supposing G is the basis
   146	    of F with respect to an elimination order  (here lexicographic
   147	    order is used), G and F generate the same ideal, they have the
   148	    same set of solutions. By the elimination property,  if G is a
   149	    reduced, zero-dimensional Groebner basis, then there exists an
   150	    univariate polynomial in G (in its last variable). This can be
   151	    solved by computing its roots. Substituting all computed roots
   152	    for the last (eliminated) variable in other elements of G, new
   153	    polynomial system is generated. Applying the above procedure
   154	    recursively, a finite number of solutions can be found.
   155	
   156	    The ability of finding all solutions by this procedure depends
   157	    on the root finding algorithms. If no solutions were found, it
   158	    means only that roots() failed, but the system is solvable. To
   159	    overcome this difficulty use numerical algorithms instead.
   160	
   161	    Parameters
   162	    ==========
   163	
   164	    polys: a list/tuple/set
   165	        Listing all the polynomial equations that are needed to be solved
   166	    opt: an Options object
   167	        For specifying keyword arguments and generators
   168	
   169	    Returns
   170	    =======
   171	
   172	    List[Tuple]
   173	        A List of tuples. Solutions for symbols that satisfy the
   174	        equations listed in seq
   175	
   176	    References
   177	    ==========
   178	
   179	    .. [Buchberger01] B. Buchberger, Groebner Bases: A Short
   180	    Introduction for Systems Theorists, In: R. Moreno-Diaz,
   181	    B. Buchberger, J.L. Freire, Proceedings of EUROCAST'01,
   182	    February, 2001
   183	
   184	    .. [Cox97] D. Cox, J. Little, D. O'Shea, Ideals, Varieties
   185	    and Algorithms, Springer, Second Edition, 1997, pp. 112
   186	
   187	    Examples
   188	    ========
   189	
   190	    >>> from sympy.polys import Poly, Options
   191	    >>> from sympy.solvers.polysys import solve_generic
   192	    >>> from sympy.abc import x, y
   193	    >>> NewOption = Options((x, y), {'domain': 'ZZ'})
   194	
   195	    >>> a = Poly(x - y + 5, x, y, domain='ZZ')
   196	    >>> b = Poly(x + y - 3, x, y, domain='ZZ')
   197	    >>> solve_generic([a, b], NewOption)
   198	    [(-1, 4)]
   199	
   200	    >>> a = Poly(x - 2*y + 5, x, y, domain='ZZ')
   201	    >>> b = Poly(2*x - y - 3, x, y, domain='ZZ')
   202	    >>> solve_generic([a, b], NewOption)
   203	    [(11/3, 13/3)]
   204	
   205	    >>> a = Poly(x**2 + y, x, y, domain='ZZ')
   206	    >>> b = Poly(x + y*4, x, y, domain='ZZ')
   207	    >>> solve_generic([a, b], NewOption)
   208	    [(0, 0), (1/4, -1/16)]
   209	    """
   210	    def _is_univariate(f):
   211	        """Returns True if 'f' is univariate in its last variable. """
   212	        for monom in f.monoms():
   213	            if any(monom[:-1]):
   214	                return False
   215	
   216	        return True
   217	
   218	    def _subs_root(f, gen, zero):
   219	        """Replace generator with a root so that the result is nice. """
   220	        p = f.as_expr({gen: zero})
   221	
   222	        if f.degree(gen) >= 2:
   223	            p = p.expand(deep=False)
   224	
   225	        return p
   226	
   227	    def _solve_reduced_system(system, gens, entry=False):
   228	        """Recursively solves reduced polynomial systems. """
   229	        if len(system) == len(gens) == 1:
   230	            zeros = list(roots(system[0], gens[-1]).keys())
   231	            return [(zero,) for zero in zeros]
   232	
   233	        basis = groebner(system, gens, polys=True)
   234	
   235	        if len(basis) == 1 and basis[0].is_ground:
   236	            if not entry:
   237	                return []
   238	            else:
   239	                return None
   240	
   241	        univariate = list(filter(_is_univariate, basis))
   242	
   243	        if len(univariate) == 1:
   244	            f = univariate.pop()
   245	        else:
   246	            raise NotImplementedError(filldedent('''
   247	                only zero-dimensional systems supported
   248	                (finite number of solutions)
   249	                '''))
   250	
   251	        gens = f.gens
   252	        gen = gens[-1]
   253	
   254	        zeros = list(roots(f.ltrim(gen)).keys())
   255	
   256	        if not zeros:
   257	            return []
   258	
   259	        if len(basis) == 1:
   260	            return [(zero,) for zero in zeros]
   261	
   262	        solutions = []
   263	
   264	        for zero in zeros:
   265	            new_system = []
   266	            new_gens = gens[:-1]
   267	
   268	            for b in basis[:-1]:
   269	                eq = _subs_root(b, gen, zero)
   270	
   271	                if eq is not S.Zero:
   272	                    new_system.append(eq)
   273	
   274	            for solution in _solve_reduced_system(new_system, new_gens):
   275	                solutions.append(solution + (zero,))
   276	
   277	        if solutions and len(solutions[0]) != len(gens):
   278	            raise NotImplementedError(filldedent('''
   279	                only zero-dimensional systems supported
   280	                (finite number of solutions)
   281	                '''))
   282	        return solutions
   283	
   284	    try:
   285	        result = _solve_reduced_system(polys, opt.gens, entry=True)
   286	    except CoercionFailed:
   287	        raise NotImplementedError
   288	
   289	    if result is not None:
   290	        return sorted(result, key=default_sort_key)
   291	    else:
   292	        return None
   293	
   294	
   295	def solve_triangulated(polys, *gens, **args):
   296	    """
   297	    Solve a polynomial system using Gianni-Kalkbrenner algorithm.
   298	
   299	    The algorithm proceeds by computing one Groebner basis in the ground
   300	    domain and then by iteratively computing polynomial factorizations in
   301	    appropriately constructed algebraic extensions of the ground domain.
   302	
   303	    Parameters
   304	    ==========
   305	
   306	    polys: a list/tuple/set
   307	        Listing all the equations that are needed to be solved
   308	    gens: generators
   309	        generators of the equations in polys for which we want the
   310	        solutions
   311	    args: Keyword arguments
   312	        Special options for solving the equations
   313	
   314	    Returns
   315	    =======
   316	
   317	    List[Tuple]
   318	        A List of tuples. Solutions for symbols that satisfy the
   319	        equations listed in polys
   320	
   321	    Examples
   322	    ========
   323	
   324	    >>> from sympy.solvers.polysys import solve_triangulated
   325	    >>> from sympy.abc import x, y, z
   326	
   327	    >>> F = [x**2 + y + z - 1, x + y**2 + z - 1, x + y + z**2 - 1]
   328	
   329	    >>> solve_triangulated(F, x, y, z)
   330	    [(0, 0, 1), (0, 1, 0), (1, 0, 0)]
   331	
   332	    References
   333	    ==========
   334	
   335	    1. Patrizia Gianni, Teo Mora, Algebraic Solution of System of
   336	    Polynomial Equations using Groebner Bases, AAECC-5 on Applied Algebra,
   337	    Algebraic Algorithms and Error-Correcting Codes, LNCS 356 247--257, 1989
   338	
   339	    """
   340	    G = groebner(polys, gens, polys=True)
   341	    G = list(reversed(G))
   342	
   343	    domain = args.get('domain')
   344	
   345	    if domain is not None:
   346	        for i, g in enumerate(G):
   347	            G[i] = g.set_domain(domain)
   348	
   349	    f, G = G[0].ltrim(-1), G[1:]
   350	    dom = f.get_domain()
   351	
   352	    zeros = f.ground_roots()
   353	    solutions = set()
   354	
   355	    for zero in zeros:
   356	        solutions.add(((zero,), dom))
   357	
   358	    var_seq = reversed(gens[:-1])
   359	    vars_seq = postfixes(gens[1:])
   360	
   361	    for var, vars in zip(var_seq, vars_seq):
   362	        _solutions = set()
   363	
   364	        for values, dom in solutions:
   365	            H, mapping = [], list(zip(vars, values))
   366	
   367	            for g in G:
   368	                _vars = (var,) + vars
   369	
   370	                if g.has_only_gens(*_vars) and g.degree(var) != 0:
   371	                    h = g.ltrim(var).eval(dict(mapping))
   372	
   373	                    if g.degree(var) == h.degree():
   374	                        H.append(h)
   375	
   376	            p = min(H, key=lambda h: h.degree())
   377	            zeros = p.ground_roots()
   378	
   379	            for zero in zeros:
   380	                if not zero.is_Rational:
   381	                    dom_zero = dom.algebraic_field(zero)
   382	                else:
   383	                    dom_zero = dom
   384	
   385	                _solutions.add(((zero,) + values, dom_zero))
   386	
   387	        solutions = _solutions
   388	
   389	    solutions = list(solutions)
   390	
   391	    for i, (solution, _) in enumerate(solutions):
   392	        solutions[i] = solution
   393	
   394	    return sorted(solutions, key=default_sort_key)
   395
```

---

## STEP 3

### RESPONSE
```
Now let's look at the test file mentioned in the PR description to understand the issue better:
```

### ACTION
```
str_replace_editor view /testbed/sympy/solvers/tests/test_polysys.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sympy/solvers/tests/test_polysys.py:
     1	"""Tests for solvers of systems of polynomial equations. """
     2	
     3	from sympy import (flatten, I, Integer, Poly, QQ, Rational, S, sqrt,
     4	    solve, symbols)
     5	from sympy.abc import x, y, z
     6	from sympy.polys import PolynomialError
     7	from sympy.solvers.polysys import (solve_poly_system,
     8	    solve_triangulated, solve_biquadratic, SolveFailed)
     9	from sympy.polys.polytools import parallel_poly_from_expr
    10	from sympy.testing.pytest import raises
    11	
    12	
    13	def test_solve_poly_system():
    14	    assert solve_poly_system([x - 1], x) == [(S.One,)]
    15	
    16	    assert solve_poly_system([y - x, y - x - 1], x, y) is None
    17	
    18	    assert solve_poly_system([y - x**2, y + x**2], x, y) == [(S.Zero, S.Zero)]
    19	
    20	    assert solve_poly_system([2*x - 3, y*Rational(3, 2) - 2*x, z - 5*y], x, y, z) == \
    21	        [(Rational(3, 2), Integer(2), Integer(10))]
    22	
    23	    assert solve_poly_system([x*y - 2*y, 2*y**2 - x**2], x, y) == \
    24	        [(0, 0), (2, -sqrt(2)), (2, sqrt(2))]
    25	
    26	    assert solve_poly_system([y - x**2, y + x**2 + 1], x, y) == \
    27	        [(-I*sqrt(S.Half), Rational(-1, 2)), (I*sqrt(S.Half), Rational(-1, 2))]
    28	
    29	    f_1 = x**2 + y + z - 1
    30	    f_2 = x + y**2 + z - 1
    31	    f_3 = x + y + z**2 - 1
    32	
    33	    a, b = sqrt(2) - 1, -sqrt(2) - 1
    34	
    35	    assert solve_poly_system([f_1, f_2, f_3], x, y, z) == \
    36	        [(0, 0, 1), (0, 1, 0), (1, 0, 0), (a, a, a), (b, b, b)]
    37	
    38	    solution = [(1, -1), (1, 1)]
    39	
    40	    assert solve_poly_system([Poly(x**2 - y**2), Poly(x - 1)]) == solution
    41	    assert solve_poly_system([x**2 - y**2, x - 1], x, y) == solution
    42	    assert solve_poly_system([x**2 - y**2, x - 1]) == solution
    43	
    44	    assert solve_poly_system(
    45	        [x + x*y - 3, y + x*y - 4], x, y) == [(-3, -2), (1, 2)]
    46	
    47	    raises(NotImplementedError, lambda: solve_poly_system([x**3 - y**3], x, y))
    48	    raises(NotImplementedError, lambda: solve_poly_system(
    49	        [z, -2*x*y**2 + x + y**2*z, y**2*(-z - 4) + 2]))
    50	    raises(PolynomialError, lambda: solve_poly_system([1/x], x))
    51	
    52	
    53	def test_solve_biquadratic():
    54	    x0, y0, x1, y1, r = symbols('x0 y0 x1 y1 r')
    55	
    56	    f_1 = (x - 1)**2 + (y - 1)**2 - r**2
    57	    f_2 = (x - 2)**2 + (y - 2)**2 - r**2
    58	    s = sqrt(2*r**2 - 1)
    59	    a = (3 - s)/2
    60	    b = (3 + s)/2
    61	    assert solve_poly_system([f_1, f_2], x, y) == [(a, b), (b, a)]
    62	
    63	    f_1 = (x - 1)**2 + (y - 2)**2 - r**2
    64	    f_2 = (x - 1)**2 + (y - 1)**2 - r**2
    65	
    66	    assert solve_poly_system([f_1, f_2], x, y) == \
    67	        [(1 - sqrt((2*r - 1)*(2*r + 1))/2, Rational(3, 2)),
    68	         (1 + sqrt((2*r - 1)*(2*r + 1))/2, Rational(3, 2))]
    69	
    70	    query = lambda expr: expr.is_Pow and expr.exp is S.Half
    71	
    72	    f_1 = (x - 1 )**2 + (y - 2)**2 - r**2
    73	    f_2 = (x - x1)**2 + (y - 1)**2 - r**2
    74	
    75	    result = solve_poly_system([f_1, f_2], x, y)
    76	
    77	    assert len(result) == 2 and all(len(r) == 2 for r in result)
    78	    assert all(r.count(query) == 1 for r in flatten(result))
    79	
    80	    f_1 = (x - x0)**2 + (y - y0)**2 - r**2
    81	    f_2 = (x - x1)**2 + (y - y1)**2 - r**2
    82	
    83	    result = solve_poly_system([f_1, f_2], x, y)
    84	
    85	    assert len(result) == 2 and all(len(r) == 2 for r in result)
    86	    assert all(len(r.find(query)) == 1 for r in flatten(result))
    87	
    88	    s1 = (x*y - y, x**2 - x)
    89	    assert solve(s1) == [{x: 1}, {x: 0, y: 0}]
    90	    s2 = (x*y - x, y**2 - y)
    91	    assert solve(s2) == [{y: 1}, {x: 0, y: 0}]
    92	    gens = (x, y)
    93	    for seq in (s1, s2):
    94	        (f, g), opt = parallel_poly_from_expr(seq, *gens)
    95	        raises(SolveFailed, lambda: solve_biquadratic(f, g, opt))
    96	    seq = (x**2 + y**2 - 2, y**2 - 1)
    97	    (f, g), opt = parallel_poly_from_expr(seq, *gens)
    98	    assert solve_biquadratic(f, g, opt) == [
    99	        (-1, -1), (-1, 1), (1, -1), (1, 1)]
   100	    ans = [(0, -1), (0, 1)]
   101	    seq = (x**2 + y**2 - 1, y**2 - 1)
   102	    (f, g), opt = parallel_poly_from_expr(seq, *gens)
   103	    assert solve_biquadratic(f, g, opt) == ans
   104	    seq = (x**2 + y**2 - 1, x**2 - x + y**2 - 1)
   105	    (f, g), opt = parallel_poly_from_expr(seq, *gens)
   106	    assert solve_biquadratic(f, g, opt) == ans
   107	
   108	
   109	def test_solve_triangulated():
   110	    f_1 = x**2 + y + z - 1
   111	    f_2 = x + y**2 + z - 1
   112	    f_3 = x + y + z**2 - 1
   113	
   114	    a, b = sqrt(2) - 1, -sqrt(2) - 1
   115	
   116	    assert solve_triangulated([f_1, f_2, f_3], x, y, z) == \
   117	        [(0, 0, 1), (0, 1, 0), (1, 0, 0)]
   118	
   119	    dom = QQ.algebraic_field(sqrt(2))
   120	
   121	    assert solve_triangulated([f_1, f_2, f_3], x, y, z, domain=dom) == \
   122	        [(0, 0, 1), (0, 1, 0), (1, 0, 0), (a, a, a), (b, b, b)]
   123	
   124	
   125	def test_solve_issue_3686():
   126	    roots = solve_poly_system([((x - 5)**2/250000 + (y - Rational(5, 10))**2/250000) - 1, x], x, y)
   127	    assert roots == [(0, S.Half - 15*sqrt(1111)), (0, S.Half + 15*sqrt(1111))]
   128	
   129	    roots = solve_poly_system([((x - 5)**2/250000 + (y - 5.0/10)**2/250000) - 1, x], x, y)
   130	    # TODO: does this really have to be so complicated?!
   131	    assert len(roots) == 2
   132	    assert roots[0][0] == 0
   133	    assert roots[0][1].epsilon_eq(-499.474999374969, 1e12)
   134	    assert roots[1][0] == 0
   135	    assert roots[1][1].epsilon_eq(500.474999374969, 1e12)
   136
```

---

## STEP 4

### RESPONSE
```
Based on the PR description and the code examination, I can identify the issue:

The problem is in the `_solve_reduced_system` function in `/testbed/sympy/solvers/polysys.py` around line 243. The current code checks if there's a single univariate polynomial in the basis, but it doesn't check if the number of generators matches the number of variables in the system.

The PR description shows that when solving a system with `(y - 1,)` with variables `x, y`, the function incorrectly returns `[(1,)]` instead of raising a `NotImplementedError` for infinite solutions. This happens because the system has a univariate polynomial in `y` but two variables (`x` and `y`), which means there are infinite solutions (any value of `x` with `y=1`).

The fix proposed in the PR description is to modify line 243 from:
```python
if len(univariate) == 1:
```
to:
```python
if len(univariate) == 1 and len(gens) == 1:
```

This change ensures that the system only proceeds with a univariate polynomial if there's only one generator, which means the system has a finite number of solutions.

The necessary change is to modify the file `/testbed/sympy/solvers/polysys.py` at line 243 as shown in the PR description.
```

### ACTION
```
submit
```

### OBSERVATION
```
Thank you for your work on this issue. If you are certain that you have read all relevant files and identified the issue, run the submit command again to confirm.
```

---

## STEP 5

### ACTION
```
submit
```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/sympy/solvers/polysys.py b/sympy/solvers/polysys.py
--- a/sympy/solvers/polysys.py
+++ b/sympy/solvers/polysys.py
@@ -240,6 +240,12 @@ def _solve_reduced_system(system, gens, entry=False):
 
         univariate = list(filter(_is_univariate, basis))
 
+        if len(basis) < len(gens):
+            raise NotImplementedError(filldedent('''
+                only zero-dimensional systems supported
+                (finite number of solutions)
+                '''))
+
         if len(univariate) == 1:
             f = univariate.pop()
         else:

```

