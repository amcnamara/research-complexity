import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace NearMasks.Ordinary
open Finset

/-- Center the mixed entry at half its first mean. At fixed second
mean the width is one half. -/
theorem center (x y v : ℝ) (h0 : 0 ≤ v) (h1 : x+y-1 ≤ v)
    (hx : v ≤ x) (hy : v ≤ y) :
    -(1-y)/2 ≤ v-x/2 ∧ v-x/2 ≤ y/2 := by
  constructor <;> linarith

/-- Transfer a whole row using only one unit for every wrong reading.
The discrepancy in the second mean cancels. -/
theorem recover (x z y v w u μ : ℝ)
    (hc : w-z/2-(v-x/2) ≤ μ/2) (hd : -(μ) ≤ x-z) (he : x-z ≤ μ)
    (hu : u = 0 ∨ u = 1) :
    0 ≤ μ/2 + (v-x/2)-(w-z/2) ∧
    0 ≤ μ/2 + (1/2-u)*(x-z) ∧
    (w-u*(z+y-1)) + (μ/2+(v-x/2)-(w-z/2)) +
      (μ/2+(1/2-u)*(x-z)) = v-u*(x+y-1)+μ := by
  refine ⟨by linarith, ?_, by ring⟩
  rcases hu with h | h <;> rw [h] <;> linarith

/-- Collision frequencies per competing row control the total
number of supported positions lost in retrieval. -/
theorem collision {ι : Type*} (s : Finset ι) (f c : ι → ℝ)
    (μ w η T : ℝ) (he : 0 ≤ η)
    (hc : ∀ i ∈ s, 0 ≤ c i) (hf : ∀ i ∈ s, f i ≤ η/2)
    (lost : μ*w ≤ ∑ i ∈ s, f i*c i)
    (size : ∑ i ∈ s, c i ≤ 2*T) :
    μ*w ≤ η*T := by
  have h : ∑ i ∈ s, f i*c i ≤ ∑ i ∈ s, η/2*c i :=
    sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (hf i hi) (hc i hi)
  rw [← mul_sum] at h
  linarith only [lost, h, mul_le_mul_of_nonneg_left size he]

/-- A single reserved permutation layer covers every shortfall, even
when the requested row is absent from the first K positions. -/
theorem remainder (η h T μ b c missed outside : ℝ)
    (hh : T ≤ h) (he : 0 ≤ η) (hm : 0 ≤ μ) (hm1 : μ ≤ 1)
    (hl : 0 ≤ missed) (hr : 0 ≤ outside) (budget : μ*c ≤ η*T)
    (count : b-c = missed-outside) :
    0 ≤ η*(h-T) ∧ 0 ≤ η*T-μ*c ∧ 0 ≤ (1-μ)*missed ∧ 0 ≤ μ*outside ∧
    η*h+missed-b*μ =
      η*(h-T)+(η*T-μ*c)+(1-μ)*missed+μ*outside := by
  refine ⟨mul_nonneg he (sub_nonneg.mpr hh), sub_nonneg.mpr budget,
    mul_nonneg (sub_nonneg.mpr hm1) hl, mul_nonneg hm hr, ?_⟩
  linarith only [congrArg (fun t : ℝ => μ*t) count]

#print axioms center
#print axioms recover
#print axioms collision
#print axioms remainder
end NearMasks.Ordinary
