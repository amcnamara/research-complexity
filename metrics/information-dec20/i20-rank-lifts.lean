import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Star.Basic
import Mathlib.Tactic.Ring

namespace RankLifts

/-- H = square root of mean, J = inverse square root on support,
P = support projection. The transpose of the reference effect is
(J U)(J U)*. -/
theorem prepare {M : Type*} [Monoid M] [StarMul M]
    (H J P U : M) (self : star H = H) (inv : H * J = P)
    (supp : P * U = U) :
    H * (J * U * star (J * U)) * H = U * star U := by
  have eq : H * (J * U) = U := by rw [← mul_assoc, inv, supp]
  have eq' := congrArg star eq
  rw [star_mul, self] at eq'
  rw [← mul_assoc H, eq, mul_assoc, eq']

/-- Dual statement for the integrated transpose POVM, with the
mean given by the square of H. -/
theorem complete {M : Type*} [Monoid M] [StarMul M]
    (H J P : M) (self : star H = H) (inv : J * H = P)
    (ps : star P = P) (pp : P * P = P) :
    J * (H * H) * star J = P := by
  have eq := congrArg star inv
  rw [star_mul, self, ps] at eq
  rw [← mul_assoc J, inv, mul_assoc, eq, pp]

/-- Pairing the second-segment complementary blocks. -/
def form (a b c d e f u v w : ℝ) :=
  a*u^2 + b*v^2 + c*w^2 + 2*d*u*v + 2*e*u*w + 2*f*v*w

theorem complement (a b c d e f u v w : ℝ) :
    form a b c d e f u v w +
    (form (1-a) (1-b) (1-c) (-d) (-e) (-f) u v w +
      (1-(u^2+v^2+w^2))) = 1 := by
  unfold form
  ring

#print axioms prepare
#print axioms complete
#print axioms complement
end RankLifts
