import Mathlib.Data.Real.Basic
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ScalarBorn

/-- Regression quadratic after putting d = J P a, where P is the first
    derivative and J is the inverse of A plus a ridge L. -/
theorem regression {R : Type} [Ring R] (A L J P Q : R)
    (left : J * (A + L) = 1) :
    Q - 2 * P * J * P + P * J * A * J * P =
    Q - P * J * P - P * J * L * J * P := by
  calc
    _ = Q - 2 * P * J * P + P * (J * (A + L)) * J * P -
          P * J * L * J * P := by noncomm_ring
    _ = _ := by rw [left]; noncomm_ring

/-- Undo both exterior inverses in the second derivative of the
    ridge expression. The scalar factor λ² is removed beforehand. -/
theorem exterior {R : Type} [Ring R] (M J P Q : R)
    (left : J * M = 1) (right : M * J = 1) :
    M * (J * Q * J - J * P * J * P * J) * M = Q - P * J * P := by
  calc
    _ = (M*J) * (Q - P*J*P) * (J*M) := by noncomm_ring
    _ = _ := by rw [right, left, one_mul, mul_one]

/-- The weighted quadratic error dominates the fourth-moment test (11).
    Here u and v are magnitudes and b bounds the squared sum of magnitudes. -/
theorem transport (u v b : ℝ) (h : u^2 + v^2 ≤ b) :
    (u^2-v^2)^2 ≤ 2*b*(u-v)^2 := by
  have hsum : (u+v)^2 ≤ 2*b := by nlinarith only [h, sq_nonneg (u-v)]
  nlinarith only [mul_le_mul_of_nonneg_right hsum (sq_nonneg (u-v))]

def inner (x y u v : ℝ) := x*u + y*v

/-- The determinant of the real Gram matrix of three complex scalars. -/
theorem planar (x y u v s t : ℝ) :
    inner x y x y * inner u v u v * inner s t s t +
    2 * inner x y u v * inner u v s t * inner x y s t -
    inner x y x y * (inner u v s t)^2 -
    inner u v u v * (inner x y s t)^2 -
    inner s t s t * (inner x y u v)^2 = 0 := by
  unfold inner
  ring

#print axioms regression
#print axioms exterior
#print axioms transport
#print axioms planar
end ScalarBorn
