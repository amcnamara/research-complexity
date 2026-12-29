import Mathlib.Data.Nat.Choose.Lucas
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! An integer obstruction after pinning, with explicit incidence hypotheses.
    No reduction of the real coefficients modulo two is used. -/

namespace FaceMass
open Finset

theorem binomial (k t : ℕ) (ht : t ≤ 2^k) :
    (2^k - 1 + t).choose t % 2 = if t = 0 ∨ t = 2^k then 1 else 0 := by
  induction k generalizing t with
  | zero =>
    have : t = 0 ∨ t = 1 := by simp at ht; omega
    rcases this with rfl | rfl <;> decide
  | succ k ih =>
    rw [pow_succ] at ht ⊢
    have hp : 0 < 2^k := Nat.two_pow_pos k
    have e := Choose.choose_modEq_choose_mod_mul_choose_div_nat
      (n := 2^k * 2 - 1 + t) (k := t) (p := 2)
    unfold Nat.ModEq at e
    rw [e]
    by_cases he : t % 2 = 0
    · rw [he, Nat.choose_zero_right, one_mul,
        show (2^k * 2 - 1 + t) / 2 = 2^k - 1 + t / 2 by omega,
        ih (t / 2) (by omega)]
      split_ifs <;> omega
    · rw [show t % 2 = 1 by omega,
        show (2^k * 2 - 1 + t) % 2 = 0 by omega,
        if_neg (by omega : ¬ (t = 0 ∨ t = 2^k * 2))]
      simp

theorem incidence (k s : ℕ) (hs : 0 < s) (hl : s < 2^k) :
    ((Nat.choose (2 * 2^k - 1 - s) (2^k - s) : ℕ) : ZMod 2) = 0 := by
  have a := binomial k (2^k - s) (by omega)
  rw [if_neg (by omega), show 2^k - 1 + (2^k - s) = 2 * 2^k - 1 - s by omega] at a
  rw [← ZMod.natCast_mod _ 2, a, Nat.cast_zero]

theorem redCount (k r : ℕ) (hr : 0 < r) :
    ((Nat.choose (2 * 2^k - 1) (2^k) * (2^r - 1)^(2^k-1) : ℕ) : ZMod 2) = 1 := by
  have a := binomial k (2^k) le_rfl
  rw [if_pos (Or.inr rfl), show 2^k - 1 + 2^k = 2 * 2^k - 1 by
    have := Nat.two_pow_pos k; omega] at a
  have b : (2^r - 1) % 2 = 1 := by
    obtain ⟨r, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (Nat.ne_of_gt hr)
    rw [pow_succ]
    have := Nat.two_pow_pos r
    omega
  have cast (n : ℕ) (hn : n % 2 = 1) : (n : ZMod 2) = 1 := by
    rw [← ZMod.natCast_mod n 2, hn, Nat.cast_one]
  rw [Nat.cast_mul, Nat.cast_pow, cast _ a, cast _ b, one_pow, one_mul]

variable {X I : Type} [Fintype X] [Fintype I]

theorem nonzeroFace (k r : ℕ) (hr : 0 < r)
    (s : X → ℕ) (f : X → ℤ) (signs : I → X → ℤ)
    (blue : ∀ x, s x = 0 → f x = 0)
    (red : ∀ x, s x = 2^k → f x = 1)
    (count : ∑ x, (if s x = 2^k then 1 else 0 : ℕ) =
      Nat.choose (2 * 2^k - 1) (2^k) * (2^r - 1)^(2^k-1))
    (cover : ∀ x, ∑ i, (signs i x : ZMod 2) = if s x ≤ 2^k then
      (Nat.choose (2 * 2^k - 1 - s x) (2^k - s x) : ZMod 2) else 0) :
    ∃ i, ∑ x, signs i x * f x ≠ 0 := by
  have main : ∑ i, ((∑ x, signs i x * f x : ℤ) : ZMod 2) = 1 := by
    simp only [Int.cast_sum, Int.cast_mul]
    rw [sum_comm, ← redCount k r hr, ← count, Nat.cast_sum]
    refine sum_congr rfl ?_
    intro x _
    rw [← sum_mul, cover]
    by_cases he : s x = 2^k
    · simp [he, red x he]
    rw [if_neg he, Nat.cast_zero]
    by_cases hz : s x = 0
    · simp [blue x hz]
    split
    · rw [incidence k (s x) (by omega) (by omega), zero_mul]
    · rw [zero_mul]
  by_contra! h
  simp [h] at main

#print axioms binomial
#print axioms redCount
#print axioms nonzeroFace

/-- The test in each restriction may depend on all mixed outputs. The budget
    applies separately to each atom, after this choice of faces. -/
theorem price {R J : Type} [Fintype R] [Fintype J] [Nonempty R]
    (a : J → ℝ) (d : R → ℤ) (p : R → J → ℝ) (L T : ℝ) (hL : 0 ≤ L)
    (nonzero : ∀ i, d i ≠ 0)
    (pairing : ∀ i, (d i : ℝ) = ∑ j, a j * p i j)
    (budget : ∀ j, L * ∑ i, |p i j| ≤ (Fintype.card R : ℝ) * T) :
    L ≤ T * ∑ j, |a j| := by
  have unit (i : R) : (1 : ℝ) ≤ ∑ j, |a j| * |p i j| := by
    have z : (1 : ℤ) ≤ |d i| := by
      have := nonzero i
      rw [le_abs]
      omega
    have h : (1 : ℝ) ≤ |(d i : ℝ)| := by exact_mod_cast z
    rw [pairing] at h
    simp_rw [← abs_mul]
    exact h.trans (abs_sum_le_sum_abs _ _)
  have total : (Fintype.card R : ℝ) ≤ ∑ j, |a j| * ∑ i, |p i j| := by
    have h := sum_le_sum (s := univ) (fun i _ => unit i)
    rw [sum_const, card_univ, nsmul_eq_mul, mul_one, sum_comm] at h
    simp_rw [mul_sum]
    exact h
  apply le_of_mul_le_mul_left _ (show 0 < (Fintype.card R : ℝ) by
    exact_mod_cast Fintype.card_pos)
  calc
    _ = L * (Fintype.card R : ℝ) := mul_comm _ _
    _ ≤ L * (∑ j, |a j| * ∑ i, |p i j|) := mul_le_mul_of_nonneg_left total hL
    _ = ∑ j, |a j| * (L * ∑ i, |p i j|) := by
      rw [mul_sum]
      exact sum_congr rfl (fun j _ => by ring)
    _ ≤ ∑ j, |a j| * ((Fintype.card R : ℝ) * T) := by
      exact sum_le_sum (fun j _ => mul_le_mul_of_nonneg_left (budget j) (abs_nonneg _))
    _ = _ := by rw [← sum_mul]; ring

#print axioms price

end FaceMass
