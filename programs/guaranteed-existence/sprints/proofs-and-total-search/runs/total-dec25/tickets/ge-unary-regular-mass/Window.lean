import Mathlib.Algebra.Polynomial.Coeff
import Mathlib.Data.Nat.Choose.Central
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace SignedWindow
open Polynomial Finset

-- Appending one factor 1 ± X^d costs at most two on the coefficient maximum.
theorem shifted {p : ℝ[X]} {z : ℝ} (good : ∀ i, |p.coeff i| ≤ z) (d j : ℕ) :
    |(X^d * p).coeff j| ≤ z := by
  rw [coeff_X_pow_mul']
  split
  · exact good _
  · exact le_trans (by simp) ((abs_nonneg _).trans (good 0))

theorem oneSide (a j : ℕ) :
    |((1+X : ℝ[X])^a).coeff j| ≤ 2^a ∧ |((1-X : ℝ[X])^a).coeff j| ≤ 2^a := by
  induction a generalizing j with
  | zero => simp [coeff_one]; split <;> norm_num
  | succ a ih =>
    rw [pow_succ', pow_succ' (1-X : ℝ[X]), pow_succ (2:ℝ), add_mul, sub_mul,
        one_mul, one_mul, coeff_add, coeff_sub]
    constructor
    · apply le_trans (abs_add_le _ _)
      have b := shifted (fun i => (ih i).1) 1 j
      rw [pow_one] at b
      linarith [(ih j).1]
    · apply le_trans (abs_sub _ _)
      have b := shifted (fun i => (ih i).2) 1 j
      rw [pow_one] at b
      linarith [(ih j).2]

-- Pair opposite signs before bounding any individual coefficient.
theorem mixed (a b j : ℕ) :
    |((1+X : ℝ[X])^a * (1-X)^b).coeff j| ≤ (2:ℝ)^(max a b) := by
  induction a generalizing b j with
  | zero => simpa using (oneSide b j).2
  | succ a ih =>
    cases b with
    | zero => simpa using (oneSide (a+1) j).1
    | succ b =>
      have h := shifted (fun i => ih b i) 2 j
      have pol : (1+X : ℝ[X])^(a+1) * (1-X)^(b+1) =
          (1+X)^a * (1-X)^b - X^2*((1+X)^a * (1-X)^b) := by ring
      rw [pol, coeff_sub, show max (a+1) (b+1) = max a b + 1 by omega, pow_succ (2:ℝ)]
      apply le_trans (abs_sub _ _)
      linarith [ih b j]

theorem middle (n : ℕ) : 2^(2*n) ≤ (2*n+1) * Nat.centralBinom n := by
  rw [← Nat.sum_range_choose]
  calc
    _ ≤ ∑ _i ∈ range (2*n+1), Nat.centralBinom n :=
      sum_le_sum (fun i _ => Nat.choose_le_centralBinom i n)
    _ = _ := by simp

theorem half (a b n : ℕ) (sum : a + b = 2*n) :
    |((1+X : ℝ[X])^a * (1-X)^b).coeff n| / Nat.centralBinom n ≤
      ((2*n+1:ℕ):ℝ) / 2^(min a b) := by
  have num : (2:ℝ)^(2*n) ≤ ((2*n+1:ℕ):ℝ) * Nat.centralBinom n := by exact_mod_cast middle n
  have den : (0:ℝ) < Nat.centralBinom n := by exact_mod_cast Nat.centralBinom_pos n
  rw [div_le_div_iff₀ den (by positivity)]
  refine le_trans (mul_le_mul_of_nonneg_right (mixed a b n) (by positivity)) ?_
  rw [← pow_add, show max a b + min a b = 2*n by omega]
  exact num

-- Both tails are included in the same estimate. No central-window hypothesis.
theorem layers (t : ℕ) (b : ℝ) :
    (∑ j ∈ range (t+1), b^(2*min j (t-j)) * (t.choose j : ℝ)) ≤ 2*(1+b^2)^t := by
  calc
    _ ≤ ∑ j ∈ range (t+1), ((b^2)^j * 1^(t-j) * (t.choose j : ℝ) +
        1^j * (b^2)^(t-j) * (t.choose j : ℝ)) := by
      apply sum_le_sum
      intro j _
      rw [pow_mul, one_pow, one_pow, mul_one, one_mul]
      rcases le_total j (t-j) with h|h
      · rw [min_eq_left h]
        exact le_add_of_nonneg_right (by positivity)
      · rw [min_eq_right h]
        exact le_add_of_nonneg_left (by positivity)
    _ = _ := by rw [sum_add_distrib, ← add_pow, ← add_pow, add_comm (b^2), two_mul]

-- Evaluate the moment of 2^{-number of hits} on the independent subset.
theorem independentBits {V : Type*} (s : Finset V) (p : V → ℝ)
    (h : ∀ i ∈ s, 1/4 ≤ p i ∧ p i ≤ 3/4) :
    (∏ i ∈ s, (1 - p i + p i/2)) ≤ (7/8:ℝ)^s.card := by
  rw [← prod_const]
  refine prod_le_prod ?_ ?_
  · intro i hi
    linarith [(h i hi).2]
  · intro i hi
    linarith [(h i hi).1]

#print axioms mixed
#print axioms middle
#print axioms half
#print axioms layers
#print axioms independentBits
end SignedWindow
