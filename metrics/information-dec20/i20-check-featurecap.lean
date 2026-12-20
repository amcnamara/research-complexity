import Mathlib.Analysis.Convex.Caratheodory
import Mathlib.LinearAlgebra.AffineSpace.FiniteDimensional
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Data.Real.Basic

open Finset
namespace CheckFeature

/-- N+1 types, suppressing the final probability. -/
theorem reduce {N : ℕ} {S : Set (Fin N → ℝ)} {x : Fin N → ℝ}
    (h : x ∈ convexHull ℝ S) :
    ∃ (ι : Type) (_ : Fintype ι), ∃ (z : ι → Fin N → ℝ) (w : ι → ℝ),
      Fintype.card ι ≤ N + 1 ∧ Set.range z ⊆ S ∧ (∀ i, 0 < w i) ∧
      ∑ i, w i = 1 ∧ ∑ i, w i • z i = x := by
  obtain ⟨ι, inst, z, w, sub, indep, pos, total, avg⟩ := eq_pos_convex_span_of_mem_convexHull h
  refine ⟨ι, inst, z, w, ?_, sub, pos, total, avg⟩
  apply indep.card_le_finrank_succ.trans
  apply Nat.add_le_add_right
  simpa using (vectorSpan ℝ (Set.range z)).finrank_le

/-- Recover a word from the probability of its type under exchangeability. -/
theorem liftWord {ι : Type} [Fintype ι] (weights probs : ι → ℝ)
    (mass count : ℝ) (hc : count ≠ 0)
    (equal : ∑ i, weights i * (probs i * count) = mass * count) :
    ∑ i, weights i * probs i = mass := by
  apply mul_right_cancel₀ hc
  simpa only [sum_mul, mul_assoc] using equal

#print axioms liftWord
#print axioms reduce
end CheckFeature
