import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Positivity

/-! The projected block of a column is affine with constant a and slope b.
    Even after seeing all projections we may select a different monomial
    for each outcome. -/

namespace GridProjection
open Finset
variable {I P J : Type} [Fintype I] [DecidableEq I] [Fintype P] [Fintype J]

def cost (L a b : ℝ) := max |a| (L * |b|)

def coeff (a b : I → P → ℝ) (p : I → P) (s : Finset I) : ℝ :=
  ∏ i, if i ∈ s then b i (p i) else a i (p i)

theorem budget (L : ℝ) (hL : 1 ≤ L) (d : ℕ)
    (a b : I → P → ℝ) (pick : (I → P) → Finset I)
    (large : ∀ p, d ≤ (pick p).card)
    (one : ∀ i, ∑ u, cost L (a i u) (b i u) ≤ (Fintype.card P : ℝ)) :
    L^d * ∑ p, |coeff a b p (pick p)| ≤ (Fintype.card (I → P) : ℝ) := by
  let w := fun i u => cost L (a i u) (b i u)
  have nw (i : I) (u : P) : 0 ≤ w i u :=
    le_trans (abs_nonneg _) (le_max_left _ _)
  have lp : 0 ≤ L := le_trans zero_le_one hL
  have step (p : I → P) :
      L^d * |coeff a b p (pick p)| ≤ ∏ i, w i (p i) := by
    apply le_trans (mul_le_mul_of_nonneg_right
      (pow_le_pow_right₀ hL (large p)) (abs_nonneg _))
    have pw : L^(pick p).card = ∏ i : I, if i ∈ pick p then L else 1 := by
      rw [← prod_filter]
      simp
    rw [pw, coeff, abs_prod, ← prod_mul_distrib]
    apply prod_le_prod
    · intro i _
      split <;> positivity
    intro i _
    dsimp [w, cost]
    split
    · exact le_max_right _ _
    · rw [one_mul]
      exact le_max_left _ _
  rw [mul_sum]
  apply (sum_le_sum (fun p _ => step p)).trans
  rw [← Fintype.prod_sum (κ := fun _ : I => P) w]
  have card : (Fintype.card (I → P) : ℝ) = ∏ _ : I, (Fintype.card P : ℝ) := by
    simp [Fintype.card_fun]
  rw [card]
  exact prod_le_prod (fun i _ => sum_nonneg fun u _ => nw i u) (fun i _ => one i)

/-- The scalar coefficients x already include the denominator multiplier.
The selected scaled coefficient is an integer with absolute value at least one. -/
theorem price [Nonempty P] (L : ℝ) (hL : 1 ≤ L) (d : ℕ)
    (x : J → ℝ) (a b : J → I → P → ℝ) (pick : (I → P) → Finset I)
    (large : ∀ p, d ≤ (pick p).card)
    (one : ∀ j i, ∑ u, cost L (a j i u) (b j i u) ≤ (Fintype.card P : ℝ))
    (unit : ∀ p, 1 ≤ |∑ j, x j * coeff (a j) (b j) p (pick p)|) :
    L^d ≤ ∑ j, |x j| := by
  let z := fun j p => coeff (a j) (b j) p (pick p)
  have bound (p : I → P) : 1 ≤ ∑ j, |x j| * |z j p| := by
    simp_rw [← abs_mul]
    exact (unit p).trans (abs_sum_le_sum_abs _ _)
  have total := sum_le_sum (s := univ) fun p _ => bound p
  rw [sum_const, card_univ, nsmul_eq_mul, mul_one, sum_comm] at total
  simp_rw [← mul_sum] at total
  have lp : 0 ≤ L := le_trans zero_le_one hL
  apply le_of_mul_le_mul_right _ (show 0 < (Fintype.card (I → P) : ℝ) by
    exact_mod_cast Fintype.card_pos)
  apply (mul_le_mul_of_nonneg_left total (pow_nonneg lp d)).trans
  rw [mul_sum, sum_mul]
  refine sum_le_sum fun j _ => ?_
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left
    (budget L hL d (a j) (b j) pick large (one j)) (abs_nonneg _)

#print axioms budget
#print axioms price
end GridProjection
