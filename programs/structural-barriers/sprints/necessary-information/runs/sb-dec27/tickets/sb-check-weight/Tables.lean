import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Fix a list of tables *simultaneously* for all realizable profiles.
The measure is on the finite set of tables, with no restriction on how
it was generated. A profile may require many outputs at once. -/

noncomputable section
open scoped Classical
open Finset Real

namespace FixedTables

variable {Ω P : Type} [Fintype Ω] [Fintype P]

private theorem draws (N : ℕ) (w : Ω → ℝ) :
    (∑ t : Fin N → Ω, ∏ i, w (t i)) = (∑ x, w x)^N := by
  simpa using (Fintype.prod_sum (κ := fun _ : Fin N => Ω)
    (fun (_ : Fin N) (x : Ω) => w x)).symm

/-- Every profile has mass at least δ under one common table law.
A list of size N then works for all profiles if their number is
strictly less than exp(Nδ). -/
theorem fix_all (w : Ω → ℝ) (ok : P → Ω → Prop)
    (hw : ∀ x, 0 ≤ w x) (one : ∑ x, w x = 1)
    (δ : ℝ) (N : ℕ) (hit : ∀ p, δ ≤ ∑ x, if ok p x then w x else 0)
    (few : (Fintype.card P : ℝ) < exp (N*δ)) :
    ∃ t : Fin N → Ω, ∀ p, ∃ i, ok p (t i) := by
  let miss (p : P) (x : Ω) := if ok p x then (0 : ℝ) else w x
  have nn (p : P) (x : Ω) : 0 ≤ miss p x := by
    unfold miss
    split <;> simp [hw]
  have small (p : P) : (∑ x, miss p x) ≤ exp (-δ) := by
    have h : (∑ x, miss p x) + (∑ x, if ok p x then w x else 0) = 1 := by
      rw [← sum_add_distrib, ← one]
      refine sum_congr rfl fun x _ => ?_
      by_cases e : ok p x <;> simp [miss, e]
    linarith only [h, hit p, add_one_le_exp (-δ)]
  by_contra no
  push_neg at no
  have bad (t : Fin N → Ω) :
      (∏ i, w (t i)) ≤ ∑ p, ∏ i, miss p (t i) := by
    obtain ⟨p, hp⟩ := no t
    have eq : (∏ i, w (t i)) = ∏ i, miss p (t i) := by
      refine prod_congr rfl fun i _ => ?_
      simp [miss, hp i]
    rw [eq]
    exact single_le_sum (f := fun q => ∏ i, miss q (t i))
      (fun q _ => prod_nonneg fun i _ => nn q (t i)) (mem_univ p)
  have total : (1 : ℝ) ≤ (Fintype.card P : ℝ) * exp (-(N*δ)) := by
    calc
      (1 : ℝ) = ∑ t : Fin N → Ω, ∏ i, w (t i) := by rw [draws, one, one_pow]
      _ ≤ ∑ t : Fin N → Ω, ∑ p, ∏ i, miss p (t i) :=
        sum_le_sum fun t _ => bad t
      _ = ∑ p, (∑ x, miss p x)^N := by
        rw [sum_comm]
        exact sum_congr rfl fun p _ => draws N (miss p)
      _ ≤ ∑ _p : P, exp (-(N*δ)) := by
        refine sum_le_sum fun p _ => ?_
        rw [← mul_neg, exp_nat_mul]
        exact pow_le_pow_left₀ (sum_nonneg fun x _ => nn p x) (small p) _
      _ = _ := by simp
  rw [exp_neg, ← div_eq_mul_inv, le_div_iff₀ (exp_pos _), one_mul] at total
  exact (not_lt_of_ge total) few

/-- The estimate in bits, including the boundary case of exactly
2^(2^extra) profiles. -/
theorem bits (w : Ω → ℝ) (ok : P → Ω → Prop)
    (hw : ∀ x, 0 ≤ w x) (one : ∑ x, w x = 1)
    (loss extra : ℕ)
    (hit : ∀ p, ((2:ℝ)^loss)⁻¹ ≤ ∑ x, if ok p x then w x else 0)
    (few : Fintype.card P ≤ 2^(2^extra)) :
    ∃ t : Fin (2^(loss+extra)) → Ω, ∀ p, ∃ i, ok p (t i) := by
  refine fix_all w ok hw one _ _ hit ?_
  have h : (2:ℝ) < exp 1 := by linarith [add_one_lt_exp (one_ne_zero : (1:ℝ) ≠ 0)]
  have equal : (↑(2^(loss+extra) : ℕ) : ℝ) * ((2:ℝ)^loss)⁻¹ =
      (↑(2^extra : ℕ) : ℝ) * 1 := by
    push_cast
    rw [pow_add, mul_comm, ← mul_assoc, inv_mul_cancel₀ (by positivity), one_mul, mul_one]
  rw [equal, exp_nat_mul]
  exact lt_of_le_of_lt (by exact_mod_cast few : (Fintype.card P : ℝ) ≤ (2:ℝ)^(2^extra : ℕ))
    (pow_lt_pow_left₀ h (by norm_num) (by positivity))

