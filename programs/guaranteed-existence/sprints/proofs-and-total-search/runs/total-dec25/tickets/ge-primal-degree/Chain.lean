import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/- One vertex enters a prescribed chain. A skipped vertex in a different
   leaf's interpolation splits one weight. Internal positions replace an
   edge of the chain. No idempotence or assumption on the signs is used. -/

namespace ChainTransfer
open Finset
variable {R : Type*} [CommRing R]

theorem splitGap (a b z f : R) :
    (a-z)*f + (z-b)*f = (a-b)*f := by ring

-- t = a beats b, x = a beats the inserted vertex, y = b beats it.
def cycles (t x y : R) := t*y*(1-x) + (1-t)*x*(1-y)

theorem exchange (t x y : R) :
    x*(1-y) - t*(x-y) = cycles t x y := by
  unfold cycles
  ring

/-- J is the full old chain. rest j omits the edge at j. The two endpoint
    terms (endSum) coincide before and after insertion. The weights w can
    include the gap values and all the other leaf interpolations. -/
theorem insertAll {I : Type*} (s : Finset I)
    (rest edge x y w : I → R) (J endSum : R)
    (h : ∀ j ∈ s, rest j * edge j = J) :
    (endSum + ∑ j ∈ s, rest j * (x j * (1 - y j)) * w j) -
    (endSum + ∑ j ∈ s, J * (x j - y j) * w j) =
    ∑ j ∈ s, rest j * cycles (edge j) (x j) (y j) * w j := by
  rw [add_sub_add_left_eq_sub, ← Finset.sum_sub_distrib]
  refine sum_congr rfl fun j hj => ?_
  rw [← h j hj, ← exchange]
  ring

#print axioms splitGap
#print axioms exchange
#print axioms insertAll
end ChainTransfer
