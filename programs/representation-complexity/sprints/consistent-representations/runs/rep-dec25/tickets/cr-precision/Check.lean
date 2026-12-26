import Mathlib.MeasureTheory.Measure.Haar.NormedSpace
import Mathlib.Analysis.SpecialFunctions.Log.Basic

open Finset
namespace Precision

/-- Increment in the log ratio when adding position j+1, for count y. -/
noncomputable def inc (q : ℝ) (y s j : ℕ) :=
  Real.log (1 - (y : ℝ) / ((s : ℝ) + j + 1)) - Real.log (1 - q)

/-- Base is the log ratio with zero additional marks. -/
noncomputable def cost (q : ℝ) (y : ℕ) (base : ℕ → ℝ) (s a : ℕ) :=
  base s + ∑ j ∈ range a, inc q y s j

theorem inc_mono (q : ℝ) {y s t : ℕ} (hy : y ≤ s) (hst : s ≤ t) (j : ℕ) :
    inc q y s j ≤ inc q y t j := by
  have h : (0 : ℝ) < s + (j : ℝ) + 1 := by positivity
  apply sub_le_sub_right
  apply Real.log_le_log
  · apply sub_pos.mpr
    rw [div_lt_one h]
    exact_mod_cast (by omega : y < s+j+1)
  · exact sub_le_sub_left (div_le_div_of_nonneg_left (by positivity) h
      (by exact_mod_cast (by omega : s+j+1 ≤ t+j+1))) 1

theorem cross_ordered (q : ℝ) (base : ℕ → ℝ) {y s t a b : ℕ}
    (hy : y ≤ s) (hst : s ≤ t) (hab : a ≤ b) :
    cost q y base s b + cost q y base t a ≤
      cost q y base s a + cost q y base t b := by
  have h := sum_le_sum_of_subset_of_nonneg
    (f := fun j => inc q y t j - inc q y s j) (range_mono hab)
    (fun j _ _ => sub_nonneg.mpr (inc_mono q hy hst j))
  simp only [sum_sub_distrib] at h
  unfold cost
  linarith

theorem cross (q : ℝ) (base : ℕ → ℝ) {y s t : ℕ} {A : ℕ → ℕ}
    (hs : y ≤ s) (ht : y ≤ t) (ha : Monotone A) :
    cost q y base s (A t) + cost q y base t (A s) ≤
      cost q y base s (A s) + cost q y base t (A t) := by
  rcases le_total s t with h|h
  · exact cross_ordered q base hs h (ha h)
  · simpa only [add_comm] using cross_ordered q base ht h (ha h)

/-- Conditional on the final record and on a nested coupling of subset counts,
    averaging over two independent posterior draws costs no more than using
    the same draw twice. The posterior weights need not be normalized. -/
theorem posterior {I : Type} [Fintype I] (q : ℝ) (y : ℕ) (base : ℕ → ℝ)
    (w : I → ℝ) (s : I → ℕ) (A : ℕ → ℕ)
    (hw : ∀ i, 0 ≤ w i) (hs : ∀ i, y ≤ s i) (ha : Monotone A) :
    ∑ i, ∑ j, w i * w j * cost q y base (s i) (A (s j)) ≤
      ∑ i, ∑ j, w i * w j * cost q y base (s i) (A (s i)) := by
  let lo := fun i j => w i * w j * cost q y base (s i) (A (s j))
  let hi := fun i j => w i * w j * cost q y base (s i) (A (s i))
  have point (i j : I) : lo i j + lo j i ≤ hi i j + hi j i := by
    dsimp [lo, hi]
    rw [mul_comm (w j) (w i), ← mul_add, ← mul_add]
    exact mul_le_mul_of_nonneg_left (cross q base (hs i) (hs j) ha)
      (mul_nonneg (hw i) (hw j))
  have h : (∑ i, ∑ j, (lo i j + lo j i)) ≤ ∑ i, ∑ j, (hi i j + hi j i) :=
    sum_le_sum fun i _ => sum_le_sum fun j _ => point i j
  have sw (f : I → I → ℝ) : (∑ i, ∑ j, f j i) = ∑ i, ∑ j, f i j := sum_comm
  simp only [sum_add_distrib] at h
  rw [sw lo, sw hi] at h
  change (∑ i, ∑ j, lo i j) ≤ ∑ i, ∑ j, hi i j
  linarith

#print axioms posterior

end Precision
