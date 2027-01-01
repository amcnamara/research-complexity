import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Two different comparisons between indicator coordinates and lift slacks.
   The inequalities point in opposite directions in the two applications. -/
namespace FacetReview
open Finset
variable {ι : Type*}

/-- Intersect the full separator with the coordinate face before projecting.
    The same identity with slack times multiplier restricts a certificate. -/
theorem slice [DecidableEq ι] (I L : Finset ι) (x : ι → ℝ) (hz : ∀ i ∉ L, x i = 0) :
    ∑ i ∈ I ∩ L, x i = ∑ i ∈ I, x i := by
  refine sum_subset inter_subset_left ?_
  intro i hi hout
  exact hz i (fun h => hout (mem_inter.mpr ⟨hi, h⟩))

/-- A lower bound on the slacks by a scaled local indicator point forces
    a uniform margin on the ridge. Only the positive support is summed. -/
theorem ridgeMargin (I : Finset ι) (v u x : ι → ℝ) (d m t : ℝ)
    (hd : 0 < d) (hm : 0 < m) (ht : 0 < t)
    (hx : ∀ i ∈ I, 0 ≤ x i)
    (hu : ∀ i ∈ I, m ≤ u i) (hv : ∀ i ∈ I, d * x i ≤ v i)
    (hit : t ≤ ∑ i ∈ I, x i) :
    0 < m * d * t ∧ m * d * t ≤ ∑ i ∈ I, u i * v i := by
  refine ⟨mul_pos (mul_pos hm hd) ht, ?_⟩
  apply le_trans (mul_le_mul_of_nonneg_left hit (mul_pos hm hd).le)
  rw [mul_sum]
  apply sum_le_sum
  intro i hi
  rw [mul_assoc]
  exact mul_le_mul (hu i hi) (hv i hi) (mul_nonneg hd.le (hx i hi))
    (hm.le.trans (hu i hi))

/-- Conversely, dominate the actual slacks by a multiple of the cube point.
    Positive physical slack then excludes every forbidden coordinate face. -/
theorem avoid (I : Finset ι) (v u x : ι → ℝ) (M : ℝ)
    (hx : ∀ i ∈ I, 0 ≤ x i) (hv : ∀ i ∈ I, 0 ≤ v i)
    (cap : ∀ i ∈ I, v i ≤ M * x i)
    (margin : 0 < ∑ i ∈ I, u i * v i) :
    0 < ∑ i ∈ I, x i := by
  by_contra! h
  have zero := (sum_eq_zero_iff_of_nonneg hx).mp (le_antisymm h (sum_nonneg hx))
  have hz (i : ι) (hi : i ∈ I) : u i * v i = 0 := by
    have hi' := cap i hi
    rw [zero i hi, mul_zero] at hi'
    rw [le_antisymm hi' (hv i hi), mul_zero]
  exact margin.ne' (sum_eq_zero hz)

/-- One step length for every ridge and word. gap is the least margin on
    retained ridges. D bounds the magnitude of any negative reading. -/
theorem translated (gap D slack reading : ℝ)
    (hg : 0 < gap) (hd : 0 < D) (hs : 0 ≤ slack) (bound : -D ≤ reading)
    (marked : reading < 0 → gap ≤ slack) :
    0 < gap / D ∧ 0 ≤ slack + gap / D * reading := by
  have ht := div_pos hg hd
  refine ⟨ht, ?_⟩
  rcases lt_or_ge reading 0 with hn | hp
  · have h := mul_le_mul_of_nonneg_left bound ht.le
    rw [mul_neg, div_mul_cancel₀ _ hd.ne'] at h
    linarith only [h, marked hn]
  · exact add_nonneg hs (mul_nonneg ht.le hp)

#print axioms slice
#print axioms ridgeMargin
#print axioms avoid
#print axioms translated

end FacetReview
