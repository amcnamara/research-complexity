import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

namespace CriticalProfile

open Finset Real

variable {n : ℕ}

abbrev Cube (n : ℕ) := Fin n → Bool

def entry (t : ℝ) (x y : Bool) := if x = y then (1 : ℝ) else t

def sign (s y : Bool) : ℝ := if s && y then -1 else 1

def matrix (t : ℝ) (x y : Cube n) := ∏ i, entry t (x i) (y i)

def chi (s y : Cube n) := ∏ i, sign (s i) (y i)

def freq (s : Cube n) (b : Bool) := (univ.filter fun i => s i = b).card

def diff (x y : Cube n) := (univ.filter fun i => x i ≠ y i).card

theorem distance (t : ℝ) (x y : Cube n) :
    matrix t x y = t ^ diff x y := by
  rw [matrix, diff, ← prod_const, prod_filter]
  refine prod_congr rfl fun i _ => ?_
  by_cases h : x i = y i <;> simp [entry, h]

theorem one (t : ℝ) (s x : Bool) :
    (∑ y : Bool, entry t x y * sign s y) =
      (if s then 1-t else 1+t) * sign s x := by
  cases x <;> cases s <;> simp [Fintype.sum_bool, entry, sign] <;> ring

theorem eigen (t : ℝ) (s x : Cube n) :
    (∑ y, matrix t x y * chi s y) =
      ((1+t)^freq s false * (1-t)^freq s true) * chi s x := by
  let f := fun (i : Fin n) (b : Bool) => entry t (x i) b * sign (s i) b
  calc
    _ = ∑ y : Cube n, ∏ i, f i (y i) := by simp only [matrix, chi, f, prod_mul_distrib]
    _ = ∏ i, ∑ y, f i y := (Fintype.prod_sum (κ := fun _ : Fin n => Bool) f).symm
    _ = (∏ i, if s i then 1-t else 1+t) * chi s x := by
      simp only [f, one, prod_mul_distrib, chi]
    _ = _ := by
      congr 1
      rw [freq, freq, ← prod_const, ← prod_const, prod_filter, prod_filter, ← prod_mul_distrib]
      refine prod_congr rfl fun i _ => ?_
      cases s i <;> simp

theorem count (s : Cube n) : freq s false + freq s true = n := by
  rw [freq, freq, card_filter, card_filter, ← sum_add_distrib]
  calc
    _ = ∑ _ : Fin n, (1 : ℕ) := by
      refine sum_congr rfl fun i _ => ?_
      cases s i <;> simp
    _ = _ := by simp

theorem decay (t : ℝ) (p j : ℕ) (ht : 0 < t) (ht' : t ≤ 1/2)
    (cut : (p : ℝ) - j ≤ ((p : ℝ) + j)*t/8) :
    (1+t)^p * (1-t)^j ≤ exp (-((p : ℝ)+j)*t^2/4) := by
  have hp : 0 < 1+t := by linarith
  have hm : 0 < 1-t := by linarith
  have hq : 0 < (1+t)/(1-t) := div_pos hp hm
  have lo : 0 ≤ log ((1+t)/(1-t)) :=
    log_nonneg ((le_div_iff₀ hm).mpr (by linarith))
  have hi : log ((1+t)/(1-t)) ≤ 4*t := by
    refine (log_le_sub_one_of_pos hq).trans ?_
    rw [sub_le_iff_le_add, div_le_iff₀ hm]
    nlinarith
  have sum : log (1+t) + log (1-t) ≤ -t^2 := by
    rw [← log_mul hp.ne' hm.ne']
    exact (log_le_sub_one_of_pos (mul_pos hp hm)).trans (by linarith)
  have bound : ((p : ℝ)-j) * log ((1+t)/(1-t)) ≤ ((p : ℝ)+j)*t/8 * (4*t) :=
    (mul_le_mul_of_nonneg_right cut lo).trans
      (mul_le_mul_of_nonneg_left hi (by positivity))
  rw [log_div hp.ne' hm.ne'] at bound
  have add := mul_le_mul_of_nonneg_left sum (by positivity : (0 : ℝ) ≤ (p : ℝ)+j)
  rw [← Real.log_le_log_iff (by positivity) (by positivity), Real.log_exp,
    log_mul (by positivity) (by positivity), log_pow, log_pow]
  linarith

/- P projects onto high characters. The hypothesis Pg = g
   is used directly. No assumption on the mass of F is needed here. -/
theorem subtract {X : Type} [Fintype X] (M F g : X → ℝ) (P : X → X → ℝ)
    (hg : ∀ x, ∑ y, P x y * g y = g x) :
    (∑ y, (M y - F y)*g y) =
      ∑ y, ((∑ x, M x * P x y) - F y)*g y := by
  simp only [sub_mul, sum_sub_distrib]
  congr 1
  simp only [sum_mul, mul_assoc]
  rw [sum_comm (s := univ) (t := univ)]
  simp only [← mul_sum, hg]

theorem squared {X : Type} [Fintype X] (A F : X → ℝ) (v : ℝ)
    (ha : ∑ y, (A y)^2 ≤ v^2) (hf : ∑ y, (F y)^2 ≤ v^2) :
    ∑ y, (A y - F y)^2 ≤ (2*v)^2 := by
  calc
    _ ≤ ∑ y, (2*(A y)^2 + 2*(F y)^2) := by
      exact sum_le_sum fun y _ => by nlinarith [sq_nonneg (A y + F y)]
    _ ≤ _ := by
      rw [sum_add_distrib, ← mul_sum, ← mul_sum]
      linarith

#print axioms distance
#print axioms one
#print axioms eigen
#print axioms count
#print axioms decay
#print axioms subtract
#print axioms squared
end CriticalProfile
