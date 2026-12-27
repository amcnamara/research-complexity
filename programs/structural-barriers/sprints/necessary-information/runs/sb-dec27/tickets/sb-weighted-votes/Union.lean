import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators

/-! The union-weight estimate in proof.md. I indexes the union of
    active rectangle indices. q chooses one active question per index.
    Votes occur at positions J, with repetitions allowed. -/
namespace WeightedUnion

open Finset

variable {I J Z : Type} [Fintype I] [Fintype J]

noncomputable def charge (miss : J → Z → Prop) (j : J) (z : Z) : ℝ := by
  classical
  exact if miss j z then 1 else 0


theorem union_weight (w : I → ℝ) (q : I → Z) (miss : J → Z → Prop)
    (hw : ∀ i, 0 ≤ w i) (r k : ℝ)
    (many : ∀ i, r * (Fintype.card J : ℝ) ≤ ∑ j, charge miss j (q i))
    (budget : ∀ j, (∑ i, w i * charge miss j (q i)) ≤ k)
    (pos : 0 < (Fintype.card J : ℝ)) :
    r * (∑ i, w i) ≤ k := by
  apply le_of_mul_le_mul_right _ pos
  calc
    r * (∑ i, w i) * (Fintype.card J : ℝ) =
        ∑ i, w i * (r * (Fintype.card J : ℝ)) := by
          rw [mul_comm r, mul_assoc, sum_mul]
    _ ≤ ∑ i, w i * ∑ j, charge miss j (q i) :=
          sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (many i) (hw i)
    _ = ∑ j, ∑ i, w i * charge miss j (q i) := by
          simp only [mul_sum]
          rw [sum_comm]
    _ ≤ ∑ _j : J, k := sum_le_sum fun j _ => budget j
    _ = k * (Fintype.card J : ℝ) := by
          rw [sum_const, card_univ, nsmul_eq_mul, mul_comm]

#print axioms union_weight

end WeightedUnion
