import Std

/- Numeric consequences of the visit and residue bounds.
The graph-to-inequality deductions are external. -/
namespace Four

theorem rigid (f u extra special : Nat)
    (sites : u ≤ 14) (cycles : 2*f+2 ≤ u)
    (visits : 14+u+extra ≤ 5*f)
    (excess : special ≤ extra)
    (odd : f ≤ 2*special+extra) :
    f = 6 ∧ u = 14 ∧ special = 2 ∧ extra = 2 ∧ 14+u+extra = 5*f := by
  omega

-- The extracted coefficient uses only the six flags on the two sites.
def atSite (m : Nat) : Nat := m*(m-1)/2 + (if m = 3 then 1 else 0)

def term (a b c d e f : Nat) (parallel : Bool) : Int :=
  let lost := atSite (a+b+c) + atSite (d+e+f) +
     2*(if parallel then a*d+b*e+c*f else a*b+c*d+e*f)
  if lost = 6 then (-1 : Int)^(a+b+c+d+e+f) else 0

def both (g : Nat → Int) := g 0 + g 1

def total (parallel : Bool) : Int :=
  both fun a => both fun b => both fun c =>
    both fun d => both fun e => both fun f =>
      term a b c d e f parallel

theorem parallelWeight : total true = 9 := by decide +kernel
theorem loopWeight : total false = 3 := by decide +kernel

-- After multiplying the sum of the two normalized magnitudes by eight.
theorem noCancellation (p s a b : Nat) (ha : a ≤ 8*s) (hb : b ≤ 8*s)
    (large : 120+72*s < p) :
    (6*(16+a) + 3*(8+b)) % p ≠ 0 := by
  rw [Nat.mod_eq_of_lt (by omega)]
  omega

#print axioms rigid
#print axioms parallelWeight
#print axioms loopWeight
#print axioms noCancellation
end Four
