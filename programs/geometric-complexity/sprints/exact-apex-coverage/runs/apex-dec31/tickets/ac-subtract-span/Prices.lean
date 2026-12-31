import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace ApexPrices

/-- Every nonlinear part at a label that has not obtained a plain
    x hinge. Coefficients start as arbitrary reals. -/
def pieces (a b c d h x t : ℝ) : ℝ :=
  a * max (max 0 t) x + b * max (max 0 (-t)) x +
  c * max 0 (x-t) + d * max 0 (x+t) + h * max 0 t

def Mid (f : ℝ → ℝ → ℝ) : Prop :=
  ∀ x t i j, 2 * f x t ≤ f (x-i) (t-j) + f (x+i) (t+j)

theorem signs (a b c d h : ℝ) (convex : Mid (pieces a b c d h)) :
    0 ≤ a ∧ 0 ≤ b ∧ 0 ≤ c ∧ 0 ≤ d ∧ 0 ≤ h := by
  have ha := convex 0 (-2) 1 0
  have hb := convex 0 2 1 0
  have hc := convex (-2) (-2) 1 0
  have hd := convex (-2) 2 1 0
  have hh := convex 2 0 0 1
  norm_num [pieces, max_def] at ha hb hc hd hh
  exact ⟨by linarith, by linarith, by linarith, by linarith, by linarith⟩

theorem compare (a b c d h : ℝ) (convex : Mid (pieces a b c d h)) :
    pieces a b c d h 1 0 + pieces a b c d h (-1) 0 ≤
    pieces a b c d h 0 1 + pieces a b c d h 0 (-1) := by
  have hh := (signs a b c d h convex).2.2.2.2
  norm_num [pieces, max_def]
  linarith

/-- The two pairs of exchange indices can vary separately on marks. -/
theorem independent (a b c d A s t : ℝ)
    (nonzero : A ≠ 0)
    (one : c*A = 0) (two : d*A = 0)
    (left : a+c*s+d*t = 0) (right : b+c*t+d*s = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 := by
  have hc := (mul_eq_zero.mp one).resolve_right nonzero
  have hd := (mul_eq_zero.mp two).resolve_right nonzero
  simp [hc, hd] at left right
  exact ⟨left, right, hc, hd⟩

/-- The residual factor two keeps both signs of the transverse
    value strictly away from all competitors at every other mean. -/
theorem separate (A b j : ℝ) (large : 3*b < A) (pos : 0 < b)
    (disc : j ≤ -1 ∨ 0 ≤ j) :
    A*j + 2*b < -b ∨ b < A*j + 2*b := by
  have ha : 0 < A := by linarith
  rcases disc with h|h
  · left
    nlinarith [mul_le_mul_of_nonneg_left h ha.le]
  · right
    nlinarith [mul_nonneg ha.le h]

/-- A price distinguishing the two neighbor values when the
    label ties must break a zero on at least one swap. -/
theorem unlock (a b c A : ℝ) (zero : a = 0)
    (moved : A*(b-c) + 2*a ≠ 0) : b ≠ 0 ∨ c ≠ 0 := by
  by_contra h
  push_neg at h
  exact moved (by simp [zero, h.1, h.2])

theorem loss (A p J w t l : ℝ) (amplify : 0 ≤ A)
    (mass : 1/4 ≤ p) (length : 0 ≤ l) (visible : l ≤ w)
    (comparison : w ≤ t) (slack : p*A*t ≤ J) : A*l/4 ≤ J := by
  have ht : 0 ≤ t := by linarith
  have h₁ := mul_le_mul_of_nonneg_left (visible.trans comparison) amplify
  have h₂ := mul_le_mul_of_nonneg_right mass (mul_nonneg amplify ht)
  linarith

theorem count_level (q d : ℝ) (j l i : ℝ) (eq : q = d) :
    (q-i+j-d) - (q-i+l-d) = j-l ∧ q - d = 0 := by
  constructor <;> linarith

#print axioms signs
#print axioms compare
#print axioms independent
#print axioms separate
#print axioms unlock
#print axioms loss
#print axioms count_level
end ApexPrices
