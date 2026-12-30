import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace CommonCorrections

/-- For every actual signed mixed edge price the split pays an upper bound. -/
theorem mixed_bound {w r s t z : ℝ} (r0 : 0 ≤ r) (rx : r ≤ max 0 w)
    (z0 : 0 ≤ z) (zs : z ≤ s) (zt : z ≤ t) :
    w * z ≤ r * t + (max 0 w - r) * s := by
  have a := mul_le_mul_of_nonneg_left zt r0
  have b := mul_le_mul_of_nonneg_left zs (sub_nonneg.mpr rx)
  have c := mul_le_mul_of_nonneg_right (le_max_right 0 w) z0
  linarith

noncomputable def bit (a : ℝ) : ℝ := if 0 < a then 1 else 0

theorem later_implies_earlier (a b : ℝ) (h : 0 < max (-b) a) :
    bit a * bit b = bit b := by
  rcases lt_max_iff.mp h with g | g
  · simp [bit, show ¬0 < b by linarith]
  · simp [bit, g]

theorem other_edge (w a b : ℝ)
    (h : 0 < max (min w (min a b)) (min (-w) (max (-a) (-b)))) :
    w * (bit a * bit b) = max 0 w := by
  rcases lt_max_iff.mp h with g | g
  · obtain ⟨hw, hab⟩ := lt_min_iff.mp g
    obtain ⟨ha,hb⟩ := lt_min_iff.mp hab
    simp [bit, ha, hb, max_eq_right hw.le]
  · obtain ⟨hw, hab⟩ := lt_min_iff.mp g
    rw [max_eq_left (by linarith)]
    rcases lt_max_iff.mp hab with ha | hb
    · simp [bit, show ¬0 < a by linarith]
    · simp [bit, show ¬0 < b by linarith]

theorem anchored (a : ℝ) : max 0 a = a + max 0 (-a) := by
  rcases le_total 0 a with h | h
  · rw [max_eq_right h, max_eq_left (by linarith)]
    linarith
  · rw [max_eq_left h, max_eq_right (by linarith)]
    linarith

/-- A strict certificate permits bypassing a support subgraph locally. -/
theorem guarded_support (h u margin : ℝ) (le : h ≤ u) (nonneg : 0 ≤ margin)
    (cert : 0 < margin → u ≤ h) :
    min u (h+margin) = h ∧ (0 < margin → u < h+margin) := by
  rcases nonneg.eq_or_lt with eq | pos
  · rw [← eq, add_zero, min_eq_right le]
    exact ⟨rfl, by intro a; linarith⟩
  · have e := le_antisymm (cert pos) le
    rw [e, min_eq_left (by linarith)]
    exact ⟨rfl, by intro a; linarith⟩

#print axioms mixed_bound
#print axioms later_implies_earlier
#print axioms other_edge
#print axioms anchored
#print axioms guarded_support
end CommonCorrections
