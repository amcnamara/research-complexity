import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace RareSpans
open Finset

variable {I : Type*}

/-- The row inequality in (6). The row excludes the diagonal, p is
Mᵢᵢ, b is its tested coordinate and cⱼ is -Mᵢⱼ times √(βᵢ/βⱼ). -/
theorem coordinate (row : Finset I) (c v w : I → ℝ)
    (p b K β h a normSq : ℝ) (hp : 0 < p) (hK : 0 ≤ K)
    (ha : 0 < a) (hh : β ^ 2 ≤ β * h) (charge : β * h ≤ 2 * a * p)
    (ann : p * b = ∑ j ∈ row, c j * v j)
    (cross : ∀ j ∈ row, c j ^ 2 ≤ K * β ^ 2 * w j)
    (projection : ∑ j ∈ row, w j ≤ p)
    (norm : ∑ j ∈ row, v j ^ 2 ≤ normSq) :
    b ^ 2 ≤ 2 * K * a * normSq := by
  have hc : ∑ j ∈ row, c j ^ 2 ≤ 2 * K * a * p ^ 2 := by
    calc
      _ ≤ ∑ j ∈ row, K * β ^ 2 * w j := sum_le_sum cross
      _ = K * β ^ 2 * ∑ j ∈ row, w j := (mul_sum ..).symm
      _ ≤ K * β ^ 2 * p := mul_le_mul_of_nonneg_left projection
        (mul_nonneg hK (sq_nonneg _))
      _ ≤ K * (2 * a * p) * p := mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_left (hh.trans charge) hK) hp.le
      _ = _ := by ring
  apply le_of_mul_le_mul_left _ (pow_pos hp 2)
  calc
    _ = (p * b) ^ 2 := (mul_pow ..).symm
    _ = (∑ j ∈ row, c j * v j) ^ 2 := by rw [ann]
    _ ≤ _ := sum_mul_sq_le_sq_mul_sq row c v
    _ ≤ (2 * K * a * p ^ 2) * normSq := mul_le_mul hc norm
      (sum_nonneg fun _ _ => sq_nonneg _) (by positivity)
    _ = _ := by ring

/-- Orthogonality and the compression bound imply that the affine
part has at least half its squared norm on the active set. -/
theorem capture (f v s : ℝ) (hv : 0 ≤ v) (hs : 0 ≤ s)
    (orth : f ≤ 2 * v) (cs : v ^ 2 ≤ f * s) : v ≤ 2 * s := by
  by_cases h : v = 0
  · linarith
  apply le_of_mul_le_mul_left _ (lt_of_le_of_ne hv (Ne.symm h))
  nlinarith [mul_le_mul_of_nonneg_right orth hs]

/-- Probability conclusion of (7) after dividing by the positive
second moment. x and y bound the active and exceptional contributions. -/
theorem frequent (a r x y : ℝ) (small : a ≤ 1/48)
    (activation : x ^ 2 ≤ 3 * a) (exception : y ^ 2 ≤ 3 * r)
    (energy : 1 ≤ y + 2 * x) : 1/12 ≤ r := by
  have hx : x ≤ 1/4 := by nlinarith [sq_nonneg (x - 1/4)]
  have hy : 1/2 ≤ y := by linarith
  nlinarith [sq_nonneg (y - 1/2)]

/-- Last step of (9), including all three pairings. P2 is the
entrywise square of the symmetric projection, whose row sums are l. -/
theorem fourth (s : Finset I) (α l : I → ℝ) (P2 : I → I → ℝ)
    (a L : ℝ) (ha : 0 ≤ a) (hL : 0 ≤ L)
    (prob : ∀ i ∈ s, 0 ≤ α i ∧ α i ≤ a)
    (diag : ∀ i ∈ s, 0 ≤ l i ∧ l i ≤ L)
    (nn : ∀ i ∈ s, ∀ j ∈ s, 0 ≤ P2 i j)
    (rows : ∀ i ∈ s, ∑ j ∈ s, P2 i j = l i) :
    (∑ i ∈ s, α i * l i ^ 4) +
      3 * (∑ i ∈ s, ∑ j ∈ s, α i * α j * l i * l j * P2 i j) ≤
      (L ^ 4 + 3 * a * L ^ 3) * ∑ i ∈ s, α i := by
  rw [mul_sum, ← sum_add_distrib, mul_sum]
  refine sum_le_sum ?_
  intro i hi
  obtain ⟨ai, _⟩ := prob i hi
  obtain ⟨li, liL⟩ := diag i hi
  have pairs : (∑ j ∈ s, α i * α j * l i * l j * P2 i j) ≤
      α i * a * L ^ 3 := by
    calc
      _ ≤ ∑ j ∈ s, (α i * a * L * L) * P2 i j := by
        refine sum_le_sum ?_
        intro j hj
        apply mul_le_mul_of_nonneg_right _ (nn i hi j hj)
        have t := mul_le_mul_of_nonneg_left (prob j hj).2 ai
        exact mul_le_mul (mul_le_mul t liL li (mul_nonneg ai ha))
          (diag j hj).2 (diag j hj).1 (by positivity)
      _ = (α i * a * L * L) * l i := by rw [← mul_sum, rows i hi]
      _ ≤ (α i * a * L * L) * L := mul_le_mul_of_nonneg_left liL (by positivity)
      _ = _ := by ring
  have single := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ li liL 4) ai
  linarith

#print axioms coordinate
#print axioms capture
#print axioms frequent
#print axioms fourth

end RareSpans
