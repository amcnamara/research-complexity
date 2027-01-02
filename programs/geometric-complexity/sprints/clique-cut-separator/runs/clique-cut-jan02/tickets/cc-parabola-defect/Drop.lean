import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TripleDrop
open Finset

/-- At the selected level, both factors remain inside the pure capacities.
The difference on the two entries together pays exactly the advertised amount. -/
theorem channel (A d K c f : ℝ) (hk : 0 ≤ K) (ha : d ≤ A)
    (hc : 0 ≤ c) (hcap : c ≤ K*d) (hf : 0 ≤ f) (hf' : f ≤ 1) :
    let u := K*(A-d) + c
    let v := K*(A-d)
    (0 ≤ u ∧ u ≤ K*A) ∧ (0 ≤ v ∧ v ≤ K*A) ∧
    u*f + v*(1-f) = K*(A-d) + c*f ∧
    0 ≤ (K*A-u)*f + (K*A-v)*(1-f) ∧
    (K*A-u)*f + (K*A-v)*(1-f) = K*d - c*f := by
  dsimp
  have h := mul_nonneg hk (sub_nonneg.mpr ha)
  have hi : K*(A-d)+c ≤ K*A := by linarith
  have hj : K*(A-d) ≤ K*A := by linarith
  refine ⟨⟨add_nonneg h hc, hi⟩, ⟨h, hj⟩, by ring, ?_, by ring⟩
  exact add_nonneg (mul_nonneg (sub_nonneg.mpr hi) hf)
                   (mul_nonneg (sub_nonneg.mpr hj) (sub_nonneg.mpr hf'))

variable {ι : Type*}

/-- A single column of the exact decrease, with its original word and
vertex terms unrestricted. The same identity holds for the star column. -/
theorem all_drops (I : Finset ι) (K c f : ι → ℝ) (u h d : ℝ)
    (he : ∑ i ∈ I, c i * f i = u + h) :
    u + (∑ i ∈ I, (K i*d - c i*f i)) = (∑ i ∈ I, K i)*d - h := by
  rw [sum_sub_distrib, he, sum_mul]
  ring

/-- Multiplying a vertex check by a nonnegative interpolation weight
and adding proves the same coefficient bound throughout a cell. -/
theorem cell (I : Finset ι) (wt pure actual : ι → ℝ)
    (hw : ∀ i ∈ I, 0 ≤ wt i)
    (h : ∀ i ∈ I, 0 ≤ actual i ∧ actual i ≤ pure i) :
    0 ≤ ∑ i ∈ I, wt i * actual i ∧
    ∑ i ∈ I, wt i * actual i ≤ ∑ i ∈ I, wt i * pure i := by
  constructor
  · exact sum_nonneg fun i hi => mul_nonneg (hw i hi) (h i hi).1
  · exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (h i hi).2 (hw i hi)

/-- For every distinct pair of pure signatures, an integer level is
at positive squared distance from one of them. -/
theorem separated (r s k : ℤ) (h : r ≠ s) :
    1 ≤ (r-k)^2 + (s-k)^2 := by
  rcases lt_or_gt_of_ne h with h | h
  · by_cases hr : r < k
    · nlinarith [sq_nonneg (s-k)]
    · have : k < s := lt_of_le_of_lt (le_of_not_gt hr) h
      nlinarith [sq_nonneg (r-k)]
  · by_cases hs : s < k
    · nlinarith [sq_nonneg (r-k)]
    · have : k < r := lt_of_le_of_lt (le_of_not_gt hs) h
      nlinarith [sq_nonneg (s-k)]

#print axioms channel
#print axioms all_drops
#print axioms cell
#print axioms separated
end TripleDrop
