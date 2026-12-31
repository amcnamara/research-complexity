import Mathlib.Algebra.Field.ZMod
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Ring

namespace LoopArea

abbrev K := ZMod 2

/-- Parity of occurrences with both coordinates changing around a closed
walk equals the shoelace sum. Use an arbitrary successor permutation. -/
theorem mixed_count {I : Type*} [Fintype I] (s : Equiv.Perm I)
    (x y : I → K) :
    (∑ i, (x (s i) - x i) * (y (s i) - y i)) =
      ∑ i, (x i * y (s i) - x (s i) * y i) := by
  have h2 : (2 : K) = 0 := by decide
  have h (a b c d : K) :
      (c-a)*(d-b) = (a*d-c*b) + (c*d-a*b) := by
    calc
      _ = (a*d-c*b) + (c*d-a*b) + 2*(a*b-a*d) := by ring
      _ = _ := by rw [h2, zero_mul, add_zero]
  simp_rw [h, Finset.sum_add_distrib, Finset.sum_sub_distrib]
  have vanish : ∑ i, x (s i) * y (s i) = ∑ i, x i * y i :=
    Equiv.sum_comp s (fun i => x i * y i)
  rw [vanish, sub_self, add_zero]

/-- The change indicators of type 10 have the same parity as those of
type 11. Exchange x and y for type 01. -/
theorem other_count {I : Type*} [Fintype I] (s : Equiv.Perm I)
    (x y : I → K) :
    (∑ i, (x (s i) - x i) * (1 - (y (s i) - y i))) =
    (∑ i, (x (s i) - x i) * (y (s i) - y i)) := by
  have h2 : (2 : K) = 0 := by decide
  have subeq (a b : K) : a * (1-b) = a + a*b := by
    calc
      _ = a + a*b - 2*(a*b) := by ring
      _ = _ := by rw [h2, zero_mul, sub_zero]
  simp_rw [subeq, Finset.sum_add_distrib]
  rw [Finset.sum_sub_distrib, Equiv.sum_comp s x, sub_self, zero_add]

#print axioms mixed_count
#print axioms other_count
end LoopArea
