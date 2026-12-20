import Mathlib.Algebra.Star.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

/- Pad source and target spaces by zeros to use one endomorphism ring.
   G = old backward factor, B = G⁺, C = next backward factor. -/
namespace Condition
variable {R : Type*} [Ring R] [StarRing R]
variable {ι : Type*} [Fintype ι]

theorem complete (G B C : R) (A : ι → R)
    (hG : (∑ i, star (C * A i) * (C * A i)) = star G * G)
    (hGB : star (G * B) = G * B) (hGBG : G * B * G = G) :
    (∑ i, star (C * A i * B) * (C * A i * B)) +
      star (1 - G * B) * (1 - G * B) = 1 := by
  have he : (∑ i, star (C * A i * B) * (C * A i * B)) =
      star B * (∑ i, star (C * A i) * (C * A i)) * B := by
    rw [Finset.mul_sum, Finset.sum_mul]
    simp only [star_mul, mul_assoc]
  rw [he, hG, ← mul_assoc, ← star_mul, hGB, hGBG, star_sub, star_one, hGB,
    sub_mul, one_mul, mul_sub, mul_one, ← mul_assoc, hGBG, sub_self, sub_zero,
    add_sub_cancel]

theorem transport (G B C A X : R) (hs : C * A * B * G = C * A) :
    (C * A * B) * (G * X * star G) * star (C * A * B) =
      C * (A * X * star A) * star C := by
  rw [← mul_assoc, ← mul_assoc, hs, mul_assoc (C * A * X), ← star_mul, hs]
  simp only [star_mul, mul_assoc]

theorem silent (G B X : R) (hs : G * B * G = G) :
    (1 - G * B) * (G * X * star G) = 0 := by
  rw [← mul_assoc, ← mul_assoc, sub_mul, one_mul, hs, sub_self, zero_mul, zero_mul]

#print axioms complete
#print axioms transport
#print axioms silent
end Condition
