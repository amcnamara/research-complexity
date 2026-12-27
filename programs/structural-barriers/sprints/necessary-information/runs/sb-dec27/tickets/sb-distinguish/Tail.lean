import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Algebra.Order.BigOperators.Expect
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Fresh target indices are independent uniform slots. The predicate at
the next slot may depend on the entire past, newest index first. -/

noncomputable section
open Finset Real
open scoped BigOperators
namespace Grouped
variable {I : Type} [Fintype I] [Nonempty I]

def mean (f : List I → ℝ) : ℕ → List I → ℝ
  | 0, l => f l
  | n+1, l => 𝔼 i, mean f n (i :: l)

variable (heavy : List I → I → Bool)

def hits : List I → ℕ
  | [] => 0
  | i :: l => hits l + if heavy l i then 1 else 0

def rate (l : List I) : ℝ := 𝔼 i, if heavy l i then (1 : ℝ) else 0

def budget : List I → ℝ
  | [] => 0
  | _ :: l => budget l + rate heavy l

def capital (z : ℝ) (l : List I) : ℝ :=
  z ^ hits heavy l * exp (-((z-1) * budget heavy l))

lemma step (z : ℝ) (hz : 1 ≤ z) (l : List I) :
    (𝔼 i, capital heavy z (i :: l)) ≤ capital heavy z l := by
  have hz' : 0 ≤ z := by linarith
  let u := (z-1) * rate heavy l
  let f (i : I) : ℝ := if heavy l i then 1 else 0
  have eq (i : I) : capital heavy z (i :: l) =
      capital heavy z l * exp (-u) * ((z-1) * f i + 1) := by
    unfold capital
    rw [hits, budget, pow_add, mul_add, neg_add, exp_add]
    dsimp [u, f]
    cases heavy l i <;> simp <;> ring
  simp_rw [eq]
  rw [← Finset.mul_expect, expect_add_distrib, ← Finset.mul_expect, Fintype.expect_const]
  change capital heavy z l * exp (-u) * (u+1) ≤ capital heavy z l
  have pos : 0 ≤ capital heavy z l := by unfold capital; positivity
  calc
    _ ≤ capital heavy z l * exp (-u) * exp u :=
      mul_le_mul_of_nonneg_left (add_one_le_exp u) (by positivity)
    _ = _ := by rw [mul_assoc, ← exp_add, neg_add_cancel, exp_zero, mul_one]

lemma dominate (z : ℝ) (hz : 1 ≤ z) (f : List I → ℝ)
    (hf : ∀ l, f l ≤ capital heavy z l) (n : ℕ) (l : List I) :
    mean f n l ≤ capital heavy z l := by
  induction n generalizing l with
  | zero => exact hf l
  | succ n ih =>
    rw [mean]
    exact le_trans (expect_le_expect fun i _ => ih (i :: l)) (step heavy z hz l)

/-- We count paths on which both the number of hits is large and the
sum of the conditional hit probabilities along that path is small. -/
theorem adaptiveTail (n h : ℕ) (z b : ℝ) (hz : 1 ≤ z) :
    z ^ h * exp (-((z-1) * b)) *
      mean (fun l => if h ≤ hits heavy l ∧ budget heavy l ≤ b then 1 else 0) n [] ≤ 1 := by
  let a := z ^ h * exp (-((z-1) * b))
  let f (l : List I) : ℝ := if h ≤ hits heavy l ∧ budget heavy l ≤ b then 1 else 0
  have scale (k : ℕ) (l : List I) :
      a * mean f k l = mean (fun r => a * f r) k l := by
    induction k generalizing l with
    | zero => rfl
    | succ k ih =>
      rw [mean, mean, Finset.mul_expect]
      exact expect_congr rfl fun i _ => ih (i :: l)
  have hz' : 0 ≤ z := by linarith
  have hf (l : List I) : a * f l ≤ capital heavy z l := by
    dsimp [f, a, capital]
    split
    · next e =>
        rw [mul_one]
        exact mul_le_mul (pow_le_pow_right₀ hz e.1)
          (exp_le_exp.mpr (neg_le_neg (mul_le_mul_of_nonneg_left e.2 (sub_nonneg.mpr hz))))
          (exp_pos _).le (by positivity)
    · rw [mul_zero]
      positivity
  change a * mean f n [] ≤ 1
  rw [scale]
  exact (dominate heavy z hz _ hf n []).trans (by simp [capital, hits, budget])

#print axioms adaptiveTail
end Grouped
