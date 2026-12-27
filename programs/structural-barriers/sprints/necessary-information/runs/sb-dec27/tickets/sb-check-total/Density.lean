import Mathlib.Analysis.SpecialFunctions.Trigonometric.Series
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Algebra.Order.BigOperators.Expect
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

/-! A direct check of the total query after the public strategy is fixed.
The supplier density is relative to a uniform index. No previous project
lemmas are imported. -/

noncomputable section
open Finset Real
open scoped BigOperators Classical

namespace TotalCheck

variable {J I M : Type} [Fintype J] [Fintype I] [Fintype M]

private theorem product_mean [DecidableEq J] (w : J → I → ℝ) :
    (𝔼 x : J → I, ∏ j, w j (x j)) = ∏ j, 𝔼 i, w j i := by
  simp_rw [Fintype.expect_eq_sum_div_card]
  rw [prod_div_distrib, Fintype.prod_sum (κ := fun _ : J => I) w,
    prod_const, card_univ, Fintype.card_fun, Nat.cast_pow]

/-- A menu of nonnegative weights of individual mean at most one.
The price of choosing from it after seeing the sample is at most
the log of the menu size. Only the chosen weight must be positive. -/
theorem menu [Nonempty I] [Nonempty M] (A : I → M) (w : M → I → ℝ)
    (nn : ∀ m x, 0 ≤ w m x) (mass : ∀ m, 𝔼 x, w m x ≤ 1)
    (pos : ∀ x, 0 < w (A x) x) :
    (𝔼 x, log (w (A x) x)) ≤ log (Fintype.card M) := by
  let n : ℝ := Fintype.card M
  have hn : 0 < n := by unfold n; exact_mod_cast Fintype.card_pos
  have total : (𝔼 x, w (A x) x) ≤ n := by
    calc
      _ ≤ 𝔼 x, ∑ m, w m x :=
        expect_le_expect fun x _ => single_le_sum (f := fun m => w m x)
          (fun m _ => nn m x) (mem_univ (A x))
      _ = ∑ m, 𝔼 x, w m x := expect_sum_comm _ _ _
      _ ≤ ∑ _m : M, (1:ℝ) := sum_le_sum fun m _ => mass m
      _ = n := by simp [n]
  have pt (x : I) : n * (log (w (A x) x) - log n) ≤ w (A x) x - n := by
    have h := mul_le_mul_of_nonneg_left
      (log_le_sub_one_of_pos (div_pos (pos x) hn)) hn.le
    rwa [log_div (pos x).ne' hn.ne', mul_sub n (_ / n), mul_div_cancel₀ _ hn.ne', mul_one] at h
  have avg := expect_le_expect (s := univ) (fun x _ => pt x)
  rw [← mul_expect, expect_sub_distrib, Fintype.expect_const, expect_sub_distrib,
    Fintype.expect_const] at avg
  exact sub_nonpos.mp (nonpos_of_mul_nonpos_right (avg.trans (sub_nonpos.mpr total)) hn)

def sign (v d : Bool) : ℝ := if v = d then 1 else -1

variable {W : Type} [Fintype W] [DecidableEq I]

def bias (B : (I → Bool) → W) (D : W → I → Bool) (i : I) : ℝ :=
  𝔼 v, sign (v i) (D (B v) i)

omit [Fintype W] in
theorem bias_le (B : (I → Bool) → W) (D : W → I → Bool) (i : I) :
    bias B D i ≤ 1 := by
  apply expect_le univ_nonempty
  intro v _
  unfold sign
  split <;> norm_num

private theorem fair (d : Bool) (z : ℝ) :
    (𝔼 a : Bool, exp (z * sign a d - z^2/2)) ≤ 1 := by
  have eq : (𝔼 a : Bool, exp (z * sign a d - z^2/2)) =
      cosh z / exp (z^2/2) := by
    rw [Fintype.expect_eq_sum_div_card, Fintype.sum_bool, cosh_eq]
    cases d <;> simp [sign, exp_sub] <;> ring
  rw [eq, div_le_iff₀ (exp_pos _), one_mul]
  exact cosh_le_exp_half_sq _

/-- A fixed report controls the moment on a fresh table. The menu
bound pays for choosing the report from the actual table. -/
theorem square_cost [Nonempty W] (B : (I → Bool) → W) (D : W → I → Bool) :
    (∑ i, bias B D i ^ 2) ≤ 2 * log (Fintype.card W) := by
  let g := bias B D
  let w (r : W) (i : I) (a : Bool) := exp (g i * sign a (D r i) - g i ^ 2 / 2)
  have pos (r : W) (v : I → Bool) : 0 < ∏ i, w r i (v i) :=
    prod_pos fun i _ => exp_pos _
  have mass (r : W) : (𝔼 v : I → Bool, ∏ i, w r i (v i)) ≤ 1 := by
    rw [product_mean (w r)]
    exact prod_le_one (fun _ _ => expect_nonneg fun _ _ => (exp_pos _).le)
      (fun i _ => fair (D r i) (g i))
  have bound := menu B (fun r v => ∏ i, w r i (v i)) (fun r v => (pos r v).le)
    mass (fun v => pos (B v) v)
  have eq (v : I → Bool) : log (∏ i, w (B v) i (v i)) =
      ∑ i, (g i * sign (v i) (D (B v) i) - g i^2 / 2) := by
    unfold w
    rw [← exp_sum, log_exp]
  simp_rw [eq] at bound
  rw [expect_sum_comm] at bound
  have row (i : I) :
      (𝔼 v, (g i * sign (v i) (D (B v) i) - g i ^ 2 / 2)) = (1/2:ℝ) * g i^2 := by
    rw [expect_sub_distrib, Fintype.expect_const, ← mul_expect]
    change g i * g i - g i ^ 2 / 2 = _
    ring
  simp_rw [row] at bound
  rw [← mul_sum] at bound
  change (∑ i, g i ^ 2) ≤ _
  linarith only [bound]

/-- When there is just one supplier coordinate, count every first
message once, including unused messages. -/
theorem one_row [Nonempty M] [Nonempty W]
    (A : I → M) (B : M → (I → Bool) → W) (D : W → I → Bool)
    (good : (1:ℝ)/3 ≤ 𝔼 i, bias (B (A i)) D i) :
    (Fintype.card I : ℝ) ≤ 18 * Fintype.card M * log (Fintype.card W) := by
  have h := mul_le_mul_of_nonneg_left good (Nat.cast_nonneg (α:=ℝ) (Fintype.card I))
  rw [Fintype.card_mul_expect] at h
  have sq : ∑ i, (6 * bias (B (A i)) D i - 1) ≤
      9 * ∑ m, ∑ i, bias (B m) D i ^ 2 := by
    rw [sum_comm, mul_sum]
    refine sum_le_sum fun i _ => ?_
    have a := single_le_sum (f:=fun m => bias (B m) D i ^ 2)
      (fun m _ => sq_nonneg _) (mem_univ (A i))
    dsimp only at a
    linarith only [a, sq_nonneg (3 * bias (B (A i)) D i - 1)]
  have bound := sum_le_sum (s:=univ) (fun m _ => square_cost (B m) D)
  rw [sum_const, card_univ, nsmul_eq_mul] at bound
  rw [sum_sub_distrib, ← mul_sum, sum_const, card_univ, nsmul_eq_mul] at sq
  linarith only [h, sq, bound]

#print axioms menu
#print axioms square_cost
#print axioms one_row

end TotalCheck
