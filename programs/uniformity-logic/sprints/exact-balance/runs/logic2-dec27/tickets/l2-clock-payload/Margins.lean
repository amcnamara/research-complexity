import Std

/-! Numerical implications of reserving the first two seed bits.
    There are z suffixes under each two-bit prefix. -/
namespace PayloadShell

theorem prefixLow {z a : Nat} (h : 8*a ≤ z) :
    3*(z+2*a) ≤ 4*z := by omega

theorem prefixHigh {z a : Nat} (h : 7*z ≤ 8*a) :
    2*(4*z) ≤ 3*(z+2*a) := by omega

theorem locations (N Q base u t M : Nat) (lo : N ≤ base)
    (top : base+Q ≤ 2*N) (hu : u < Q) (ht : t < Q)
    (small : 2*Q ≤ N) (samples : M ≤ N) :
    4*N ≤ 4*base+t ∧ 4*base+t < 8*N ∧
      2*(base+u)+M+1 ≤ 4*base+t := by omega

theorem distinctCopies (base t t' : Nat)
    (h : 4*base+t = 4*base+t') : t = t' := by omega

theorem forcedMajority {n bad good : Nat}
    (few : 2*bad < n) (cover : n ≤ bad+good) : bad < good := by omega

#print axioms prefixLow
#print axioms prefixHigh
#print axioms locations
#print axioms distinctCopies
#print axioms forcedMajority
end PayloadShell
