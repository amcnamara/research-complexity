import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace SharedWords

/-- The reference conditional leaf measure retains a fraction of the
tilted conditional leaf measure on one matching coordinate. -/
theorem retain (p q a b : ℝ) (hp : p ≤ 2*q) (hq : 0 ≤ q)
    (hb : 0 ≤ b) (ha : b ≤ 4*a) : p*b ≤ 8*q*a := by
  calc
    _ ≤ (2*q)*b := mul_le_mul_of_nonneg_right hp hb
    _ ≤ (2*q)*(4*a) := mul_le_mul_of_nonneg_left ha (by linarith)
    _ = _ := by ring

/-- Multiply likelihood and score bounds inside a pinned star. -/
theorem pin (p f q u r : ℝ) (hp : 0 ≤ p) (hu : 0 ≤ u)
    (hf : f ≤ u) (hr : p ≤ r*q) :
    p*f ≤ r*q*u := (mul_le_mul_of_nonneg_left hf hp).trans
      (mul_le_mul_of_nonneg_right hr hu)

/-- A stopped-prefix sum before applying Holder. -/
theorem stopped {ι : Type*} (S : Finset ι) (p q c : ι → ℝ) (D : ℝ)
    (h : ∀ i ∈ S, p i ≤ D*(q i*c i)) :
    (∑ i ∈ S, p i) ≤ D*∑ i ∈ S, q i*c i := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum h

/-- If the current negative-log bound is discounted and loses d,
cumulative old losses need not be discounted in the weaker estimate. -/
theorem recur (x y H b g d : ℝ) (hb : 0 ≤ b) (hg : g ≤ 1)
    (hpos : 0 ≤ g) (hy : H-b ≤ y) (h : g*y-d ≤ x) :
    g*H-(b+d) ≤ x := by
  nlinarith [mul_le_mul_of_nonneg_left hy hpos, mul_le_mul_of_nonneg_right hg hb]

/-- A collision count in distinct previous stars cannot charge the
whole current star for each touched leaf. -/
theorem exposed {ι : Type*} (S : Finset ι) (w : ι → ℕ) (a s : ℕ)
    (ha : a ≤ s) (hw : ∑ i ∈ S, w i ≤ s) :
    a + ∑ i ∈ S, w i ≤ s+s := Nat.add_le_add ha hw

#print axioms retain
#print axioms pin
#print axioms stopped
#print axioms recur
#print axioms exposed
end SharedWords
