import Mathlib.MeasureTheory.Measure.Haar.NormedSpace
import Mathlib.Analysis.SpecialFunctions.Log.Basic
namespace CycleCover
open Finset

/-- The binomial shift loses at most a linear charge. -/
theorem shift (s k : ℝ) (hk : 0 ≤ k) (hs : -k ≤ s) :
    Real.log ((k+s+2)/(k+1)) ≤ (s+1)/(k+1) := by
  have hd : 0 < k+1 := by linarith
  have ha : 0 < k+s+2 := by linarith
  calc
    _ ≤ (k+s+2)/(k+1) - 1 := Real.log_le_sub_one_of_pos (div_pos ha hd)
    _ = _ := by field_simp; ring

/-- A joint bilinear score as a difference of two Gaussian squares. -/
theorem cross (x y : ℝ) :
    (x+y)^2/4 - (x-y)^2/4 = x*y := by ring

theorem nuclear {ι : Type} (s : Finset ι) (u : ι → ℝ) :
    (∑ i ∈ s, u i)^2 ≤ (s.card : ℝ)*∑ i ∈ s, (u i)^2 := by
  simpa using sum_mul_sq_le_sq_mul_sq s (fun _ => (1 : ℝ)) u

theorem unionCost {ι : Type} (s : Finset ι) (p : ι → ℝ) (a : ℝ)
    (h : ∀ i ∈ s, a ≤ p i) (hp : ∑ i ∈ s, p i ≤ 1) :
    (s.card : ℝ)*a ≤ 1 := by
  have H := le_trans (sum_le_sum h) hp
  simpa using H

#print axioms shift
#print axioms cross
#print axioms nuclear
#print axioms unionCost
end CycleCover
