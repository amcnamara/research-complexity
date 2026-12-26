import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic

namespace SliceEdges
open Finset

variable {I X : Type} [Fintype I] [Fintype X]

/-- Sum directed edges over relevant coordinates. Each negative loss pays at
its far endpoint, transported by the flip permutation. Values are masses
before normalization. -/
theorem loss (flip : I → Equiv.Perm X) (cross kept : I → X → ℝ)
    (pos miss leak : X → ℝ) (k threshold : ℝ)
    (lower : ∀ i, threshold ≤ ∑ x, cross i x)
    (account : ∀ i x, cross i x ≤ kept i x + miss x + leak (flip i x))
    (certificate : ∀ x, (∑ i, kept i x) ≤ k * pos x) :
    (Fintype.card I : ℝ) * threshold ≤ k * (∑ x, pos x) +
      (Fintype.card I : ℝ) * ((∑ x, miss x) + ∑ x, leak x) := by
  have row (i : I) : threshold ≤ (∑ x, kept i x) + ((∑ x, miss x) + ∑ x, leak x) := by
    apply (lower i).trans
    have h := sum_le_sum (s := univ) (fun x _ => account i x)
    rw [sum_add_distrib, sum_add_distrib, Equiv.sum_comp (flip i) leak, add_assoc] at h
    exact h
  have h := sum_le_sum (s := univ) (fun i _ => row i)
  rw [sum_add_distrib, sum_const, sum_const, card_univ, nsmul_eq_mul, nsmul_eq_mul] at h
  apply h.trans
  apply add_le_add_right
  rw [sum_comm, mul_sum]
  exact sum_le_sum (fun x _ => certificate x)

#print axioms loss
end SliceEdges
