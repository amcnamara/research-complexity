import Mathlib.LinearAlgebra.Lagrange
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Finite version of the last grid step. Interpolate at four times the
squares. The product bound is the square-node factorial estimate. -/
namespace SquareGrid
open Polynomial Finset

noncomputable section

def fac (n : ℕ) : ℝ := ∏ i ∈ range n, ((i : ℝ) + 1)

lemma facPos (n : ℕ) : 0 < fac n := prod_pos fun _ _ => by positivity

lemma facAdd (n m : ℕ) :
    fac (n+m) = fac n * ∏ i ∈ range m, ((n:ℝ) + i + 1) := by
  simp [fac, prod_range_add]

lemma ratio (d j : ℕ) (h : j ≤ d) :
    fac d ^ 2 ≤ fac (d-j) * fac (d+j) := by
  have h1 : fac d = fac (d-j) * ∏ i ∈ range j, (((d-j:ℕ):ℝ) + i + 1) := by
    simpa [Nat.sub_add_cancel h] using facAdd (d-j) j
  have h2 : fac d ≤ fac (d-j) * ∏ i ∈ range j, ((d:ℝ) + i + 1) := by
    rw [h1]
    refine mul_le_mul_of_nonneg_left (prod_le_prod (fun i _ => by positivity) ?_)
      (facPos _).le
    intro i _
    gcongr
    exact Nat.sub_le d j
  rw [facAdd d j, sq, ← mul_assoc, mul_comm (fac (d-j)), mul_assoc]
  exact mul_le_mul_of_nonneg_left h2 (facPos _).le

def gap (j i : ℕ) : ℝ := if j = i then 1 else |(j:ℝ) - i|

