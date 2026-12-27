import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.Convex.Jensen
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Series
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-!
The marginal estimate (10) for an arbitrary finite probability distribution
on the cube. No product assumption is made on that distribution. Its density
with respect to the uniform law has maximum at most exp D.
-/

namespace DepthSix

open Finset Real

variable {E : Type*} [Fintype E] [DecidableEq E]

def agree (a b : Bool) : ℝ := if b = a then 1 else -1

def oriented (o x : E → Bool) := ∑ i, agree (o i) (x i)

def bias (p : (E → Bool) → ℝ) (i : E) : ℝ :=
  ∑ x, p x * agree true (x i)

theorem fair_moment (o : E → Bool) (s : ℝ) :
    (1 / 2 : ℝ) ^ Fintype.card E * ∑ x, exp (s * oriented o x) =
      (cosh s) ^ Fintype.card E := by
  have he (x : E → Bool) :
      exp (s * oriented o x) = ∏ i, exp (s * agree (o i) (x i)) := by
    rw [oriented, Finset.mul_sum, Real.exp_sum]
  have hc (i : E) : (∑ a, exp (s * agree (o i) a)) = 2 * cosh s := by
    cases h : o i <;> simp [Fintype.sum_bool, agree, cosh_eq] <;> ring
  simp only [he]
  rw [← Fintype.prod_sum (fun (i : E) (a : Bool) => exp (s * agree (o i) a))]
  simp only [hc, Finset.prod_const, Finset.card_univ]
  rw [← mul_pow]
  congr 1
  ring

theorem bias_square [Nonempty E] (p : (E → Bool) → ℝ) (D : ℝ)
    (hp : ∀ x, 0 ≤ p x) (hone : ∑ x, p x = 1)
    (hcap : ∀ x, p x ≤ exp D * (1 / 2 : ℝ) ^ Fintype.card E) :
    (∑ i, |bias p i|) ^ 2 ≤ 2 * D * Fintype.card E := by
  let o (i : E) := decide (0 ≤ bias p i)
  have hor (i : E) : (∑ x, p x * agree (o i) (x i)) = |bias p i| := by
    by_cases h : 0 ≤ bias p i
    · simp only [o, decide_eq_true h, abs_of_nonneg h]
      rfl
    · have hrev (b : Bool) : agree false b = -agree true b := by
        cases b <;> simp [agree]
      rw [abs_of_neg (lt_of_not_ge h)]
      simp only [o, decide_eq_false h, hrev, mul_neg, Finset.sum_neg_distrib]
      rfl
  have hsum : (∑ x, p x * oriented o x) = ∑ i, |bias p i| := by
    simp only [oriented, Finset.mul_sum]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun i _ => hor i
  let n : ℝ := Fintype.card E
  have hn : 0 < n := Nat.cast_pos.mpr Fintype.card_pos
  let s := (∑ i, |bias p i|) / n
  have hj := convexOn_exp.map_sum_le (t := Finset.univ) (p := fun x => s * oriented o x)
    (fun x _ => hp x) hone (fun _ _ => Set.mem_univ _)
  simp only [smul_eq_mul] at hj
  have hmg : s * (∑ i, |bias p i|) ≤ D + n * (s ^ 2 / 2) := by
    apply Real.exp_le_exp.mp
    calc
      _ = exp (∑ x, p x * (s * oriented o x)) := by
        rw [← hsum, Finset.mul_sum]
        exact congrArg exp (Finset.sum_congr rfl fun x _ => mul_left_comm s (p x) _)
      _ ≤ ∑ x, p x * exp (s * oriented o x) := hj
      _ ≤ ∑ x, exp D * (1 / 2 : ℝ) ^ Fintype.card E * exp (s * oriented o x) :=
        Finset.sum_le_sum fun x _ => mul_le_mul_of_nonneg_right (hcap x) (exp_pos _).le
      _ = exp D * (cosh s) ^ Fintype.card E := by
        rw [← Finset.mul_sum, mul_assoc, fair_moment]
      _ ≤ exp (D + n * (s ^ 2 / 2)) := by
        rw [exp_add]
        unfold n
        rw [exp_nat_mul]
        exact mul_le_mul_of_nonneg_left
          (pow_le_pow_left₀ (cosh_pos s).le (cosh_le_exp_half_sq s) _) (exp_pos _).le
  change _ ≤ 2 * D * n
  have heq : s * n = ∑ i, |bias p i| := div_mul_cancel₀ _ hn.ne'
  rw [← heq] at hmg ⊢
  linarith only [mul_le_mul_of_nonneg_right hmg hn.le]

/-- Natural logarithms on the left. Divide by log 2 and take D = L log 2
to obtain the sum of log-base-two charges in the calculation. -/
theorem marginal_sum [Nonempty E] (p : (E → Bool) → ℝ) (D : ℝ)
    (hp : ∀ x, 0 ≤ p x) (hone : ∑ x, p x = 1)
    (hcap : ∀ x, p x ≤ exp D * (1 / 2 : ℝ) ^ Fintype.card E) :
    (∑ i, log (1 + |bias p i|)) ≤ √(2 * D * Fintype.card E) := by
  calc
    _ ≤ ∑ i, |bias p i| := by
      apply Finset.sum_le_sum
      intro i _
      have h := log_le_sub_one_of_pos (add_pos_of_pos_of_nonneg zero_lt_one (abs_nonneg (bias p i)))
      linarith
    _ ≤ _ := (le_abs_self _).trans (Real.abs_le_sqrt (bias_square p D hp hone hcap))

#print axioms fair_moment
#print axioms bias_square
#print axioms marginal_sum

end DepthSix
