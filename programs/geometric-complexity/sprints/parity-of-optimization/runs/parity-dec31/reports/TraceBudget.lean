import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Algebra of a lifted trace and an integer price that witnesses failure.
   The polyhedral fan and the incidence interpretation are proved in the note. -/
namespace TraceBudget

open Matrix

variable {I : Type} [Fintype I] [DecidableEq I]

/-- Split each lifted addition constraint once. The base case is supplied
    by the reduced incidence determinant bound. -/
inductive Split : ℕ → Matrix I I ℤ → Prop where
  | leaf (M : Matrix I I ℤ) (h : |M.det| ≤ 1) : Split 0 M
  | step {a : ℕ} (M : Matrix I I ℤ) (i : I) (u v : I → ℤ)
      (l : Split a (M.updateRow i u)) (r : Split a (M.updateRow i v)) :
      Split (a+1) (M.updateRow i (u+v))

theorem detBound {a : ℕ} {M : Matrix I I ℤ} (t : Split a M) :
    |M.det| ≤ (2:ℤ)^a := by
  induction t with
  | leaf M h => simpa using h
  | step M i u v _ _ hl hr =>
    rw [det_updateRow_add, pow_succ]
    exact (abs_add_le _ _).trans (by linarith)

/-- On a segment from strictly positive slacks u to a point v violating
    row i, the smallest positive crossing ratio works for every row j. -/
theorem crossing (ui vi uj vj : ℤ) (hu : 0 < ui) (hv : vi < 0)
    (hj : 0 < uj) (first : vj < 0 → ui * (-vj) ≤ uj * (-vi)) :
    (-vi) * ui + ui * vi = 0 ∧ 0 ≤ (-vi) * uj + ui * vj := by
  constructor
  · ring
  by_cases h : vj < 0
  · nlinarith [first h]
  · exact add_nonneg (mul_nonneg (by omega) hj.le) (mul_nonneg hu.le (by omega))

theorem size (b a u v N R : ℤ) (hb : |b| ≤ N*R) (ha : |a| ≤ 3*N^3*R)
    (hu : |u| ≤ 3*N^2*R) (hv : |v| ≤ R) :
    |b*u+a*v| ≤ 6*N^3*R^2 := by
  refine (abs_add_le _ _).trans ?_
  rw [abs_mul, abs_mul]
  have h₁ := mul_le_mul hb hu (abs_nonneg u) ((abs_nonneg b).trans hb)
  have h₂ := mul_le_mul ha hv (abs_nonneg v) ((abs_nonneg a).trans ha)
  nlinarith only [h₁,h₂]

/-- Both unit perturbations remain in the closed chosen chamber. -/
theorem keep (gap R component : ℤ) (hg : 1 ≤ gap) (hc : |component| ≤ R) :
    0 ≤ R*gap + component ∧ 0 ≤ R*gap - component := by
  have hR := (abs_nonneg _).trans hc
  have h := mul_le_mul_of_nonneg_left hg hR
  rw [abs_le] at hc
  constructor <;> linarith

/-- The two compared values of a common slope have even difference. -/
theorem parity (f a h : ℤ) :
    (f+a)%2 ≠ (h+1)%2 ∨ (f-a)%2 ≠ h%2 := by omega

theorem hit (g h r T : ℤ) (hg : 1 ≤ g) (hh : |h| ≤ r) (ht : r < T) :
    0 < T*g+h := by
  have h₁ : 0 ≤ T := by linarith [(abs_nonneg h).trans hh]
  have h₂ := mul_le_mul_of_nonneg_left hg h₁
  rw [abs_le] at hh
  linarith

/-- Q+K lies inside the larger body, whose support is affine on this
    segment. The second difference of the smaller support is at least one. -/
theorem loss (pm p pp qm q qp : ℝ) (flat : pm+pp = 2*p)
    (left : qm ≤ pm) (right : qp ≤ pp) (crease : 2*q+1 ≤ qm+qp) :
    1 ≤ 2*(p-q) := by linarith

theorem defect (M err gap : ℝ) (hl : 1 ≤ 2*gap)
    (hub : gap ≤ err*M) : 1 ≤ 2*M*err := by nlinarith

/-- The control's two sums differ by the smaller nonnegative excess. -/
theorem excess (p q x y : ℤ) :
    p+q - max (x+q) (p+y) = min (p-x) (q-y) := by
  rcases le_total (x+q) (p+y) with h|h
  · rw [max_eq_right h, min_eq_right (by omega)]
    omega
  · rw [max_eq_left h, min_eq_left (by omega)]
    omega

theorem hidden (x y k : ℤ) (hk : 1 ≤ k) (hy : -k ≤ y) :
    min (max 0 x - x) (max y (k*x) - y) = 0 := by
  by_cases hx : 0 ≤ x
  · rw [max_eq_right hx, sub_self, min_eq_left (by linarith [le_max_left y (k*x)])]
  · have h := mul_le_mul_of_nonneg_left (show x ≤ -1 by omega) (show 0 ≤ k by omega)
    rw [max_eq_left (by omega : x ≤ 0), max_eq_left (by linarith : k*x ≤ y)]
    omega

theorem visible (k : ℤ) :
    min (max 0 (-1:ℤ) - (-1)) (max (-k-1) (k*(-1)) - (-k-1)) = 1 := by
  simp only [mul_neg, mul_one]
  omega

#print axioms detBound
#print axioms crossing
#print axioms size
#print axioms keep
#print axioms parity
#print axioms hit
#print axioms loss
#print axioms defect
#print axioms excess
#print axioms hidden
#print axioms visible

end TraceBudget
