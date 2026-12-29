import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace Sampling
open Finset
variable {A Y : Type} [DecidableEq A]

omit [DecidableEq A] in
theorem binom (D : Finset A) (p : ℝ) :
    ∑ T ∈ D.powerset, p^T.card = (1+p)^D.card := by
  classical
  induction D using Finset.induction_on with
  | empty => simp
  | @insert x D hx ih =>
    rw [sum_powerset_insert hx, card_insert_of_not_mem hx, ih, pow_succ]
    have e : ∑ T ∈ D.powerset, p^(insert x T).card =
        ∑ T ∈ D.powerset, p^T.card * p := by
      refine sum_congr rfl fun T h => ?_
      rw [card_insert_of_not_mem (fun h' => hx (mem_powerset.mp h h')), pow_succ]
    rw [e, ← sum_mul, ih, mul_add, mul_one]

/-- For each sample y the set H y records the draws hitting the fixed test.
Only the upper bound on each inclusion probability is needed. -/
theorem mgf (D : Finset A) (S : Finset Y) (H : Y → Finset A)
    (p : ℝ) (sub : ∀ y ∈ S, H y ⊆ D)
    (cap : ∀ T ∈ D.powerset,
      (∑ y ∈ S, if T ⊆ H y then (1:ℝ) else 0) ≤ S.card * p^T.card) :
    ∑ y ∈ S, (2:ℝ)^(H y).card ≤ S.card * (1+p)^D.card := by
  calc
    _ = ∑ y ∈ S, ∑ T ∈ D.powerset, if T ⊆ H y then (1:ℝ) else 0 := by
      apply sum_congr rfl
      intro y hy
      have e : D.powerset.filter (fun T => T ⊆ H y) = (H y).powerset := by
        ext T
        simp only [mem_filter, mem_powerset]
        exact ⟨And.right, fun ht => ⟨Subset.trans ht (sub y hy), ht⟩⟩
      rw [← sum_filter, e, sum_const, nsmul_eq_mul, mul_one, card_powerset,
        Nat.cast_pow, Nat.cast_ofNat]
    _ ≤ ∑ T ∈ D.powerset, S.card * p^T.card := by
      rw [sum_comm]
      exact sum_le_sum cap
    _ = _ := by rw [← mul_sum, binom]

end Sampling

#print axioms Sampling.binom
#print axioms Sampling.mgf
