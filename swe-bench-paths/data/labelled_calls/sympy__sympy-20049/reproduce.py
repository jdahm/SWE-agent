import sympy as sm
import sympy.physics.mechanics as me

A = me.ReferenceFrame('A')
q = me.dynamicsymbols('q')
B = A.orientnew('B', 'Axis', (q, A.x))
print("Angular velocity of B in A:", B.ang_vel_in(A))

P = me.Point('P')
Q = me.Point('Q')
r = q*A.x + 2*q*A.y
Q.set_pos(P, r)

try:
    print("Velocity of Q in A:", Q.vel(A))
except ValueError as e:
    print("Error:", e)

print("Expected result (r.dt(A)):", r.dt(A))
