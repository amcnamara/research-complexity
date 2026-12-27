import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The character pairing and componentwise estimate used for (8). -/
namespace DemandErrors
open Finset

variable {R Q : Type} [Fintype R] [Fintype Q] [DecidableEq Q]

omit [Fintype Q] in
/-- A permutation reversing off-diagonal products gives orthogonality. -/
theorem orth (s : R → Q → ℝ) (sign : ∀ r a, s r a ^ 2 = 1)
    (flip : ∀ a b, a ≠ b → ∃ e : R ≃ R, ∀ r,
      s (e r) a * s (e r) b = -(s r a * s r b)) (a b : Q) :
    ∑ r, s r a * s r b = if a = b then (Fintype.card R : ℝ) else 0 := by
  by_cases eq : a = b
  · subst b
    simp [← pow_two, sign]
  rw [if_neg eq]
  obtain ⟨e, he⟩ := flip a b eq
  have h := Equiv.sum_comp e (fun r => s r a * s r b)
  simp only [he, sum_neg_distrib] at h
  linarith

theorem energy (s : R → Q → ℝ)
    (ho : ∀ a b, ∑ r, s r a * s r b = if a = b then (Fintype.card R : ℝ) else 0)
    (z : Q → ℝ) :
    ∑ r, (∑ a, z a * s r a)^2 = (Fintype.card R : ℝ) * ∑ a, z a ^ 2 := by
  calc
    _ = ∑ a, ∑ b, (z a * z b) * ∑ r, s r a * s r b := by
      simp_rw [pow_two, sum_mul, mul_sum]
      rw [sum_comm]
      refine sum_congr rfl fun a _ => ?_
      rw [sum_comm]
      exact sum_congr rfl fun b _ => sum_congr rfl fun r _ =>
        mul_mul_mul_comm (z a) (s r a) (z b) (s r b)
    _ = _ := by
      simp_rw [ho, mul_ite, mul_zero, sum_ite_eq, mem_univ, if_true]
      rw [mul_sum]
      exact sum_congr rfl fun a _ => by ring

/-- Within one output coset, z records the signed sum of the inconsistent
    products at each frequency, dominated by ν. The factor two is the sign
    reversal for odd total demand. -/
theorem component (s : R → Q → ℝ)
    (ho : ∀ a b, ∑ r, s r a * s r b = if a = b then (Fintype.card R : ℝ) else 0)
    (z ν : Q → ℝ) (major : ∀ a, |z a| ≤ ν a) :
    ∑ r, |2 * ∑ a, z a * s r a| ≤
      Fintype.card R * (2 * Real.sqrt (∑ a, ν a ^ 2)) := by
  let f r := ∑ a, z a * s r a
  have e : ∑ r, (f r)^2 = (Fintype.card R : ℝ) * ∑ a, z a ^ 2 := energy s ho z
  have cs := sum_mul_sq_le_sq_mul_sq (univ : Finset R) (fun _ => (1 : ℝ))
    (fun r => |f r|)
  simp only [one_mul, one_pow, sum_const, card_univ, nsmul_eq_mul, mul_one,
    sq_abs, e] at cs
  have le : ∑ a, z a ^ 2 ≤ ∑ a, ν a ^ 2 := by
    refine sum_le_sum fun a _ => ?_
    rw [← sq_abs (z a)]
    exact pow_le_pow_left₀ (abs_nonneg _) (major a) 2
  have cmp : (∑ r, |f r|)^2 ≤
      ((Fintype.card R : ℝ) * Real.sqrt (∑ a, ν a ^ 2))^2 := by
    apply cs.trans
    rw [mul_pow, Real.sq_sqrt (sum_nonneg fun a _ => sq_nonneg (ν a)),
      ← mul_assoc, ← pow_two]
    exact mul_le_mul_of_nonneg_left le (sq_nonneg _)
  have root : (∑ r, |f r|) ≤ (Fintype.card R : ℝ) * Real.sqrt (∑ a, ν a ^ 2) :=
    le_of_sq_le_sq cmp (mul_nonneg (Nat.cast_nonneg _) (Real.sqrt_nonneg _))
  change (∑ r, |2 * f r|) ≤ _
  simp_rw [abs_mul, abs_of_pos (show (0:ℝ) < 2 by norm_num), ← mul_sum]
  linarith

/-- Project to a finite set C of retained cosets. Each row in a coset
    shares one sign system, orthogonal within (but not across) cosets.
    The target count k may overestimate the number of retained cosets. -/
theorem projected {C : Type} [Fintype C] (k : ℕ) (hk : Fintype.card C ≤ k)
    (s : C → R → Q → ℝ)
    (ho : ∀ c a b, ∑ r, s c r a * s c r b =
      if a = b then (Fintype.card R : ℝ) else 0)
    (z : C → Q → ℝ) :
    ∑ r, (∑ c, |∑ a, z c a * s c r a|)^2 ≤
      k * (Fintype.card R * ∑ c, ∑ a, (z c a)^2) := by
  let t (r : R) (c : C) := ∑ a, z c a * s c r a
  have per (r : R) : (∑ c, |t r c|)^2 ≤ k * ∑ c, (t r c)^2 := by
    have cs := sum_mul_sq_le_sq_mul_sq (univ : Finset C) (fun _ => (1 : ℝ))
      (fun c => |t r c|)
    simp only [one_mul, one_pow, sum_const, card_univ, nsmul_eq_mul,
      mul_one, sq_abs] at cs
    exact cs.trans (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hk)
      (sum_nonneg fun c _ => sq_nonneg _))
  calc
    _ ≤ ∑ r, (k : ℝ) * ∑ c, (t r c)^2 := sum_le_sum fun r _ => per r
    _ = _ := by
      rw [← mul_sum, sum_comm]
      have en (c : C) : ∑ r, (t r c)^2 =
          (Fintype.card R : ℝ) * ∑ a, (z c a)^2 := energy (s c) (ho c) (z c)
      simp_rw [en, ← mul_sum]

#print axioms orth
#print axioms energy
#print axioms component
#print axioms projected
end DemandErrors
