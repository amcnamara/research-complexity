import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedFibers
open Finset Real

variable {ι : Type*} [DecidableEq ι]

/-- Entropy estimate for (17). The law is on supports in a row basis.
The cap follows from affine dimension and cube pivot coordinates. -/
theorem sparse (s : Finset ι) (p : Finset ι → ℝ) (a ρ : ℝ)
    (ha : 0 < a) (ha' : a ≤ 1 / 2)
    (hp : ∀ t ∈ s.powerset, 0 ≤ p t)
    (mass : ∑ t ∈ s.powerset, p t = 1)
    (mean : ∑ t ∈ s.powerset, p t * t.card ≤ s.card * a)
    (cap : ∀ t ∈ s.powerset, p t ≤ exp ((t.card - ρ) * log 2)) :
    ρ * log 2 ≤ s.card * a * (log 2 + 1 - log a) := by
  have hb : 0 < 1 - a := by linarith
  let u := log a - log (1-a) - log 2
  let v := ρ * log 2 + s.card * log (1-a)
  have hu : u ≤ 0 := by
    have h1 := Real.log_le_log ha (show a ≤ 1 - a by linarith)
    have h2 := Real.log_nonneg (show (1 : ℝ) ≤ 2 by norm_num)
    unfold u
    linarith
  have bound : (s.card : ℝ) * a * u + v + 1 ≤ 1 := by
    calc
      _ ≤ (∑ t ∈ s.powerset, p t * t.card) * u + v + 1 :=
        add_le_add_right (add_le_add_right (mul_le_mul_of_nonpos_right mean hu) _) _
      _ = ∑ t ∈ s.powerset, p t * (t.card * u + v + 1) := by
        simp_rw [mul_add, mul_one, ← mul_assoc, sum_add_distrib, ← sum_mul, mass, one_mul]
      _ ≤ ∑ t ∈ s.powerset, (∏ _i ∈ t, a) * ∏ _i ∈ s \ t, (1 - a) := by
        refine sum_le_sum fun t ht => ?_
        calc
          _ ≤ p t * exp (t.card * u + v) :=
            mul_le_mul_of_nonneg_left (add_one_le_exp _) (hp t ht)
          _ ≤ exp ((t.card - ρ) * log 2) * exp (t.card * u + v) :=
            mul_le_mul_of_nonneg_right (cap t ht) (exp_pos _).le
          _ = _ := by
            rw [prod_const, prod_const, ← exp_add]
            have he : (↑(s \ t).card : ℝ) = s.card - (t.card : ℝ) := by
              rw [card_sdiff (mem_powerset.mp ht),
                Nat.cast_sub (card_le_card (mem_powerset.mp ht))]
            rw [show (↑t.card - ρ) * log 2 + (↑t.card * u + v) =
                    ↑t.card * log a + ↑(s \ t).card * log (1-a) by
                  rw [he]; unfold u v; ring,
                exp_add, exp_nat_mul, exp_nat_mul, exp_log ha, exp_log hb]
      _ = 1 := by
        rw [← prod_add (fun _ : ι => a) (fun _ => 1-a)]
        apply prod_eq_one
        intro i _
        ring
  have aux : -(1-a) * log (1-a) ≤ a := by
    have e := Real.add_one_le_exp (-log (1-a))
    rw [exp_neg, exp_log hb, ← one_div] at e
    linarith [(le_div_iff₀ hb).mp e]
  unfold u v at bound
  linarith [mul_le_mul_of_nonneg_left aux (Nat.cast_nonneg s.card : (0:ℝ) ≤ s.card)]

/-- A slot with left support density x has small expected missed
incidence after taking k independent full left fibers. -/
theorem missed (k : ℕ) (x : ℝ) (hx : 0 ≤ x) (hx' : x ≤ 1) :
    k * x * (1-x)^k ≤ 1 := by
  have e : 1-x ≤ exp (-x) := by linarith [add_one_le_exp (-x)]
  calc
    _ ≤ k * x * (exp (-x))^k := mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ (sub_nonneg.mpr hx') e _) (mul_nonneg (Nat.cast_nonneg _) hx)
    _ ≤ 1 := by
      rw [← exp_nat_mul, mul_neg, exp_neg, ← div_eq_mul_inv]
      exact (div_le_iff₀ (exp_pos _)).mpr (by linarith [add_one_le_exp ((k : ℝ) * x)])

#print axioms MixedFibers.sparse
#print axioms MixedFibers.missed
end MixedFibers
