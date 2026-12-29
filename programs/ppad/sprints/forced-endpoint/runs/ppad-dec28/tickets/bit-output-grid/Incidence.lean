import Mathlib.Data.Nat.Choose.Lucas
import Mathlib.Algebra.Prime.Lemmas
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! Scale values by 2^b and aggregate multilinear coefficients on the red
layer. The signed projection can have negative entries. No sign or range
assumption on the mixed layers is needed here. -/

namespace GridCount
open Finset

theorem redOdd (k : ℕ) : (2*2^k-1).choose (2^k) % 2 = 1 := by
  induction k with
  | zero => decide
  | succ k ih =>
    rw [pow_succ]
    have h := Nat.two_pow_pos k
    have e := Choose.choose_modEq_choose_mod_mul_choose_div_nat
      (n := 2*(2^k*2)-1) (k := 2^k*2) (p := 2)
    unfold Nat.ModEq at e
    rw [e, show 2^k*2 % 2 = 0 by omega, Nat.choose_zero_right, one_mul,
        show (2*(2^k*2)-1)/2 = 2*2^k-1 by omega, show 2^k*2/2 = 2^k by omega, ih]

theorem boost (b t i a : ℕ) (pos : 0 < i) (small : i < 2^t)
    (h : 2^(b+t) ∣ i*a) : 2^(b+1) ∣ a := by
  have even (w : ℕ) (hw : 2^t ∣ i*w) : 2 ∣ w := by
    cases t with
    | zero => simp at small; omega
    | succ t =>
      exact (prime_pow_succ_dvd_mul Nat.prime_two.prime hw).resolve_left
        (fun d => (not_lt_of_ge (Nat.le_of_dvd pos d)) small)
  induction b generalizing a with
  | zero => simpa using even a (by simpa using h)
  | succ b ih =>
    rw [show b+1+t = b+t+1 by omega, pow_succ] at h
    have div : 2^t ∣ i*a :=
      (dvd_mul_of_dvd_left (pow_dvd_pow 2 (show t ≤ b+t by omega)) 2).trans h
    obtain ⟨c, rfl⟩ := even a div
    rw [mul_comm 2 c, ← mul_assoc, mul_dvd_mul_iff_right (by decide : 2 ≠ (0:ℕ))] at h
    rw [pow_succ' 2 (b+1)]
    exact mul_dvd_mul_left _ (ih c h)

theorem timesIncidence (q i : ℕ) (h : i < q) :
    q ∣ i * (2*q-1-i).choose (q-i) := by
  let n := 2*q-1-i
  have e := Nat.choose_succ_right_eq n (q-1)
  rw [show q-1+1 = q by omega, show n-(q-1) = q-i by unfold n; omega] at e
  have symm : n.choose (q-i) = n.choose (q-1) :=
    Nat.choose_symm_of_eq_add (by unfold n; omega)
  change q ∣ i * n.choose (q-i)
  rw [symm, mul_comm]
  have id : n.choose (q-1) * i = n.choose (q-1) * q - n.choose q * q := by
    rw [e, ← Nat.mul_sub_left_distrib, show q-(q-i) = i by omega]
  rw [id]
  exact Nat.dvd_sub (dvd_mul_left q _) (dvd_mul_left q _)

/-- Index the coefficients only through degree q = 2^(b+t). Higher terms
vanish on the layer and are omitted before supplying the summation identity. -/
theorem forced {J : Type} [Fintype J] (b t : ℕ) (size : J → ℕ) (a : J → ℤ)
    (zero : ∀ j, size j = 0 → a j = 0)
    (layer : ∑ j, a j * ((2*2^(b+t)-1-size j).choose (2^(b+t)-size j) : ℤ) =
      (2:ℤ)^b * ((2*2^(b+t)-1).choose (2^(b+t)) : ℤ)) :
    ∃ j, 2^t ≤ size j ∧ a j ≠ 0 := by
  by_contra! bad
  have total : (2:ℤ)^(b+1) ∣
      ∑ j, a j * ((2*2^(b+t)-1-size j).choose (2^(b+t)-size j) : ℤ) := by
    refine Finset.dvd_sum fun j _ => ?_
    by_cases h : size j = 0
    · simp [zero j h]
    by_cases big : 2^t ≤ size j
    · simp [bad j big]
    have bound : size j < 2^(b+t) :=
      lt_of_lt_of_le (by omega : size j < 2^t)
        (Nat.pow_le_pow_right (by decide) (by omega))
    apply dvd_mul_of_dvd_right
    exact_mod_cast boost b t (size j) _ (by omega) (by omega) (timesIncidence _ _ bound)
  rw [layer, pow_succ, mul_dvd_mul_iff_left (by positivity : (2:ℤ)^b ≠ 0)] at total
  have even : 2 ∣ (2*2^(b+t)-1).choose (2^(b+t)) := by exact_mod_cast total
  have := Nat.mod_eq_zero_of_dvd even
  rw [redOdd] at this
  contradiction

#print axioms redOdd
#print axioms boost
#print axioms timesIncidence
#print axioms forced
end GridCount
