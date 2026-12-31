import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AdaptiveCut

/-- On projecting away one more atom, use a threshold on absolute
inner product against the residual. k/2 such steps exhaust the budget. -/
theorem progress (x y w dot d k : ℝ) (hw : 0 < w)
    (gain : (dot^2)*k > 2*d*w)
    (proj : y*w ≤ x*w - dot^2) (hk : 0 < k) :
    y*k < x*k-2*d := by
  apply lt_of_mul_lt_mul_right _ hw.le
  linarith [mul_le_mul_of_nonneg_right proj hk.le]

/-- The squared correlation controls the total after *any* seed deletion.
The factors incorporate the per-position normalization. -/
theorem energy {ι : Type} (s : Finset ι) (a g w : ι → ℝ)
    (signal rate : ℝ)
    (h : signal ≤ (∑ i ∈ s, a i * g i)^2)
    (bound : ∀ i ∈ s, (g i)^2 ≤ rate * w i) :
    signal ≤ (∑ i ∈ s, (a i)^2) * (rate * ∑ i ∈ s, w i) := by
  apply h.trans
  apply (Finset.sum_mul_sq_le_sq_mul_sq s a g).trans
  apply mul_le_mul_of_nonneg_left _ (Finset.sum_nonneg fun i _ => sq_nonneg _)
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum bound

/-- Summing the row estimates over any subset of the surviving sources
uses each physical position's total mass at most once. -/
theorem aggregate {ι : Type} (s : Finset ι) (a b : ι → ℝ) (u cost slots : ℝ)
    (row : ∀ i ∈ s, u ≤ a i * b i)
    (hu : 0 ≤ u) (costBound : (∑ i ∈ s, (a i)^2) ≤ cost)
    (slotBound : (∑ i ∈ s, (b i)^2) ≤ slots) :
    (s.card * u)^2 ≤ cost * slots := by
  have h : s.card * u ≤ ∑ i ∈ s, a i * b i := by
    simpa using Finset.sum_le_sum row
  have h0 : 0 ≤ s.card * u := mul_nonneg (Nat.cast_nonneg _) hu
  have hp : 0 ≤ ∑ i ∈ s, (a i)^2 := Finset.sum_nonneg fun _ _ => sq_nonneg _
  have hp' : 0 ≤ ∑ i ∈ s, (b i)^2 := Finset.sum_nonneg fun _ _ => sq_nonneg _
  exact (pow_le_pow_left₀ h0 h 2).trans <|
    (Finset.sum_mul_sq_le_sq_mul_sq s a b).trans
      (mul_le_mul costBound slotBound hp' (hp.trans costBound))

/-- If a cut is small, sources outside X and sources with too many
exceptions exhaust less than half the budget. -/
theorem surviving (I X many cap L slots outside : ℝ) (p : 0 < L)
    (r : 0 ≤ cap * slots) (m : L*many ≤ outside)
    (small : L*(I-X)+cap*slots+outside < L*I/2) : I/2 < X-many := by
  apply lt_of_mul_lt_mul_left _ p.le
  linarith

#print axioms progress
#print axioms energy
#print axioms aggregate
#print axioms surviving
end AdaptiveCut
