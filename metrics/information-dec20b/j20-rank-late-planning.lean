import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace LatePlanning
open Finset

/-- A subset approximating directional width protects the higher endpoint,
    including when the complete projection interval is negative. -/
theorem endpoint (l h a b δ : ℝ) (hl : l ≤ a) (hw : (1-δ)*(h-l) ≤ b-a) :
    h-b ≤ δ*(h-l) := by
  linarith

/-- The widths in different observations can be charged to one parent
    width when the selected action is held fixed. -/
theorem branches {ι : Type} (s : Finset ι) (u l b : ι → ℝ)
    (h low v c : ℝ) (hc : 0 ≤ c)
    (opt : ∑ i ∈ s, u i = h) (lo : low ≤ ∑ i ∈ s, l i)
    (plan : ∑ i ∈ s, b i ≤ v)
    (loss : ∀ i ∈ s, u i-b i ≤ c*(u i-l i)) :
    h-v ≤ c*(h-low) := by
  have hsum := sum_le_sum loss
  rw [sum_sub_distrib, ← mul_sum, sum_sub_distrib, opt] at hsum
  exact (sub_le_sub_left plan h).trans
    (hsum.trans (mul_le_mul_of_nonneg_left (sub_le_sub_left lo h) hc))

/-- Regret transfer from a uniformly accurate signed model. -/
theorem regret (p q h l z e : ℝ) (he : 0 ≤ e) (he' : e ≤ 1)
    (fit : p ≤ h+e/8) (deployed : z ≤ q+e/8)
    (range' : h-l ≤ 1+e/4) (plan : h-z ≤ e/4*(h-l)) :
    p-q ≤ e := by
  have h₁ := mul_le_mul_of_nonneg_left range' (show 0 ≤ e/4 by linarith)
  nlinarith

/-- Summed probability of correctly reproducing a uniform prefix,
    conditional on each possible prefix, through at most k labels. -/
theorem recall (m k : ℕ) (a b : ℕ → ℕ → ℝ)
    (ha : ∀ i j, a i j ≤ 1) (hb : ∀ j i, 0 ≤ b j i)
    (mass : ∀ j, ∑ i ∈ range m, b j i ≤ 1) :
    (∑ i ∈ range m, ∑ j ∈ range k, a i j*b j i) ≤ (k : ℝ) := by
  rw [sum_comm]
  calc
    _ ≤ ∑ _j ∈ range k, (1:ℝ) := by
      refine sum_le_sum (fun j _ => le_trans ?_ (mass j))
      exact sum_le_sum (fun i _ => by simpa using
        (mul_le_mul_of_nonneg_right (ha i j) (hb j i)))
    _ = _ := by simp

#print axioms endpoint
#print axioms branches
#print axioms regret
#print axioms recall
end LatePlanning
