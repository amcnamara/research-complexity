import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Equality in a common sample of the signed pair tests.
    The charge inputs are the realized inequalities of sn-real-support/block.md
    at 22c5bf153de7e9fbc2ca281463b10081fc9a1485, before rounding away slack. -/
namespace CutLaws

theorem strictPay (N ell s Z X : ℕ) (enough : 1280 ≤ ell)
    (rare : Z ≤ s) (small : 64 * Z ≤ 3 * N)
    (many : 0 < s → 15 * min (ell*s) (2*N) ≤ 512*X) :
    5*Z ≤ 4*X := by
  by_cases hs : 0 < s
  · have bound := many hs
    have := Nat.mul_le_mul_right s enough
    rw [Nat.min_def] at bound
    split at bound <;> omega
  · omega

private theorem skew (u v : ℕ) (small : 4*u ≤ u+v) :
    16*(u*v) ≤ 3*((u+v)*(u+v)) := by
  nlinarith [Nat.mul_le_mul_left (3*v-u) (show 3*u ≤ v by omega),
    Nat.sub_add_cancel (show u ≤ 3*v by omega),
    Nat.mul_sub_left_distrib v (3*v) u, Nat.mul_sub_left_distrib u (3*v) u]

/-- The two parts have sizes u,v. C counts actual covers. X counts missing
preferred cross marks, Z minority marks, L lost covers, J new covers. -/
theorem row (u v Q C X Z L J : ℕ) (big : 16 ≤ u+v)
    (account : C + X ≤ Q + u*v + Z)
    (pay : u+v ≤ 4*u → u+v ≤ 4*v → 5*Z ≤ 4*X)
    (cap : 64*Z ≤ 3*((u+v)*(u+v)))
    (change : C + L = Q + u*v + J) (gain : J ≤ Z) :
    C ≤ Q + (u+v)*(u+v)/4 ∧
    (C = Q + (u+v)*(u+v)/4 → u ≤ v+1 ∧ v ≤ u+1 ∧ L = 0 ∧ J = 0) := by
  have square := Nat.mul_le_mul big big
  by_cases h : u+v ≤ 4*u ∧ u+v ≤ 4*v
  · have := pay h.1 h.2
    have prod : 4*(u*v) ≤ (u+v)*(u+v) := by
      nlinarith [sq_nonneg ((u:ℤ) - v)]
    refine ⟨by omega, ?_⟩
    intro eq
    have near : (u+v)*(u+v) ≤ 4*(u*v)+3 := by omega
    have gap (a b : ℕ) (h : (a+b)*(a+b) ≤ 4*(a*b)+3) : a ≤ b+1 := by
      by_contra hn
      have le : b+2 ≤ a := by omega
      obtain ⟨c,rfl⟩ := Nat.exists_eq_add_of_le le
      nlinarith
    have first := gap u v near
    rw [Nat.add_comm u v, Nat.mul_comm u v] at near
    have second := gap v u near
    omega
  · have bound : 16*(u*v) ≤ 3*((u+v)*(u+v)) := by
      by_cases hu : 4*u ≤ u+v
      · exact skew u v hu
      · rw [Nat.mul_comm u v, Nat.add_comm u v]
        exact skew v u (by omega)
    omega

open Finset
variable {I J K : Type*} [Fintype I] [Fintype J]

private theorem tight {f g : I → ℝ} (le : ∀ i, f i ≤ g i)
    (same : ∑ i, g i ≤ ∑ i, f i) (i : I) : f i = g i := by
  by_contra h
  exact (not_lt_of_ge same) (sum_lt_sum (fun k _ => le k)
    ⟨i, mem_univ i, lt_of_le_of_ne (le i) h⟩)

/-- I indexes draws, J signed pairs, K balanced colorings. Given the
row implication, passing all weak tests forces a solution for the
original weights. No positive lower bound on an individual mass. -/
theorem witness (w : I → ℝ) (goal : J → ℝ) (table : I → J → ℝ)
    (cut : K → J → ℝ) (budget : ℝ)
    (positive : ∀ i, 0 < w i) (one : ∑ i, w i = 1)
    (total : ∑ j, goal j = budget)
    (rows : ∀ i, ∑ j, table i j ≤ budget)
    (rigid : ∀ i, ∑ j, table i j = budget → ∃ k, table i = cut k)
    (pass : ∀ j, goal j ≤ ∑ i, w i * table i j) :
    ∃ color : I → K, ∀ j, ∑ i, w i * cut (color i) j = goal j := by
  have rwgt (i : I) : w i * ∑ j, table i j ≤ w i * budget :=
    mul_le_mul_of_nonneg_left (rows i) (positive i).le
  have price : ∑ i, w i * budget = budget := by rw [← sum_mul, one, one_mul]
  have swap : ∑ i, w i * ∑ j, table i j = ∑ j, ∑ i, w i * table i j := by
    simp only [mul_sum]
    exact sum_comm
  have column : ∀ j, goal j = ∑ i, w i * table i j := by
    apply tight pass
    rw [← swap, total, ← price]
    exact sum_le_sum fun i _ => rwgt i
  have equal : ∑ i, w i * budget ≤ ∑ i, w i * ∑ j, table i j := by
    rw [price, swap, ← total]
    exact sum_le_sum fun j _ => pass j
  have rc (i : I) : ∃ k, table i = cut k :=
    rigid i (mul_left_cancel₀ (positive i).ne' (tight rwgt equal i))
  choose color eq using rc
  refine ⟨color, fun j => ?_⟩
  simp only [← eq, ← column]

#print axioms strictPay
#print axioms row
#print axioms witness
end CutLaws
