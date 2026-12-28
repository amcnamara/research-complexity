import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-! Integer multiplicities on the two sides of a matched boundary.
    A label admits every pair of observations bearing that label. -/
namespace Matching

variable {I J : Type}

/-- Within one label the exact match is the diagonal of a product.
    The cap is on the largest diagonal contribution. -/
theorem oneLabel (s : Finset I) (a b : I → ℕ) (cap : ℕ)
    (h : ∀ i ∈ s, a i * b i ≤ cap) :
    (∑ i ∈ s, a i * b i)^2 ≤ cap * ((∑ i ∈ s, a i) * ∑ i ∈ s, b i) := by
  have hs := Finset.sum_sq_le_sum_mul_sum_of_sq_eq_mul s
    (r := fun i => a i * b i) (f := fun i => a i * b i * a i) (g := b)
    (fun _ _ => Nat.zero_le _) (fun _ _ => Nat.zero_le _)
    (fun _ _ => by simp only [sq, mul_assoc])
  have hp : (∑ i ∈ s, a i * b i * a i) ≤ cap * ∑ i ∈ s, a i := by
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum (fun i hi => Nat.mul_le_mul_right (a i) (h i hi))
  rw [← mul_assoc]
  exact hs.trans (Nat.mul_le_mul_right _ hp)

/-- All labels, with a common cap. The left counts true matches, squared.
    The last sum counts all pairs accepted by comparing labels. -/
theorem labels (s : Finset I) (t : Finset J) (a b : J → I → ℕ) (cap : ℕ)
    (h : ∀ j ∈ t, ∀ i ∈ s, a j i * b j i ≤ cap) :
    (∑ j ∈ t, ∑ i ∈ s, a j i * b j i)^2 ≤
      t.card * cap * ∑ j ∈ t, (∑ i ∈ s, a j i) * ∑ i ∈ s, b j i := by
  have hs := Finset.sum_mul_sq_le_sq_mul_sq t (fun _ => (1 : ℕ))
    (fun j => ∑ i ∈ s, a j i * b j i)
  simp only [one_mul, one_pow, Finset.sum_const, nsmul_eq_mul, mul_one] at hs
  rw [mul_assoc, Finset.mul_sum]
  exact hs.trans (Nat.mul_le_mul_left _ (Finset.sum_le_sum
    (fun j hj => oneLabel s (a j) (b j) cap (h j hj))))

#print axioms oneLabel
#print axioms labels

end Matching
