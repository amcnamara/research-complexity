import Mathlib.Tactic.Ring

/-! Local identities for independent comparison bits. No consistency or
    idempotence assumptions are needed in these equalities. -/
namespace OrderedPairs

/-- Pair violations with their signs. -/
def error (x y : ℤ) : ℤ := x*y - (1-x)*(1-y)

/-- Change a single directed comparison while keeping its context. -/
theorem change (x y guard : ℤ) :
    guard*x = guard*(1-y) + guard*error x y := by
  unfold error
  ring

/-- With center v, variables p = Xij, u = Xiv, w = Xjv.
    The second term uses the transitivity violation ijv. -/
theorem path (p u w guard : ℤ) :
    guard*p*(1-u) =
      p*(guard*(1-u)*(1-w)) + guard*(p*w*(1-u)) := by ring

/-- The opposite center i has incoming comparisons r = Xji, s = Xvi. -/
theorem three (p u w r s : ℤ) :
    p = p*((1-u)*(1-w)) + p*w*(1-u) +
        (1-r)*(1-s) + u*error p r + (1-r)*error u s := by
  unfold error
  ring

/-- Directed edges a = Xba, b = Xcd, c = Xbc, with reversed bits x,y,z.
    Each of the first two expressions admits the path expansion above. -/
theorem four (a b c x y z : ℤ) :
    a*b = (1-x)*b*(1-z) + (1-y)*a*(1-c) +
        b*c*error a x + b*(1-x)*error c z + a*(1-c)*error b y := by
  unfold error
  ring

theorem twoPairs (a b x y : ℤ) :
    (1:ℤ) = a*b + a*y + x*b + x*y - (b+y)*error a x - error b y := by
  unfold error
  ring

/-- A prescribed change on a fully oriented tree. Reversing one direction
    flips its top coefficient. -/
theorem complement (both x y : ℤ) (h : both = 0) (s : y = -x) :
    (both - x - y : ℤ) = 0 := by
  rw [h, s]
  ring

end OrderedPairs

#print axioms OrderedPairs.change
#print axioms OrderedPairs.path
#print axioms OrderedPairs.three
#print axioms OrderedPairs.four
#print axioms OrderedPairs.twoPairs
#print axioms OrderedPairs.complement
