import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Descent in projection.md (6). M is the uniform mean of
exp(-2δ |x|) on the current space, d its dimension. Both operations
multiply M by a ratio. The estimates use finite means only. -/
namespace WidePotential
open Real Finset

noncomputable def phi (δ M d : ℝ) : ℝ := -log M - δ*d/8

theorem pivot {δ M : ℝ} (hδ : 0 < δ) (hs : δ ≤ 1/2) (hM : 0 < M)
    (d : ℕ) (hp : M ≤ ((1 + exp (-2*δ))/2)^d) :
    3*(-log M)/4 ≤ phi δ M d ∧ 0 ≤ phi δ M d := by
  have he : exp (-2*δ) ≤ 1-δ := by
    apply le_of_mul_le_mul_right _ (exp_pos (2*δ))
    rw [← exp_add, show -2*δ+2*δ = 0 by ring, exp_zero]
    nlinarith [mul_le_mul_of_nonneg_left (add_one_le_exp (2*δ))
      (show 0 ≤ 1-δ by linarith)]
  have h := log_le_log hM hp
  rw [log_pow] at h
  have bound : log ((1 + exp (-2*δ))/2) ≤ -δ/2 := by
    linarith [log_le_sub_one_of_pos (show 0 < (1 + exp (-2*δ))/2 by positivity)]
  have cost := mul_le_mul_of_nonneg_left bound (Nat.cast_nonneg (α := ℝ) d)
  unfold phi
  constructor <;> nlinarith [mul_nonneg hδ.le (Nat.cast_nonneg (α := ℝ) d)]

/-- Given the ratio of a new coset to the old space. -/
theorem enlarge {δ M d R : ℝ} (hM : 0 < M) (hr : exp (-δ/8) ≤ R) :
    phi δ (M * ((1+R)/2)) (d+1) ≤ phi δ M d - δ/16 := by
  have sq : exp (-δ/16)^2 = exp (-δ/8) := by
    rw [sq, ← exp_add]; congr 1; ring
  have he : exp (-δ/16) ≤ (1+R)/2 := by
    nlinarith [sq_nonneg (exp (-δ/16)-1)]
  have hv := log_le_log (exp_pos _) he
  rw [log_exp] at hv
  unfold phi
  rw [log_mul hM.ne' ((exp_pos _).trans_le he).ne']
  linarith

/-- P is the old tilted distribution. Removing one coordinate multiplies
each unnormalized weight by exp(δ g) for defect g = 1 - σ_i. -/
theorem project {X : Type*} [Fintype X] {δ M d d' : ℝ}
    (hδ : 0 < δ) (hM : 0 < M) (hd : d-1 ≤ d')
    (P g : X → ℝ) (hn : ∀ x, 0 ≤ P x) (norm : ∑ x, P x = 1)
    (bad : 1/4 ≤ ∑ x, P x * g x) :
    phi δ (M * ∑ x, P x * exp (δ * g x)) d' ≤ phi δ M d - δ/8 := by
  have h : exp (δ/4) ≤ ∑ x, P x * exp (δ*g x) := by
    calc
      _ ≤ exp (δ/4) * (δ * (∑ x, P x * g x) + (1 - δ/4)) := by
        apply le_mul_of_one_le_right (exp_pos _).le
        nlinarith
      _ = ∑ x, P x * (exp (δ/4) * (δ*g x - δ/4 + 1)) := by
        have c : 1-δ/4 = (∑ x, P x) * (1-δ/4) := by rw [norm, one_mul]
        conv_lhs => rw [c]
        simp only [mul_sum, sum_mul, ← sum_add_distrib]
        refine sum_congr rfl fun x _ => ?_
        ring
      _ ≤ _ := by
        apply sum_le_sum
        intro x _
        apply mul_le_mul_of_nonneg_left _ (hn x)
        have e := mul_le_mul_of_nonneg_left (add_one_le_exp (δ*g x - δ/4)) (exp_pos (δ/4)).le
        rw [← exp_add, show δ/4+(δ*g x - δ/4) = δ*g x by ring] at e
        exact e
  have hv := log_le_log (exp_pos _) h
  rw [log_exp] at hv
  unfold phi
  rw [log_mul hM.ne' ((exp_pos _).trans_le h).ne']
  linarith [mul_le_mul_of_nonneg_left hd hδ.le]

theorem steps (P : ℕ → ℝ) {δ r : ℝ} (n : ℕ) (start : P 0 ≤ r) (finish : 0 ≤ P n)
    (drop : ∀ i < n, P (i+1) ≤ P i - δ/16) :
    n * δ ≤ 16*r := by
  have h : ∀ j ≤ n, P j ≤ r - j*δ/16 := by
    intro j
    induction j with
    | zero => intro _; simpa using start
    | succ j ih =>
      intro hj
      have a := ih (Nat.le_of_succ_le hj)
      have b := drop j hj
      push_cast
      linarith
  linarith [h n le_rfl]

#print axioms pivot
#print axioms enlarge
#print axioms project
#print axioms steps
end WidePotential
