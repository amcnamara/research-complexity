import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FanAntipodes

/-- If one point wins both endpoint rows, a prechosen midpoint winner
    must also win both rows. The center may have a whole face of ties. -/
theorem fixedWinner {X : Type} (a b c : X → ℝ) (p q : X)
    (mid : ∀ x, a x + b x = 2 * c x)
    (ha : ∀ x, a x ≤ a p) (hb : ∀ x, b x ≤ b p) (hc : ∀ x, c x ≤ c q) :
    (∀ x, a x ≤ a q) ∧ (∀ x, b x ≤ b q) := by
  have h := hc p
  have eq := mid p
  have eq' := mid q
  constructor
  · intro x
    linarith [ha x, hb q]
  · intro x
    linarith [hb x, ha q]

def signal (a b : ℝ) :=
  min (max a 0) (max (-b) 0) - min (max b 0) (max (-a) 0)

theorem swap (a b : ℝ) : signal b a = -signal a b := by
  unfold signal
  ring

theorem exactlyStrict (a b : ℝ) :
    signal a b ≠ 0 ↔ (0 < a ∧ b < 0) ∨ (0 < b ∧ a < 0) := by
  unfold signal
  have h : ∀ x y : ℝ, 0 < min (max x 0) (max (-y) 0) ↔ 0 < x ∧ y < 0 := by
    intro x y
    simp [lt_min_iff, lt_max_iff]
  have hz : ∀ x y : ℝ, 0 ≤ min (max x 0) (max (-y) 0) :=
    fun x y => le_min (le_max_right _ _) (le_max_right _ _)
  rw [← h a b, ← h b a]
  constructor
  · intro hne
    rcases lt_or_gt_of_ne (sub_ne_zero.mp hne) with hl | hg
    · exact Or.inr (lt_of_le_of_lt (hz a b) hl)
    · exact Or.inl (lt_of_le_of_lt (hz b a) hg)
  · rintro (hp | hp)
    · obtain ⟨_, hb⟩ := (h a b).mp hp
      have ht : min (max b 0) (max (-a) 0) ≤ 0 :=
        le_trans (min_le_left _ _) (max_le hb.le le_rfl)
      linarith
    · obtain ⟨_, ha⟩ := (h b a).mp hp
      have ht : min (max a 0) (max (-b) 0) ≤ 0 :=
        le_trans (min_le_left _ _) (max_le ha.le le_rfl)
      linarith

open Finset

/-- The r extra column factors are complements of indicator coordinates.
    A single extra factor has constant column one. -/
theorem restore {ι : Type} (s : Finset ι) (w x : ι → ℝ) (B : ℝ)
    (hw : ∀ i ∈ s, w i ≤ 1) (hx : ∀ i ∈ s, x i ≤ 1)
    (budget : ∑ i ∈ s, (1 - w i) ≤ B) :
    (∀ i ∈ s, 0 ≤ (1 - w i) * (1 - x i)) ∧
    0 ≤ B - ∑ i ∈ s, (1 - w i) ∧
    (B - ∑ i ∈ s, w i * x i) + (∑ i ∈ s, (1 - w i) * (1 - x i)) +
        (B - ∑ i ∈ s, (1 - w i)) = 2 * B - ∑ i ∈ s, x i := by
  refine ⟨fun i hi => mul_nonneg (sub_nonneg.mpr (hw i hi)) (sub_nonneg.mpr (hx i hi)),
    sub_nonneg.mpr budget, ?_⟩
  have hh : (∑ i ∈ s, (1 - w i) * (1 - x i)) =
      (∑ i ∈ s, (1 - w i)) - (∑ i ∈ s, x i) + (∑ i ∈ s, w i * x i) := by
    rw [← sum_sub_distrib, ← sum_add_distrib]
    exact sum_congr rfl fun i _ => by ring
  linarith

#print axioms fixedWinner
#print axioms swap
#print axioms exactlyStrict
#print axioms restore

end FanAntipodes
