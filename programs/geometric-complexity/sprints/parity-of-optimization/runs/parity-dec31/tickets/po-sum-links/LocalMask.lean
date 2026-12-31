import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LocalMask
noncomputable def clip (t b : ℝ) := max t 0 - max (t-b) 0

theorem off {t b : ℝ} (ht : t ≤ 0) (hb : 0 ≤ b) : clip t b = 0 := by
  rw [clip, max_eq_right ht, max_eq_right (show t-b ≤ 0 by linarith), sub_self]

theorem on {t b : ℝ} (ht : b ≤ t) (hb : 0 ≤ b) : clip t b = b := by
  rw [clip, max_eq_left (hb.trans ht), max_eq_left (sub_nonneg.mpr ht)]
  ring

theorem low {a y b : ℝ} (ha : 0 < a) (hb : 0 ≤ b)
    (h : |y| < a/4) :
    y < a/2 ∧ clip (4*y-2*a) b = 0 ∧ clip (-2*y-2*a) b = 0 := by
  obtain ⟨hl,hu⟩ := abs_lt.mp h
  exact ⟨by linarith, off (by linarith) hb, off (by linarith) hb⟩

theorem highSingle {a y b : ℝ} (ha : 0 < a) (hb : 0 ≤ b)
    (hba : b ≤ a) (h : |y-a| < a/4) :
    a/2 < y ∧ clip (4*y-2*a) b = b := by
  obtain ⟨hl,hu⟩ := abs_lt.mp h
  exact ⟨by linarith, on (by linarith) hb⟩

theorem highPair {a y b : ℝ} (ha : 0 < a) (hb : 0 ≤ b)
    (hba : b ≤ a) (h : |y+2*a| < a/4) :
    clip (-2*y-2*a) b = b := by
  obtain ⟨hl,hu⟩ := abs_lt.mp h
  exact on (by linarith) hb

theorem strictClip {b t : ℝ} (hb : 0 ≤ b) (hb' : b ≤ 1)
    (ht : t = 2 ∨ t = -2) : 0 < |t| ∧ 0 < |t-b| := by
  rcases ht with ht | ht <;> constructor <;> apply abs_pos.mpr <;> linarith

/-- Independent rounding is safe near the cone, even allowing codes
    with no combinatorial meaning. -/
theorem valid {h a E m : ℝ} (inside : 0 ≤ h) (he : 0 ≤ E) (ha : 0 < a-4*E)
    (integerGap : m ≤ -1 ∨ m = 0 ∨ 1 ≤ m) (error : |h-a*m| ≤ E) :
    m = 0 ∨ 1 ≤ m := by
  rcases integerGap with neg | hpos
  · have hu := (abs_le.mp error).2
    nlinarith [mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ a by linarith)
      (show m+1 ≤ 0 by linarith)]
  · exact hpos

#print axioms valid

/-- An arbitrary single wall evaluation h. The integral center value m is
    either zero or separated from zero by one. -/
theorem preserve {h a E m : ℝ} (inside : 0 ≤ h) (he : 0 ≤ E)
    (sep : m = 0 ∨ 1 ≤ m) (error : |h-a*m| ≤ E) :
    let b := max (a-4*E) 0
    0 ≤ h - b*m ∧ h = (h-b*m)+b*m := by
  dsimp
  refine ⟨?_, by ring⟩
  rcases le_total (a-4*E) 0 with ho|ho
  · simpa only [max_eq_right ho, zero_mul, sub_zero] using inside
  rw [max_eq_left ho]
  rcases sep with hz|hz
  · simpa [hz] using inside
  have hlo := (abs_le.mp error).1
  nlinarith [mul_nonneg he (sub_nonneg.mpr hz)]

theorem singleton {v a : ℝ} (h : 0 ≤ a) (hq : v = 0 ∨ v = a) :
    min |v| |v-a| = 0 := by
  rcases hq with hq|hq
  · rw [hq, abs_zero, min_eq_left (abs_nonneg _)]
  · rw [hq, sub_self, abs_zero, min_eq_right (h.trans (le_abs_self a))]

#print axioms low
#print axioms highSingle
#print axioms highPair
#print axioms strictClip
#print axioms preserve
#print axioms singleton
end LocalMask
