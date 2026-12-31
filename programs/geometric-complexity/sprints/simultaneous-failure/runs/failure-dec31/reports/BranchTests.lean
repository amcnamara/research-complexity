import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local checks in the simultaneous branch counterexample. -/
namespace BranchTests
open Finset

theorem survivors (A : Finset ℕ) (meet : ℕ → Finset ℕ)
    (r d : ℕ) (size : A.card = 2*r)
    (S : Finset ℕ) (few : S.card ≤ d) (overlap : ∀ j ∈ S, (meet j).card ≤ r/d) :
    r ≤ (A \ S.biUnion meet).card := by
  have bound : (S.biUnion meet).card ≤ r := by
    calc
      _ ≤ ∑ j ∈ S, (meet j).card := card_biUnion_le
      _ ≤ ∑ _j ∈ S, r/d := sum_le_sum overlap
      _ = S.card * (r/d) := by simp
      _ ≤ d * (r/d) := Nat.mul_le_mul_right _ few
      _ ≤ r := Nat.mul_div_le r d
  have h := Finset.le_card_sdiff (t := A) (s := S.biUnion meet)
  omega

/-- Endpoints with high load cannot cover the available pairs. -/
theorem spare_pair (N bad choices : ℕ)
    (hb : 8 * bad ≤ N) (hc : 2 * choices ≥ N) (hn : 0 < N) :
    2 * bad < choices := by omega

theorem comparison (x y z w : ℝ) :
    y*w - (z+x)*w + z*w = (y-x)*w := by ring

theorem prefix_difference (v w b : ℝ) (h : b = 0 ∨ b = 1) :
    v + (1-b)*w - (v+b*w) = (1-2*b)*w ∧ (1-2*b) ≠ 0 := by
  constructor
  · ring
  · rcases h with rfl | rfl <;> norm_num

/-- At a sampled positive scalar the product correction is exact. -/
theorem correction (S : Finset ℕ) (z : ℕ → ℝ) (j : ℕ)
    (hj : j ∈ S) (hn : z j ≠ 0) :
    1 - (∏ i ∈ S, (1 - z j / z i)) = (1 : ℝ) := by
  have h : (∏ i ∈ S, (1 - z j / z i)) = (0 : ℝ) := by
    apply Finset.prod_eq_zero hj
    simp [hn]
  rw [h, sub_zero]

end BranchTests
#print axioms BranchTests.survivors
#print axioms BranchTests.spare_pair
#print axioms BranchTests.comparison
#print axioms BranchTests.prefix_difference
#print axioms BranchTests.correction
