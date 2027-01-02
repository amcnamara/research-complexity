import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace JointDraws
open Finset

-- A proposal is true whenever the desired label is on. Equal probability
-- forces equality at every supported point of this finite space.
theorem saturated {s : Finset ℕ} (p f h : ℕ → ℝ)
    (hp : ∀ j ∈ s, 0 < p j) (hl : ∀ j ∈ s, f j ≤ h j)
    (he : ∑ j ∈ s, p j * f j = ∑ j ∈ s, p j * h j) :
    ∀ j ∈ s, f j = h j := by
  intro i hi
  refine (hl i hi).eq_or_lt.resolve_right fun hlt => ?_
  have hs : ∑ j ∈ s, p j * f j < ∑ j ∈ s, p j * h j :=
    sum_lt_sum (fun j hj => mul_le_mul_of_nonneg_left (hl j hj) (hp j hj).le)
      ⟨i, hi, mul_lt_mul_of_pos_left hlt (hp i hi)⟩
  exact (ne_of_lt hs) he

-- Compress any single inclusion or pair probability before the next draw.
theorem step {s a b : Finset ℕ} (p q x y r f : ℕ → ℝ)
    (he : ∑ i ∈ a, p i * x i = ∑ j ∈ b, q j * y j) :
    ∑ l ∈ s, ∑ i ∈ a, p i * r l * (x i * f l) =
    ∑ l ∈ s, ∑ j ∈ b, q j * r l * (y j * f l) := by
  apply sum_congr rfl
  intro l _
  have h (u v : ℝ) : u * r l * (v * f l) = u*v*(r l*f l) := by ring
  simp_rw [h, ← sum_mul, he]

-- Even variable-cardinality partial records have fixed size at termination.
theorem fixedSize {s : Finset ℕ} (p n : ℕ → ℝ) (r : ℝ)
    (hp : ∀ i ∈ s, 0 < p i) (hm : ∑ i ∈ s, p i = 1)
    (h1 : ∑ i ∈ s, p i * n i = r)
    (h2 : ∑ i ∈ s, p i * (n i * (n i-1)) = r*(r-1)) :
    ∀ i ∈ s, n i = r := by
  have hz : ∑ i ∈ s, p i * (n i - r)^2 = 0 := by
    have h (i : ℕ) : p i * (n i - r)^2 =
        p i * (n i * (n i-1)) + (p i * n i)*(1-2*r) + p i * r^2 := by ring
    simp_rw [h]
    rw [sum_add_distrib, sum_add_distrib, ← sum_mul, ← sum_mul, h2, h1, hm]
    ring
  intro i hi
  have hx := (sum_eq_zero_iff_of_nonneg
    (fun j hj => mul_nonneg (hp j hj).le (sq_nonneg (n j-r)))).mp hz i hi
  have hn := (mul_eq_zero.mp hx).resolve_left (hp i hi).ne'
  nlinarith [sq_nonneg (n i-r)]

#print axioms saturated
#print axioms step
#print axioms fixedSize
end JointDraws
