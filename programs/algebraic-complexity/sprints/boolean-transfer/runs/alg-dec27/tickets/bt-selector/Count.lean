import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace SelectorCount
open Finset

/-- Counts of lines and planes on a blocked step. -/
theorem rank_five (lines planes : ℕ) (participants : 3 ≤ lines + planes)
    (conflicts : 6 ≤ lines + 3 * planes) : 5 ≤ lines + 2 * planes := by
  omega

/-- Sum the terminal branch degree inequalities without assuming
that the same branch participates in every blocked step. -/
theorem weighted {ι : Type} (s : Finset ι) (h : ι → ℕ) (D d a t q : ℕ)
    (drops : D ≤ a + t + d)
    (degree : ∀ i ∈ s, h i + d ≤ q + 1)
    (promoted : 3 * t ≤ ∑ i ∈ s, h i) :
    s.card * D + 3 * t ≤ s.card * (a + q + 1 + t) := by
  have cost : (∑ i ∈ s, h i) + s.card*d ≤ s.card*(q+1) := by
    simpa only [Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul, Nat.cast_id, Nat.mul_add] using
      (sum_le_sum degree)
  calc
    _ ≤ s.card * (a + t + d) + ∑ i ∈ s, h i :=
      Nat.add_le_add (Nat.mul_le_mul_left s.card drops) promoted
    _ = s.card*(a+t) + ((∑ i ∈ s, h i) + s.card*d) := by ring
    _ ≤ s.card*(a+t) + s.card*(q+1) := Nat.add_le_add_left cost _
    _ = _ := by ring

#print axioms SelectorCount.rank_five
#print axioms SelectorCount.weighted
end SelectorCount
