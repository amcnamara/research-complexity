import Mathlib.Analysis.Convex.Hull
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-!
The common truncation in limits.md, Section 2.
At a price w, X is the original positive body, K the replacement face,
Z the sum of X with the scaled translated cut. Work at the same level
on both hulls, so ties retain the whole convex hull of the winning sets.
-/

namespace ExchangeGuard

variable {E : Type*} [AddCommGroup E] [Module ℝ E]
variable (w : E →ₗ[ℝ] ℝ)

def level (X : Set E) (h : ℝ) : Set E := {x | x ∈ X ∧ w x = h}

lemma hullLevel (X : Set E) (h : ℝ) (bound : ∀ x ∈ X, w x ≤ h) :
    level w (convexHull ℝ X) h = convexHull ℝ (level w X h) := by
  let C := convexHull ℝ (level w X h)
  let S := {x : E | w x ≤ h ∧ (w x = h → x ∈ C)}
  have cv : Convex ℝ S := by
    rintro x ⟨hx, fx⟩ y ⟨hy, fy⟩ a b ha hb hab
    by_cases h₁ : a = 0
    · have h₂ : b = 1 := by linarith
      simpa [h₁, h₂] using (show y ∈ S from ⟨hy, fy⟩)
    by_cases h₂ : b = 0
    · have h₃ : a = 1 := by linarith
      simpa [h₂, h₃] using (show x ∈ S from ⟨hx, fx⟩)
    have e : w (a • x + b • y) = a * w x + b * w y := by simp
    have hs : a * h + b * h = h := by rw [← add_mul, hab, one_mul]
    have hx' := mul_le_mul_of_nonneg_left hx ha
    have hy' := mul_le_mul_of_nonneg_left hy hb
    refine ⟨by linarith, ?_⟩
    intro he
    have ex : w x = h := by
      by_contra ne
      have lt := mul_lt_mul_of_pos_left (lt_of_le_of_ne hx ne) (lt_of_le_of_ne ha (Ne.symm h₁))
      linarith
    have ey : w y = h := by
      by_contra ne
      have lt := mul_lt_mul_of_pos_left (lt_of_le_of_ne hy ne) (lt_of_le_of_ne hb (Ne.symm h₂))
      linarith
    exact (convex_convexHull ℝ _) (fx ex) (fy ey) ha hb hab
  apply Set.Subset.antisymm
  · have incl : X ⊆ S :=
      fun x hx => ⟨bound x hx, fun he => subset_convexHull ℝ _ ⟨hx, he⟩⟩
    rintro x ⟨hx, he⟩
    exact (convexHull_min incl cv hx).2 he
  · apply convexHull_min
    · exact fun x hx => ⟨subset_convexHull ℝ X hx.1, hx.2⟩
    · rintro x ⟨hx, ex⟩ y ⟨hy, ey⟩ a b ha hb hab
      refine ⟨(convex_convexHull ℝ X) hx hy ha hb hab, ?_⟩
      simp [ex, ey, ← add_mul, hab]

/-- In the second case the outside winning vertex survives the cut.
Here t is the anchor score, m the dilation. -/
theorem guard (X K Z : Set E) (r k z : ℝ)
    (hx : ∀ x ∈ X, w x ≤ r) (hk : ∀ x ∈ K, w x ≤ k) (hz : ∀ x ∈ Z, w x ≤ z)
    (visit : (k = r ∧ level w K k = level w X r) ∨
      ∃ m t : ℝ, 0 < m ∧ t < r ∧ z = r + m * (r - t) ∧ k ≤ t + m * (r - t)) :
    k ≤ max r z ∧
    level w (convexHull ℝ (K ∪ Z)) (max r z) =
      level w (convexHull ℝ (X ∪ Z)) (max r z) := by
  have key : k ≤ max r z ∧ level w K (max r z) = level w X (max r z) := by
    rcases visit with ⟨rfl, same⟩ | ⟨m, t, hm, ht, ez, ek⟩
    · refine ⟨le_max_left _ _, ?_⟩
      rcases le_or_gt z k with h | h
      · rwa [max_eq_left h]
      rw [max_eq_right h.le]
      ext x
      exact ⟨fun a => (not_le.mpr h (a.2 ▸ hk x a.1)).elim,
        fun a => (not_le.mpr h (a.2 ▸ hx x a.1)).elim⟩
    · have hr : r < z := by linarith [mul_pos hm (sub_pos.mpr ht)]
      have h : k < z := by linarith
      rw [max_eq_right hr.le]
      refine ⟨h.le, ?_⟩
      ext x
      exact ⟨fun a => (not_le.mpr h (a.2 ▸ hk x a.1)).elim,
        fun a => (not_le.mpr hr (a.2 ▸ hx x a.1)).elim⟩
  refine ⟨key.1, ?_⟩
  have hz' : ∀ x ∈ Z, w x ≤ max r z := fun x a => (hz x a).trans (le_max_right _ _)
  rw [hullLevel w (K ∪ Z) _ (fun x a => a.elim (fun b => (hk x b).trans key.1) (hz' x)),
    hullLevel w (X ∪ Z) _ (fun x a =>
      a.elim (fun b => (hx x b).trans (le_max_left _ _)) (hz' x))]
  have split (S : Set E) :
      level w (S ∪ Z) (max r z) = level w S (max r z) ∪ level w Z (max r z) := by
    ext x
    exact or_and_right
  rw [split K, split X, key.2]

/-- If an apex competes at a nonzero restriction of the price, its axial
component r dominates the largest transverse component u. Use either sign of t. -/
theorem cap {r u t ε : ℝ} (hu : 0 ≤ u) (ht : t ≤ u)
    (hn : r ≠ 0 ∨ u ≠ 0) (he : 0 < ε) (hl : ε < 1)
    (win : u ≤ ε * (r + t)) :
    0 < r ∧ (1 / ε - 1) * u ≤ r := by
  have h : u / ε ≤ r + t := (div_le_iff₀ he).mpr (by rwa [mul_comm])
  have h' : (1 / ε - 1) * u ≤ r := by
    rw [sub_mul, one_mul, div_mul_eq_mul_div, one_mul]
    linarith
  refine ⟨?_, h'⟩
  have hp : 0 < 1 / ε - 1 := sub_pos.mpr ((lt_div_iff₀ he).mpr (by simpa))
  rcases hu.eq_or_lt with h0 | h0
  · rw [← h0, mul_zero] at h'
    exact lt_of_le_of_ne h' (Ne.symm (hn.resolve_right (fun a => a h0.symm)))
  · exact lt_of_lt_of_le (mul_pos hp h0) h'

/-- The support difference at one of the two tilts. The other tilt
interchanges the two maxima. -/
theorem tilt {ε : ℝ} (he : 0 < ε) (hl : ε < 1) :
    max (ε/4) (ε * (1 + ε/4)) - max (ε/4) (ε * (1 - ε/4)) = ε*ε/2 := by
  have h : ε/4 ≤ ε * (1 - ε/4) := by nlinarith
  have h' : ε/4 ≤ ε * (1 + ε/4) := by nlinarith
  rw [max_eq_right h', max_eq_right h]
  ring

#print axioms hullLevel
#print axioms guard
#print axioms cap
#print axioms tilt

end ExchangeGuard
