import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Partial verification of the comparison and residual estimates in price.md.
The input slacks and charges are normalized by the price scale. -/

namespace FixedColumns
open Finset

/-- Fourth moment of u+χv for the centered unit variance Bernoulli(1/3)
coordinate χ. Its third moment c has square 1/2. -/
theorem moment (u v c : ℝ) (hc : c^2 = 1/2) :
    u^4 + 6*u^2*v^2 + 4*c*u*v^3 + (3/2)*v^4 ≤ (u^2 + 4*v^2)^2 := by
  linarith only [sq_nonneg (u*v - 2*c*v^2), sq_nonneg (u*v),
    sq_nonneg (v^2), congrArg (fun t => t*v^4) hc]

/-- Consider any collection of distinct comparisons whose fixed orientation
selects the low endpoint. The simultaneous move changing just these comparisons
is admissible. The high and low readings are on the unscaled directions. -/
theorem reversals {ι : Type*} (F : Finset ι)
    (hi lo mass scale : ι → ℝ) (charge δ : ℝ)
    (positive : 0 ≤ δ)
    (readings : ∀ i ∈ F, δ ≤ hi i ∧ lo i ≤ δ/2)
    (oriented : ∀ i ∈ F, 1/2 ≤ mass i)
    (size : ∀ i ∈ F, 1 ≤ scale i)
    (move : ∑ i ∈ F, scale i * mass i * (hi i - lo i) ≤ charge) :
    (F.card : ℝ) * (δ/4) ≤ charge := by
  have bound (i) (m : i ∈ F) : δ/4 ≤ scale i * mass i * (hi i - lo i) := by
    have h := oriented i m
    have p := size i m
    obtain ⟨hh,hl⟩ := readings i m
    have q : 1/2 ≤ scale i * mass i := by nlinarith
    have r := mul_le_mul_of_nonneg_right q (show 0 ≤ hi i - lo i by linarith)
    linarith
  have e := sum_le_sum bound
  rw [sum_const, nsmul_eq_mul] at e
  exact e.trans move

/-- Every nine active indices contain a strong pair. The two sums are over
the singleton decrements and the mixed coefficients of that nine-set. -/
theorem strongPair (u : Fin 9 → ℝ) (v : Fin 36 → ℝ)
    (active : ∀ i, 1/8 ≤ u i)
    (support : 0 ≤ 1 - ∑ i, u i + ∑ j, v j) :
    ∃ j, 1/400 ≤ v j := by
  by_contra! h
  have a := sum_le_sum (s := univ) (fun i _ => active i)
  have b := sum_le_sum (s := univ) (fun j _ => (h j).le)
  simp only [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, Nat.cast_ofNat] at a b
  linarith only [a,b,support]

/-- A fresh dual can split the price over all copies. For each copy,
d and h are disjoint and single-hit averages of the quadratic part and
a is the available comparison charge at the empty column. The residual
averages m and r come from arbitrary nonnegative products. -/
theorem residual {ι : Type*} [Fintype ι] (d h a : ι → ℝ)
    (m r shift : ℝ)
    (disjoint : m + ∑ i, d i = 1 + shift)
    (hit : r + ∑ i, h i = shift)
    (cap : shift ≤ 1) (hr : 0 ≤ r) (hd : ∀ i, 0 ≤ d i)
    (total : ∑ i, a i ≤ 2)
    (ordinary : ∀ i, d i - h i ≤ (2/5)*d i + a i/100) :
    3/10 ≤ m ∧ (49/100)*m ≤ m-r := by
  have e := sum_le_sum (s := univ) (fun i _ => ordinary i)
  simp only [sum_sub_distrib, sum_add_distrib, div_eq_mul_inv, ← mul_sum, ← sum_mul] at e
  have nonneg := sum_nonneg (s := univ) fun i _ => hd i
  constructor <;> linarith

#print axioms moment
#print axioms reversals
#print axioms strongPair
#print axioms residual
end FixedColumns
