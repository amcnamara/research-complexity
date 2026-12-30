import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace PaymentCuts

/-- Load on the first slot and the remaining load of the pair (m,N).
The signed coupling coefficient reappears after subtracting the offset. -/
theorem paired (cp cn a dual t : ℝ) :
    cp*(a*t) + cn*(a*(1-t) + dual) =
      cn*(a+dual) + (cp-cn)*(a*t) := by ring

theorem loss (m p n a t : ℝ) :
    (m-p)*a*t + (m-n)*a*(1-t) = (m-n)*a - (p-n)*(a*t) := by ring

/-- Evaluate one cell of the payment matrix. L and R index the processed
and remaining labels. The hypotheses are the two triangular recurrences.
All entries can be signed after expanding the nonnegative local losses. -/
theorem cutTotal {ι : Type*} (L R : Finset ι)
    (c : ι → ι → ℝ) (h a b s u v : ι → ℝ)
    (forward : ∀ i ∈ L, s i = u i + ∑ j ∈ L, c i j * h j)
    (backward : ∀ i ∈ L, a i = v i + (∑ j ∈ L, c j i * b j) + ∑ j ∈ R, c j i * b j) :
    ∑ i ∈ L, (h i * a i - s i * b i) =
      ∑ i ∈ L, (h i * v i - u i * b i + h i * ∑ j ∈ R, c j i * b j) := by
  have internal :
      ∑ i ∈ L, h i * (∑ j ∈ L, c j i * b j) =
      ∑ i ∈ L, (∑ j ∈ L, c i j * h j) * b i := by
    simp only [Finset.mul_sum, Finset.sum_mul]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  calc
    _ = ∑ i ∈ L, ((h i * v i - u i * b i + h i * ∑ j ∈ R, c j i * b j) +
        h i * (∑ j ∈ L, c j i * b j) - (∑ j ∈ L, c i j * h j) * b i) := by
      apply Finset.sum_congr rfl
      intro i hi
      rw [forward i hi, backward i hi]
      ring
    _ = _ := by
      rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, internal]
      exact add_sub_cancel_right _ _

/-- Reverse a compare-exchange on values carrying decreasing Lipschitz tags.
a is the tag of the lower key, b the tag of the higher key. -/
theorem route (x y a b L : ℝ) (hab : b ≤ a)
    (lip : a - b ≤ L * |x - y|) :
    let v := min (a - b) (L * max (x - y) 0)
    (x ≤ y → a - v = a ∧ b + v = b) ∧
    (y ≤ x → a - v = b ∧ b + v = a) := by
  dsimp only
  constructor
  · intro h
    rw [max_eq_right (sub_nonpos.mpr h), mul_zero, min_eq_right (sub_nonneg.mpr hab)]
    simp
  · intro h
    rw [abs_of_nonneg (sub_nonneg.mpr h)] at lip
    rw [max_eq_left (sub_nonneg.mpr h), min_eq_left lip]
    constructor <;> linarith

#print axioms paired
#print axioms loss
#print axioms cutTotal
#print axioms route
end PaymentCuts
