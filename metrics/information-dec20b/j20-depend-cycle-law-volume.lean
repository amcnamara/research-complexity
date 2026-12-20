import Mathlib.MeasureTheory.Measure.Haar.NormedSpace
import Mathlib.Data.Matrix.Basic
namespace CycleVolume
open Finset

/-- The squared updates are charged only when a future forecast changes. -/
theorem update {ι : Type} (s : Finset ι) (p m : ι → ℝ) (a : ℝ)
    (hp : ∑ i ∈ s, p i = 1) (hm : ∑ i ∈ s, p i*m i = a) :
    ∑ i ∈ s, p i*(m i - a)^2 = (∑ i ∈ s, p i*(m i)^2) - a^2 := by
  have h : ∀ i, p i*(m i - a)^2 =
      p i*(m i)^2 - p i*m i*(2*a) + p i*a^2 := by intro i; ring
  simp_rw [h]
  rw [sum_add_distrib, sum_sub_distrib, ← sum_mul, ← sum_mul, hm, hp]
  ring

/-- Centered variance bounds the error in a linear contrast. -/
theorem contrast (a b c d : ℝ) :
    ((a+b)-(c+d))^2 ≤ 2*((a+b)^2+(c+d)^2) := by
  nlinarith [sq_nonneg (a+b+(c+d))]

/-- The commutator of an inverse factors through the initial commutator. -/
theorem commuteInverse {R : Type} [Ring R] (b a p : R) (h : b*a = 1) (k : a*b = 1) :
    b*p - p*b = b*(p*a-a*p)*b := by
  rw [mul_sub, sub_mul, ← mul_assoc b a p, h, one_mul,
      mul_assoc b (p*a) b, mul_assoc p a b, k, mul_one]

theorem inverseError {R : Type} [Ring R] (b a c d : R) (h : a*b = 1) (k : c*d = 1) :
    a-d = a*(c-b)*d := by
  rw [mul_sub, sub_mul, mul_assoc a c d, k, h, one_mul, mul_one]

#print axioms update
#print axioms contrast
#print axioms commuteInverse
#print axioms inverseError
end CycleVolume
