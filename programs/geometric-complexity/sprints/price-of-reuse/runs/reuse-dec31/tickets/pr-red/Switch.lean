import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The triple comparison (Shigeta–Amano at parameter two, complemented)
and the inequalities to realize it as a loss table. -/
namespace CodedSwitch

def ab (a b d e : ℕ) : ℤ := if a = d ∧ b < e then 1 else 0
def bc (b c e f : ℕ) : ℤ := if b = e ∧ c < f then 1 else 0
def ac (a c d f : ℕ) : ℤ :=
  (if c = f ∧ a < d then 1 else 0) + (if a ≠ d ∧ c > f then 1 else 0)

def entry (a b c d e f : ℕ) : ℤ := 1 - ab a b d e - bc b c e f - ac a c d f

theorem diagonal (a b c : ℕ) : entry a b c a b c = 1 := by
  simp [entry, ab, bc, ac]

theorem binary (a b c d e f : ℕ) :
    entry a b c d e f = 0 ∨ entry a b c d e f = 1 := by
  unfold entry ab bc ac
  split_ifs <;> omega

theorem crossed (a b c d e f : ℕ) (h : a ≠ d ∨ b ≠ e ∨ c ≠ f) :
    entry a b c d e f * entry d e f a b c = 0 := by
  rcases lt_trichotomy a d with ha | ha | ha <;>
    rcases lt_trichotomy b e with hb | hb | hb <;>
    rcases lt_trichotomy c f with hc | hc | hc <;>
    simp [entry, ab, bc, ac, *, ne_of_lt, ne_of_gt] <;>
    omega

/-- The extra translated point is feasible at every selected start. -/
theorem translated (t p h : ℝ) (ht : 1 ≤ t) (hp : 0 ≤ p)
    (hs : (p = 1 ∧ h = 1) ∨ 4 ≤ h) :
    0 ≤ t*p + (h-1)*(h-2)/2 - 1 ∧
    0 ≤ t*p + h*(h-1)/2 ∧
    0 ≤ 2*t*p + (h-1)^2 - 1 := by
  rcases hs with ⟨rfl, rfl⟩ | hh
  · constructor
    · linarith
    · constructor <;> linarith
  · have htp := mul_nonneg (show 0 ≤ t by linarith) hp
    have ht4 := sq_nonneg (h - 4)
    constructor
    · nlinarith
    · constructor <;> nlinarith

/-- Reciprocal cross control with one unknown old gap in each cell. -/
theorem cross_budget {n t a b : ℝ} (ht : 0 < t) (ha : 0 ≤ a)
    (hsmall : 4 * n ^ 2 * a ≤ t) (hbig : b ≤ 2 * t) :
    n ^ 2 * a * b ≤ t ^ 2 := by
  have h := mul_le_mul_of_nonneg_left hbig (mul_nonneg (sq_nonneg n) ha)
  have h' := mul_le_mul_of_nonneg_right hsmall ht.le
  nlinarith only [h, h', sq_nonneg t]

#print axioms diagonal
#print axioms binary
#print axioms crossed
#print axioms translated
#print axioms cross_budget
end CodedSwitch
