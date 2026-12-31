import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Signed row weights enter only through one- and two-coordinate marginals.
The ordered off-diagonal sum includes both orientations of every pair. -/
namespace Balance.Cube
open Finset
noncomputable section

variable {I : Type*} [DecidableEq I]

def pairs (T : Finset I) (p : I → I → ℝ) : ℝ :=
  ∑ i ∈ T, ∑ j ∈ T.erase i, p i j

def score (T : Finset I) (z : Bool) (w : ℝ) (μ : I → ℝ) (p : I → I → ℝ) : ℝ :=
  (if z then -w + ∑ i ∈ T, μ i else -(∑ i ∈ T, μ i)) - pairs T p

theorem score_bound (T : Finset I) (z : Bool) (w : ℝ) (μ : I → ℝ)
    (p : I → I → ℝ) (hw : 0 ≤ w)
    (hl : ∀ i ∈ T, 0 ≤ μ i) (hu : ∀ i ∈ T, μ i ≤ w)
    (hp : ∀ i ∈ T, ∀ j ∈ T, 0 ≤ p i j)
    (hd : ∀ i ∈ T, ∀ j ∈ T, μ i + μ j - w ≤ p i j) :
    score T z w μ p ≤ ∑ i ∈ T, min (μ i) (w - μ i) := by
  have hp' (i) (hi : i ∈ T) : 0 ≤ ∑ j ∈ T.erase i, p i j :=
    sum_nonneg fun j hj => hp i hi j (mem_of_mem_erase hj)
  cases z with
  | false =>
    have h₁ : 0 ≤ ∑ i ∈ T, μ i := sum_nonneg hl
    have h₂ : 0 ≤ pairs T p := sum_nonneg hp'
    have h₃ : 0 ≤ ∑ i ∈ T, min (μ i) (w - μ i) :=
      sum_nonneg fun i hi => le_min (hl i hi) (sub_nonneg.mpr (hu i hi))
    simp only [score, Bool.false_eq_true, if_false]
    linarith
  | true =>
    rcases T.eq_empty_or_nonempty with e | hn
    · simp [score, pairs, e, hw]
    obtain ⟨h, hh, hm⟩ := exists_max_image T μ hn
    have hcost : (∑ j ∈ T.erase h, p h j) ≤ pairs T p :=
      single_le_sum hp' hh
    have hone : μ h ≤ w + min (μ h) (w - μ h) := by
      have := le_min (hl h hh) (sub_nonneg.mpr (hu h hh))
      linarith [hu h hh]
    have hrest : (∑ j ∈ T.erase h, μ j) ≤
        (∑ j ∈ T.erase h, p h j) + ∑ j ∈ T.erase h, min (μ j) (w - μ j) := by
      rw [← sum_add_distrib]
      refine sum_le_sum fun j hj => ?_
      have hj' := mem_of_mem_erase hj
      rw [add_comm (p h j), ← sub_le_iff_le_add]
      exact le_min (by linarith [hp h hh j hj']) (by linarith [hm j hj', hd h hh j hj'])
    simp only [score, if_true]
    rw [← add_sum_erase T μ hh, ← add_sum_erase T (fun i => min (μ i) (w - μ i)) hh]
    linarith

/-- X and Y are signed means of the two positive parts of a segment reading. -/
theorem segment (X Y a b : ℝ) (hx : b ≤ X) (hy : a ≤ Y) :
    min a b ≤ X - max 0 (X-Y) := by
  rcases le_total 0 (X-Y) with h | h
  · rw [max_eq_right h]
    linarith [min_le_left a b]
  · rw [max_eq_left h, sub_zero]
    exact (min_le_right _ _).trans hx

def pos (S : Finset I) (w : ℝ) (μ : I → ℝ) (p : I → I → ℝ) (i : I) :=
  w - μ i + ∑ j ∈ S, (μ j - p i j)

def neg (S : Finset I) (b : ℝ) (μ : I → ℝ) (p : I → I → ℝ) (i : I) :=
  b * μ i + ∑ j ∈ S, (μ i - p i j)

/-- Here b is the number of physical labels outside the data panel.
The remaining constant-sign segment readings contribute zero. -/
theorem coverage (S T : Finset I) (ht : T ⊆ S) (z : Bool) (w b : ℝ)
    (μ : I → ℝ) (p : I → I → ℝ) (hw : 0 ≤ w) (hb : 1 ≤ b)
    (hl : ∀ i ∈ S, 0 ≤ μ i) (hu : ∀ i ∈ S, μ i ≤ w)
    (hp : ∀ i ∈ S, ∀ j ∈ S, 0 ≤ p i j)
    (hd : ∀ i ∈ S, ∀ j ∈ S, μ i + μ j - w ≤ p i j)
    (h₁ : ∀ i ∈ S, ∀ j ∈ S, p i j ≤ μ i)
    (h₂ : ∀ i ∈ S, ∀ j ∈ S, p i j ≤ μ j) :
    score T z w μ p ≤ ∑ i ∈ S, (pos S w μ p i -
      max 0 (pos S w μ p i - neg S b μ p i)) := by
  refine (score_bound T z w μ p hw (fun i hi => hl i (ht hi))
    (fun i hi => hu i (ht hi)) (fun i hi j hj => hp i (ht hi) j (ht hj))
    (fun i hi j hj => hd i (ht hi) j (ht hj))).trans ?_
  refine le_trans (b := ∑ i ∈ S, min (μ i) (w - μ i)) ?_ ?_
  · exact sum_le_sum_of_subset_of_nonneg ht fun i hi _ =>
      le_min (hl i hi) (sub_nonneg.mpr (hu i hi))
  refine sum_le_sum fun i hi => segment _ _ _ _ ?_ ?_
  · exact le_add_of_nonneg_right (sum_nonneg fun j hj => sub_nonneg.mpr (h₂ i hi j hj))
  · have hbase : μ i ≤ b * μ i := by
      simpa only [one_mul] using mul_le_mul_of_nonneg_right hb (hl i hi)
    exact hbase.trans (le_add_of_nonneg_right (sum_nonneg fun j hj =>
      sub_nonneg.mpr (h₁ i hi j hj)))

end

#print axioms score_bound
#print axioms segment
#print axioms coverage
end Balance.Cube
