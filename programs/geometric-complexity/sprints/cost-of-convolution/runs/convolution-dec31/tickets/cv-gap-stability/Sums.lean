import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace GapSums

variable {E : Type*} [NormedAddCommGroup E] {K : Set E} {F : E → ℝ} {e : ℝ}

/-- Full binary tree after padding. Its last arguments are the sum of
    the input vectors and the sum of their function values. -/
inductive Block (K : Set E) (F : E → ℝ) : ℕ → E → ℝ → Prop
  | leaf {x : E} : x ∈ K → Block K F 0 x (F x)
  | pair {h : ℕ} {x y : E} {a b : ℝ} :
      Block K F h x a → Block K F h y b →
      ‖x + y‖ ^ 2 = ‖x‖ ^ 2 + ‖y‖ ^ 2 → Block K F (h + 1) (x + y) (a + b)

/-- An orthogonal tree pays at most (2+√2)(√2^h-1) times the norm
    of the sum, with no extra depth factor. -/
theorem balanced (closed : ∀ x ∈ K, ∀ y ∈ K, x + y ∈ K) (he : 0 ≤ e)
    (defect : ∀ x ∈ K, ∀ y ∈ K, |F x + F y - F (x + y)| ≤ e * (‖x‖ + ‖y‖))
    {h : ℕ} {x : E} {s : ℝ} (t : Block K F h x s) :
    x ∈ K ∧ |F x - s| ≤ e * ((2 + √2) * ((√2)^h - 1)) * ‖x‖ := by
  induction t with
  | leaf hx => exact ⟨hx, by simp⟩
  | @pair h x y a b _ _ orth l r =>
    refine ⟨closed x l.1 y r.1, ?_⟩
    have hs : (√2)^2 = (2 : ℝ) := Real.sq_sqrt (by norm_num)
    have norm : ‖x‖ + ‖y‖ ≤ √2 * ‖x + y‖ := by
      apply le_of_sq_le_sq _ (by positivity)
      rw [mul_pow, hs, orth]
      nlinarith [sq_nonneg (‖x‖ - ‖y‖)]
    let c := (2 + √2) * ((√2)^h - 1)
    have one : 1 ≤ √2 := by nlinarith [Real.sqrt_nonneg (2 : ℝ)]
    have cp : 0 ≤ c := mul_nonneg (by positivity)
      (sub_nonneg.mpr (one_le_pow₀ one))
    have step : (c + 1) * √2 = (2 + √2) * ((√2)^(h+1) - 1) := by
      dsimp [c]
      rw [pow_succ]
      linear_combination -hs
    have l₁ : |F x - a| ≤ e * c * ‖x‖ := l.2
    have r₁ : |F y - b| ≤ e * c * ‖y‖ := r.2
    have n := defect x l.1 y r.1
    rw [abs_le] at l₁ r₁ n
    calc
      _ ≤ e * (c + 1) * (‖x‖ + ‖y‖) := by
        rw [abs_le]
        constructor <;> linarith only [l₁, r₁, n]
      _ ≤ e * (c + 1) * (√2 * ‖x + y‖) := by
        exact mul_le_mul_of_nonneg_left norm (by positivity)
      _ = _ := by rw [← mul_assoc, mul_assoc e, step]

/-- Switching between two tied domains. Only additions inside each
    domain are used. No error bound is applied to a subtraction. -/
theorem transport {u z a b c d p q : ℝ} {U T Z W : ℝ}
    (wide : |z + b + d - (a + c)| ≤ Z)
    (back : |u + p - (z + q)| ≤ W)
    (ha : |a| ≤ U) (hb : |b| ≤ U)
    (hc : |c| ≤ T) (hd : |d| ≤ T) (hp : |p| ≤ T) (hq : |q| ≤ T) :
    |u| ≤ 2 * U + 4 * T + Z + W := by
  rw [abs_le] at wide back ha hb hc hd hp hq ⊢
  constructor <;> linarith

#print axioms balanced
#print axioms transport

end GapSums