lemma gaps (d j : ℕ) (h : j ≤ d) :
    ∏ i ∈ range (d+1), gap j i = fac j * fac (d-j) := by
  have h1 : ∏ i ∈ range j, gap j i = fac j := by
    rw [fac, ← prod_range_reflect (fun i => (i:ℝ)+1) j]
    refine prod_congr rfl ?_
    intro i hi
    have hij := mem_range.mp hi
    have h' : (i:ℝ) < j := by exact_mod_cast hij
    rw [gap, if_neg hij.ne', abs_of_pos (sub_pos.mpr h'),
        Nat.cast_sub (by omega), Nat.cast_sub (by omega), Nat.cast_one]
    ring
  conv_lhs => rw [show d+1 = j + (d-j+1) by omega, prod_range_add]
  rw [h1, prod_range_succ', Nat.add_zero, show gap j j = 1 by simp [gap], mul_one]
  congr 1
  refine prod_congr rfl ?_
  intro i _
  rw [gap, if_neg (by omega)]
  push_cast
  rw [abs_of_neg (by linarith)]
  ring

lemma plus (d j : ℕ) :
    fac j * (∏ i ∈ range (d+1), ((j:ℝ) + i)) = j * fac (d+j) := by
  rw [prod_range_succ', add_comm d j, facAdd j d]
  simp only [Nat.cast_add, Nat.cast_zero, Nat.cast_one, add_zero, ← add_assoc]
  ring

def node (i : ℕ) : ℝ := 4*(i:ℝ)^2
def num (i : ℕ) : ℝ := if i = 0 then 1/4 else (i:ℝ)^2
def weight (j i : ℕ) : ℝ := num i / (gap j i * ((j:ℝ) + i))

lemma weights (d j : ℕ) (h : j ≤ d) :
    ∏ i ∈ range (d+1), weight j i =
       (fac d ^ 2 / 4) / ((j:ℝ) * fac (d-j) * fac (d+j)) := by
  have hu : ∏ i ∈ range (d+1), num i = fac d ^ 2 / 4 := by
    rw [prod_range_succ']
    simp only [num, Nat.succ_ne_zero, if_false, if_true, Nat.cast_add, Nat.cast_one,
               prod_pow, fac]
    ring
  simp only [weight, prod_div_distrib, prod_mul_distrib, hu, gaps d j h]
  rw [mul_comm (fac j), mul_assoc, plus]
  ring

lemma single (j i : ℕ) (hne : i ≠ j) :
    |eval 1 (Lagrange.basisDivisor (node j) (node i))| ≤ weight j i := by
  have h : |1 - node i| ≤ 4*num i := by
    rcases Nat.eq_zero_or_pos i with rfl | hi
    · norm_num [num, node]
    have h' : 1 ≤ (i:ℝ) := by exact_mod_cast hi
    rw [node, num, if_neg hi.ne', abs_of_nonpos (by nlinarith)]
    linarith
  have hd : |node j - node i| = 4 * (gap j i * ((j:ℝ)+i)) := by
    rw [gap, if_neg hne.symm, node, node,
      show 4*(j:ℝ)^2-4*(i:ℝ)^2 = 4*((j:ℝ)-i)*((j:ℝ)+i) by ring,
      abs_mul, abs_mul, abs_of_nonneg (show (0:ℝ) ≤ 4 by norm_num),
      abs_of_nonneg (show (0:ℝ) ≤ (j:ℝ)+i by positivity), mul_assoc]
  rw [Lagrange.basisDivisor, eval_mul, eval_C, eval_sub, eval_X, eval_C,
      mul_comm, ← div_eq_mul_inv, abs_div, weight]
  calc
    _ ≤ 4*num i / |node j - node i| := div_le_div_of_nonneg_right h (abs_nonneg _)
    _ = _ := by rw [hd, mul_div_mul_left _ _ (show (4:ℝ) ≠ 0 by norm_num)]

lemma coefficient (d j : ℕ) (hj : 0 < j) (h : j ≤ d) :
    |eval 1 (Lagrange.basis (range (d+1)) node j)| ≤ 1/(2*(j:ℝ)^2) := by
  have hp : 0 < (j:ℝ) := by exact_mod_cast hj
  have diag : weight j j = (j:ℝ)/2 := by
    simp only [weight, gap, num, if_neg hj.ne', if_true, one_mul]
    field_simp
    ring
  rw [Lagrange.basis, eval_prod, abs_prod]
  refine le_trans (prod_le_prod (fun i _ => abs_nonneg _)
    (fun i hi => single j i (mem_erase.mp hi).1)) ?_
  apply le_of_mul_le_mul_left _ (show 0 < weight j j by rw [diag]; positivity)
  rw [mul_prod_erase _ _ (mem_range.mpr (Nat.lt_succ_of_le h)), weights d j h, diag]
  have p := facPos (d-j)
  have q := facPos (d+j)
  calc
    _ ≤ (fac (d-j) * fac (d+j) / 4) / ((j:ℝ) * fac (d-j) * fac (d+j)) := by
      gcongr
      exact ratio d j h
    _ = _ := by field_simp ; ring

lemma series (d : ℕ) :
    (∑ i ∈ range d, 1/(2*((↑(i+1):ℝ))^2)) ≤ 1-1/((d:ℝ)+1) := by
  induction d with
  | zero => simp
  | succ d ih =>
    rw [sum_range_succ, Nat.cast_succ]
    apply le_trans (add_le_add_right ih _)
    have hd : 0 ≤ (d:ℝ) := by positivity
    field_simp
    apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
    nlinarith [sq_nonneg (d:ℝ)]

theorem impossible {r d : ℕ} (hr : 2*d < r) :
    ¬ ∃ q : ℝ[X], q.natDegree ≤ d ∧ q.eval 0 = 0 ∧ q.eval 1 = 1 ∧
      ∀ k : ℕ, k ≤ r*r → 0 ≤ q.eval (k:ℝ) ∧ q.eval (k:ℝ) ≤ 1 := by
  rintro ⟨q, hd, h0, h1, grid⟩
  have hi : Set.InjOn node ↑(range (d+1)) := by
    intro i _ j _ h
    unfold node at h
    have he : (i:ℝ) = j := by
      have hi : 0 ≤ (i:ℝ) := by positivity
      have hj : 0 ≤ (j:ℝ) := by positivity
      nlinarith
    exact_mod_cast he
  have hh : q.degree < ↑(range (d+1)).card := by
    rw [card_range]
    exact lt_of_le_of_lt degree_le_natDegree (by exact_mod_cast Nat.lt_succ_of_le hd)
  have eq := congrArg (eval (1:ℝ)) (Lagrange.eq_interpolate hi hh)
  rw [h1, Lagrange.interpolate_apply, eval_finset_sum, sum_range_succ'] at eq
  have at0 : node 0 = 0 := by simp [node]
  simp only [eval_mul, eval_C, at0, h0, zero_mul, add_zero] at eq
  have bound : (1:ℝ) ≤ ∑ i ∈ range d, 1/(2*((↑(i+1):ℝ))^2) := by
    calc
      (1:ℝ) = _ := eq
      _ ≤ _ := by
        apply sum_le_sum
        intro i hi'
        have ile : i+1 ≤ d := mem_range.mp hi'
        have le : 4*(i+1)^2 ≤ r*r := by
          have hj : 2*(i+1) ≤ r := by omega
          nlinarith
        have H := grid _ le
        have hx : node (i+1) = ((4*(i+1)^2:ℕ):ℝ) := by
          unfold node
          push_cast
          rfl
        rw [← hx] at H
        apply le_trans (le_abs_self _)
        rw [abs_mul, abs_of_nonneg H.1]
        exact le_trans (mul_le_of_le_one_left (abs_nonneg _) H.2)
          (coefficient d (i+1) (by omega) ile)
  have hfin := bound.trans (series d)
  exact (not_lt_of_ge hfin) (sub_lt_self _ (by positivity))

#print axioms impossible

end
end SquareGrid
