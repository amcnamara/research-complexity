import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-!
The joint bounds for subsets of positions are the probabilistic inputs.
Neither independent positions nor independent tests are assumed.
-/

namespace HammingCheck
open Finset

variable {Ω I D : Type} [Fintype Ω] [Fintype I] [Fintype D] [DecidableEq I]

private theorem expand (s : Finset I) :
    (2:ℝ)^s.card = ∑ t ∈ (univ : Finset I).powerset,
      ∏ i ∈ t, if i ∈ s then (1:ℝ) else 0 := by
  rw [← prod_one_add]
  have h (i : I) : 1 + (if i ∈ s then (1:ℝ) else 0) =
      if i ∈ s then (2:ℝ) else 1 := by split <;> norm_num
  simp_rw [h]
  rw [← prod_filter]
  simp

private theorem exp_cap (b : ℕ) : Real.exp (b : ℝ) ≤ (4:ℝ)^b := by
  have h := Real.log_le_sub_one_of_pos (by norm_num : 0 < (2:ℝ)⁻¹)
  rw [Real.log_inv] at h
  have hh : 1 ≤ Real.log 4 := by
    rw [show (4:ℝ) = 2 * 2 by norm_num, Real.log_mul (by norm_num) (by norm_num)]
    linarith
  have h' := mul_le_mul_of_nonneg_left hh (Nat.cast_nonneg (α := ℝ) b)
  rw [mul_one] at h'
  exact (Real.exp_le_exp.mpr h').trans_eq (by
    rw [Real.exp_nat_mul, Real.exp_log (by norm_num : (0:ℝ) < 4)])

/-- Bound the exponential moment of the number of collisions for one test. -/
theorem moment (b : ℕ) (w : Ω → ℝ) (loss : Ω → Finset I) (p : I → ℝ)
    (hp : ∀ i, 0 ≤ p i) (budget : ∑ i, p i ≤ (b : ℝ))
    (joint : ∀ t : Finset I, (∑ x, w x * ∏ i ∈ t, if i ∈ loss x then (1:ℝ) else 0)
      ≤ ∏ i ∈ t, p i) :
    (∑ x, w x * (2:ℝ)^(loss x).card) ≤ (4:ℝ)^b := by
  simp_rw [expand, mul_sum]
  rw [sum_comm]
  calc
    _ ≤ ∑ t ∈ (univ : Finset I).powerset, ∏ i ∈ t, p i :=
      sum_le_sum fun t _ => joint t
    _ = ∏ i, (1 + p i) := (prod_one_add univ).symm
    _ ≤ ∏ i, Real.exp (p i) := prod_le_prod
      (fun i _ => add_nonneg zero_le_one (hp i))
      (fun i _ => by rw [add_comm]; exact Real.add_one_le_exp (p i))
    _ ≤ _ := by
      rw [← Real.exp_sum]
      exact (Real.exp_le_exp.mpr budget).trans (exp_cap b)

/-- Select ONE outcome for every two-sided difference of the block. -/
theorem common_draw (b : ℕ) (hb : 0 < b) (count : Fintype.card D ≤ 2^b)
    (w : Ω → ℝ) (hw : ∀ x, 0 ≤ w x) (total : ∑ x, w x = 1)
    (loss : Ω → D → Finset I) (p : D → I → ℝ)
    (hp : ∀ d i, 0 ≤ p d i) (budget : ∀ d, ∑ i, p d i ≤ (b : ℝ))
    (joint : ∀ d (t : Finset I),
      (∑ x, w x * ∏ i ∈ t, if i ∈ loss x d then (1:ℝ) else 0) ≤ ∏ i ∈ t, p d i) :
    ∃ x, ∀ d, (loss x d).card < 4*b := by
  have cmp : (∑ x, w x * ∑ d, (2:ℝ)^(loss x d).card) <
      ∑ x, w x * (2:ℝ)^(4*b) := by
    calc
      _ = ∑ d, ∑ x, w x * (2:ℝ)^(loss x d).card := by
        simp_rw [mul_sum]
        rw [sum_comm]
      _ ≤ ∑ _d : D, (4:ℝ)^b := sum_le_sum fun d _ =>
        moment b w (fun x => loss x d) (p d) (hp d) (budget d) (joint d)
      _ ≤ (2:ℝ)^b * 4^b := by
        rw [sum_const, card_univ, nsmul_eq_mul]
        exact mul_le_mul_of_nonneg_right (by exact_mod_cast count) (by positivity)
      _ < (2:ℝ)^(4*b) := by
        rw [← mul_pow, pow_mul]
        exact pow_lt_pow_left₀ (by norm_num) (by norm_num) hb.ne'
      _ = _ := by rw [← sum_mul, total, one_mul]
  obtain ⟨x, _, hx⟩ := exists_lt_of_sum_lt cmp
  refine ⟨x, fun d => ?_⟩
  by_contra! bad
  have single : (2:ℝ)^(loss x d).card ≤ ∑ e, (2:ℝ)^(loss x e).card :=
    single_le_sum (f := fun e : D => (2:ℝ)^(loss x e).card)
      (fun _ _ => by positivity) (mem_univ d)
  exact (not_le.mpr hx) (mul_le_mul_of_nonneg_left
    ((pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) bad).trans single) (hw x))

#print axioms moment
#print axioms common_draw
end HammingCheck
