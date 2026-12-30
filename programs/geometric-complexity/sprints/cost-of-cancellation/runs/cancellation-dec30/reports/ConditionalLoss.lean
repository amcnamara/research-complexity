import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Local steps in the conditional expected loss argument. -/
namespace ConditionalLoss
open Finset

/-- An entire half-bin witnesses a threshold comparison. The bin size is 4w. -/
theorem binGap (lo hi a q w : ℤ) (hs : hi = lo + 4*w)
    (hq : lo + w ≤ q) (hq' : q < hi - w) :
    (a < lo → 2*w ≤ 2*q + 1 - 2*a) ∧
    (hi ≤ a → 2*q + 1 - 2*a ≤ -(2*w)) := by omega

/-- One incorrect rounded marginal forces a loss, in either direction. -/
theorem rounded (c u l : ℝ) (h0 : 0 ≤ u) (h1 : u ≤ 1) (hl : 0 ≤ l) :
    (l ≤ c → u ≤ 1/2 → l/2 ≤ c - c*u) ∧
    (c ≤ -l → 1/2 ≤ u → l/2 ≤ 0 - c*u) := by
  constructor
  · intro hc hu
    nlinarith [mul_nonneg (sub_nonneg.mpr hc) (sub_nonneg.mpr h1)]
  · intro hc hu
    nlinarith [mul_nonneg (sub_nonneg.mpr hc) h0]

/-- At most m targets can be hit by the predicted rounded words. -/
theorem missed {α : Type} [DecidableEq α] (s d : Finset α) (m : ℕ)
    (bound : d.card ≤ m) : s.card ≤ (s \ d).card + m := by
  have h := card_le_card (show s ⊆ (s \ d) ∪ d by
    intro i hi
    by_cases e : i ∈ d <;> simp [hi,e])
  have h' := card_union_le (s \ d) d
  omega

/-- At one query, aggregate losses over missed targets. -/
theorem pointwise {α : Type} [DecidableEq α] (s d : Finset α) (v : α → ℝ)
    (m : ℕ) (l : ℝ) (hl : 0 ≤ l) (hd : d.card ≤ m)
    (pos : ∀ i ∈ s, 0 ≤ v i) (bad : ∀ i ∈ s \ d, l ≤ v i) :
    ((s.card : ℝ) - m) * l ≤ ∑ i ∈ s, v i := by
  have h : (s.card : ℝ) ≤ ((s \ d).card : ℝ) + m := by
    exact_mod_cast missed s d m hd
  calc
    _ ≤ ((s \ d).card : ℝ) * l := mul_le_mul_of_nonneg_right (by linarith) hl
    _ = ∑ _i ∈ s \ d, l := by simp
    _ ≤ ∑ i ∈ s \ d, v i := sum_le_sum bad
    _ ≤ _ := sum_le_sum_of_subset_of_nonneg sdiff_subset (fun i hi _ => pos i hi)

/-- Common query event with per-pattern exceptions. No single query need
succeed on all representatives. -/
theorem block {α β : Type} (s : Finset α) (q e : Finset β) (h : e ⊆ q)
    (v : α → β → ℝ) (l b : ℝ)
    (pos : ∀ i ∈ s, ∀ j ∈ q, 0 ≤ v i j)
    (bad : ∀ j ∈ e, l ≤ ∑ i ∈ s, v i j)
    (cap : ∀ i ∈ s, ∑ j ∈ q, v i j ≤ b) :
    (e.card : ℝ) * l ≤ (s.card : ℝ) * b := by
  calc
    _ = ∑ _j ∈ e, l := by simp
    _ ≤ ∑ j ∈ e, ∑ i ∈ s, v i j := sum_le_sum bad
    _ ≤ ∑ j ∈ q, ∑ i ∈ s, v i j :=
      sum_le_sum_of_subset_of_nonneg h (fun j hj _ => sum_nonneg (fun i hi => pos i hi j hj))
    _ = ∑ i ∈ s, ∑ j ∈ q, v i j := sum_comm
    _ ≤ ∑ _i ∈ s, b := sum_le_sum cap
    _ = _ := by simp

/-- A nuisance summand at a feasible conditional point only adds loss. -/
theorem summand (a h b k : ℝ) (hb : b ≤ k) : h - a ≤ (h+k)-(a+b) := by linarith

/-- Two distant thresholds disagree throughout one complete grid interval. -/
theorem gridInterval (a b w : ℤ) (hw : 0 < w) (far : a + 4*w ≤ b) :
    ∃ r : ℤ, a + w ≤ r*w ∧ (r+1)*w ≤ b - w := by
  refine ⟨a / w + 2, ?_, ?_⟩
  · have le := Int.emod_lt_of_pos a hw
    have eq := Int.emod_add_ediv a w
    nlinarith
  · have pos := Int.emod_nonneg a (ne_of_gt hw)
    have eq := Int.emod_add_ediv a w
    nlinarith

/-- For independent banks the moment bound only needs a base of 8g. -/
theorem moment (l : ℕ) : ((9:ℝ) / 8)^(4*l) ≤ 2^l := by
  rw [pow_mul]
  exact pow_le_pow_left₀ (by norm_num) (by norm_num) l

end ConditionalLoss

#print axioms ConditionalLoss.binGap
#print axioms ConditionalLoss.rounded
#print axioms ConditionalLoss.missed
#print axioms ConditionalLoss.pointwise
#print axioms ConditionalLoss.block
#print axioms ConditionalLoss.summand

#print axioms ConditionalLoss.gridInterval
#print axioms ConditionalLoss.moment