/-- Ternary profiles from the pinned statement. Each of m blocks has
at most 2^K possible binary columns. This uses K < k only for the small
alphabet branch. -/
theorem profiles (w : Ω → ℝ) (ok : P → Ω → Prop)
    (hw : ∀ x, 0 ≤ w x) (one : ∑ x, w x = 1)
    {b k K m : ℕ} (hb : 1 ≤ b) (hk : 1 ≤ k) (small : K < k) (size : m ≤ k^2)
    (hit : ∀ p, ((2:ℝ)^(26*b*k))⁻¹ ≤ ∑ x, if ok p x then w x else 0)
    (few : Fintype.card P ≤ 3^(m*2^K)) :
    ∃ t : Fin (2^(31*b*k)) → Ω, ∀ p, ∃ i, ok p (t i) := by
  rw [show 31*b*k = 26*b*k + 5*b*k by ring]
  refine bits w ok hw one _ _ hit (few.trans ?_)
  calc
    3^(m*2^K) ≤ (2^2)^(m*2^K) := Nat.pow_le_pow_left (by decide) _
    _ = 2^(2*(m*2^K)) := (pow_mul _ _ _).symm
    _ ≤ 2^(2^(5*b*k)) := by
      apply Nat.pow_le_pow_right (by decide)
      have t : k^2 ≤ 2^(k+k) := by
        rw [pow_add, sq]
        exact Nat.mul_le_mul Nat.lt_two_pow_self.le Nat.lt_two_pow_self.le
      calc
        2*(m*2^K) ≤ 2^1*(2^(k+k)*2^K) :=
          Nat.mul_le_mul (by decide) (Nat.mul_le_mul (size.trans t) le_rfl)
        _ = 2^(1+(k+k+K)) := by rw [← pow_add, ← pow_add]
        _ ≤ 2^(5*b*k) := Nat.pow_le_pow_right (by decide) (by nlinarith)

/-- Smaller profiles suffice for the discrete check. A block specifies
either a maximal safe level (0 through k), or a positive required level
and a fallback label. -/
theorem certificates (w : Ω → ℝ) (ok : P → Ω → Prop)
    (hw : ∀ x, 0 ≤ w x) (one : ∑ x, w x = 1)
    {b k m : ℕ} (hb : 1 ≤ b) (hk : 1 ≤ k) (size : m ≤ k^2)
    (hit : ∀ p, ((2:ℝ)^(7*b*k))⁻¹ ≤ ∑ x, if ok p x then w x else 0)
    (few : Fintype.card P ≤ (k+1+k*2^b)^m) :
    ∃ t : Fin (2^(11*b*k)) → Ω, ∀ p, ∃ i, ok p (t i) := by
  rw [show 11*b*k = 7*b*k + 4*b*k by ring]
  refine bits w ok hw one _ _ hit (few.trans ?_)
  have v : 2 ≤ 2^b := Nat.pow_le_pow_right (n:=2) (by decide) hb
  have t : k^2 ≤ 2^(k+k) := by
    rw [pow_add, sq]
    exact Nat.mul_le_mul Nat.lt_two_pow_self.le Nat.lt_two_pow_self.le
  have s : 1+k+b ≤ 2^(k+b) := by
    have h := Nat.lt_two_pow_self (n:=k+b)
    omega
  calc
    (k+1+k*2^b)^m ≤ (2*(k*2^b))^m := Nat.pow_le_pow_left (by nlinarith) m
    _ ≤ (2^1*(2^k*2^b))^m :=
      Nat.pow_le_pow_left (Nat.mul_le_mul le_rfl (Nat.mul_le_mul Nat.lt_two_pow_self.le le_rfl)) _
    _ = 2^((1+k+b)*m) := by rw [← pow_add, ← pow_add, ← pow_mul, Nat.add_assoc]
    _ ≤ 2^(2^(4*b*k)) := by
      apply Nat.pow_le_pow_right (by decide)
      calc
        (1+k+b)*m ≤ 2^(k+b)*2^(k+k) := Nat.mul_le_mul s (size.trans t)
        _ = 2^(k+b+(k+k)) := (pow_add _ _ _).symm
        _ ≤ 2^(4*b*k) := Nat.pow_le_pow_right (by decide) (by nlinarith)

#print axioms fix_all
#print axioms bits
#print axioms profiles
#print axioms certificates

end FixedTables
