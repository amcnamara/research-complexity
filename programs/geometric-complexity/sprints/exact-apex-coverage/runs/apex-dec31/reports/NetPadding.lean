import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ApexPadding

def diag (x y : ℝ) := max (4*x) (6*y)
def off (x y : ℝ) := max (x + 5*y) (3*x + y)

theorem twoSlots (x y : ℝ) :
    max x y + max (3*x) (5*y) = max (diag x y) (off x y) := by
  unfold diag off
  apply le_antisymm
  · rcases le_total x y with h|h <;> rcases le_total (3*x) (5*y) with k|k
    · rw [max_eq_right h, max_eq_right k]
      exact le_trans (by linarith : y + 5*y ≤ 6*y)
        (le_trans (le_max_right _ _) (le_max_left _ _))
    · rw [max_eq_right h, max_eq_left k]
      exact le_trans (by linarith : y + 3*x ≤ 3*x + y)
        (le_trans (le_max_right _ _) (le_max_right _ _))
    · rw [max_eq_left h, max_eq_right k]
      exact le_trans (le_max_left _ _) (le_max_right _ _)
    · rw [max_eq_left h, max_eq_left k]
      exact le_trans (by linarith : x + 3*x ≤ 4*x)
        (le_trans (le_max_left _ _) (le_max_left _ _))
  · have a := le_max_left x y
    have b := le_max_right x y
    have c := le_max_left (3*x) (5*y)
    have d := le_max_right (3*x) (5*y)
    exact max_le (max_le (by linarith) (by linarith)) (max_le (by linarith) (by linarith))

-- Formal coefficients of the left sum minus the diagonal representation
-- after fixing any coherent choices at the previously copied comparisons.
theorem gapCoeff (T u v : ℝ) (ht : 0 ≤ T) (hu : 0 ≤ u ∧ u ≤ T/2)
    (hv : 0 ≤ v ∧ v ≤ T/2) :
    T/2 ≤ u - v + T ∧
    (0 ≤ u+v ∧ u+v ≤ 2*T) ∧
    (0 ≤ u+T ∧ u+T ≤ 2*T) ∧ (0 ≤ v ∧ v ≤ 2*T) := by
  obtain ⟨h₁,h₂⟩ := hu
  obtain ⟨h₃,h₄⟩ := hv
  constructor
  · linarith
  · exact ⟨⟨by linarith, by linarith⟩, ⟨by linarith, by linarith⟩,
      ⟨by linarith, by linarith⟩⟩

theorem leftPivot (h : ℝ) (hh : 0 < h) :
    off h 0 < diag h 0 ∧ 6*(0:ℝ) < 4*h ∧
    max 0 h - 0 = h ∧ diag 0 h - 4*0 = 6*h := by
  unfold off diag
  rw [max_eq_right hh.le, max_eq_right (by linarith : 4*(0:ℝ) ≤ 6*h)]
  exact ⟨lt_of_lt_of_le (max_lt (by linarith) (by linarith) :
    max (h+5*0) (3*h+0) < 4*h) (le_max_left _ _), by linarith, by ring, by ring⟩

theorem rightPivot (h : ℝ) (hh : 0 < h) :
    off 0 h < diag 0 h ∧ 4*(0:ℝ) < 6*h ∧
    max h 0 - 0 = h ∧ diag h 0 - 6*0 = 4*h := by
  unfold off diag
  rw [max_eq_left hh.le, max_eq_left (by linarith : 6*(0:ℝ) ≤ 4*h)]
  exact ⟨lt_of_lt_of_le (max_lt (by linarith) (by linarith) :
    max (0+5*h) (3*0+h) < 6*h) (le_max_right _ _), by linarith, by ring, by ring⟩

theorem normalize (a h t l B : ℝ) (ht : 0 < t) (hl : 0 < l) (hb : 0 ≤ B)
    (ha : B*l ≤ a) (hh : t ≤ h) : B ≤ a*h/(t*l) := by
  apply (le_div_iff₀ (mul_pos ht hl)).mpr
  calc
    B * (t*l) = B*l*t := by ring
    _ ≤ a*h := mul_le_mul ha hh ht.le (le_trans (mul_nonneg hb hl.le) ha)

#print axioms twoSlots
#print axioms gapCoeff
#print axioms leftPivot
#print axioms rightPivot
#print axioms normalize
end ApexPadding
