import Mathlib.Data.Complex.Exponential
import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Reached

open Finset Real

/-- A one-sided exponential bound valid for every real slope.
    At small slope only the second-order remainder is needed. -/
theorem small (l y : ℝ) (hl : |l| ≤ 1) (hy : |y| ≤ 1) :
    exp (l*y) ≤ 1 + l*y + l^2 := by
  have h : |l*y| ≤ |l| := by
    rw [abs_mul]
    exact mul_le_of_le_one_right (abs_nonneg _) hy
  have q := pow_le_pow_left₀ (abs_nonneg _) h 2
  rw [sq_abs, sq_abs] at q
  have a := (abs_le.mp (abs_exp_sub_one_sub_id_le (h.trans hl))).2
  linarith only [q,a]

theorem step (l p : ℝ) (lo : 0 ≤ p) (hi : p ≤ 1) :
    (1-p)*exp (l*(-p)) + p*exp (l*(1-p)) ≤ exp (l^2) := by
  have h0 : |(-p)| ≤ 1 := abs_le.mpr ⟨by linarith, by linarith⟩
  have h1 : |1-p| ≤ 1 := abs_le.mpr ⟨by linarith, by linarith⟩
  rcases le_or_gt |l| 1 with hl|hl
  · have a := mul_le_mul_of_nonneg_left (small l (-p) hl h0) (sub_nonneg.mpr hi)
    have b := mul_le_mul_of_nonneg_left (small l (1-p) hl h1) lo
    linarith only [a,b,add_one_le_exp (l^2)]
  · have big (y : ℝ) (h : |y| ≤ 1) : exp (l*y) ≤ exp (l^2) := by
      apply exp_le_exp.mpr
      calc
        l*y ≤ |l*y| := le_abs_self _
        _ ≤ |l| := by rw [abs_mul]; exact mul_le_of_le_one_right (abs_nonneg _) h
        _ ≤ l^2 := by nlinarith [sq_abs l]
    have a := mul_le_mul_of_nonneg_left (big (-p) h0) (sub_nonneg.mpr hi)
    have b := mul_le_mul_of_nonneg_left (big (1-p) h1) lo
    linarith only [a,b]

/-- Each internal node asks an independent fresh bit when reached. -/
inductive Tree
  | stop
  | bit (left right : Tree)

/-- The initial state u is l times the centered sum so far minus
    l squared times the number of reads so far. -/
noncomputable def value (l p u : ℝ) : Tree → ℝ
  | .stop => exp u
  | .bit a b => (1-p)*value l p (u-l^2+l*(-p)) a +
                   p*value l p (u-l^2+l*(1-p)) b

theorem stopped (g : Tree) (l p u : ℝ) (lo : 0 ≤ p) (hi : p ≤ 1) :
    value l p u g ≤ exp u := by
  induction g generalizing u with
  | stop => exact le_rfl
  | bit a b ia ib =>
    rw [value]
    refine le_trans (add_le_add
      (mul_le_mul_of_nonneg_left (ia _) (sub_nonneg.mpr hi))
      (mul_le_mul_of_nonneg_left (ib _) lo)) ?_
    rw [exp_add, exp_add]
    have s := mul_le_mul_of_nonneg_left (step l p lo hi) (exp_pos (u-l^2)).le
    rw [← exp_add, sub_add_cancel] at s
    linarith only [s]

/-- At a selected index only the length actually incurred is charged. -/
noncomputable def cost (l z j : ℝ) :=
  exp (l*z-l^2*j) + exp (-l*z-l^2*j)

theorem signed (l z j : ℝ) : l*|z| - l^2*j ≤ cost l z j := by
  unfold cost
  rcases le_total 0 z with h|h
  · rw [abs_of_nonneg h]
    linarith only [add_one_le_exp (l*z-l^2*j),exp_pos (-l*z-l^2*j)]
  · rw [abs_of_nonpos h]
    linarith only [add_one_le_exp (-l*z-l^2*j),exp_pos (l*z-l^2*j)]

theorem selected {X T : Type} (s : Finset X) (ts : Finset T)
    (μ : X → ℝ) (w : ∀ x ∈ s, 0 ≤ μ x)
    (a : X → T) (inside : ∀ x ∈ s, a x ∈ ts)
    (Z J : X → T → ℝ) (l : ℝ)
    (each : ∀ t ∈ ts, ∑ x ∈ s, μ x * cost l (Z x t) (J x t) ≤ 2) :
    l*(∑ x ∈ s, μ x * |Z x (a x)|) ≤
    l^2*(∑ x ∈ s, μ x * J x (a x)) + 2*(ts.card : ℝ) := by
  have aux : (∑ x ∈ s, μ x * (l*|Z x (a x)| - l^2*J x (a x))) ≤ 2*(ts.card : ℝ) := by
    calc
      _ ≤ ∑ x ∈ s, ∑ t ∈ ts, μ x * cost l (Z x t) (J x t) := by
        refine sum_le_sum ?_
        intro x hx
        refine le_trans (mul_le_mul_of_nonneg_left (signed _ _ _) (w x hx)) ?_
        refine single_le_sum (f := fun t => μ x * cost l (Z x t) (J x t)) ?_ (inside x hx)
        intro t _
        apply mul_nonneg (w x hx)
        unfold cost
        positivity
      _ = ∑ t ∈ ts, ∑ x ∈ s, μ x * cost l (Z x t) (J x t) := sum_comm
      _ ≤ ∑ _t ∈ ts, (2 : ℝ) := sum_le_sum each
      _ = _ := by simp [mul_comm]
  simp_rw [mul_sub, mul_left_comm (μ _) l, mul_left_comm (μ _) (l^2)] at aux
  rw [sum_sub_distrib, ← mul_sum, ← mul_sum] at aux
  linarith only [aux]

/-- Optimize after the outer average. The zero-length case is included. -/
theorem optimize (z j k : ℝ) (j0 : 0 ≤ j)
    (h : ∀ l : ℝ, l*z ≤ l^2*j + 2*k) : z^2 ≤ 8*k*j := by
  by_cases zero : j = 0
  · subst j
    have a := h ((2*k+1)*z⁻¹)
    by_cases hz : z = 0
    · simp [hz]
    rw [mul_assoc, inv_mul_cancel₀ hz] at a
    linarith only [a]
  · have hp : 0 < j := lt_of_le_of_ne j0 (Ne.symm zero)
    let b := z / (2*j)
    have e : b * (2*j) = z := div_mul_cancel₀ z (by positivity)
    have a := mul_le_mul_of_nonneg_left (h b) j0
    have t := congrArg (fun x : ℝ => x^2) e
    have v := congrArg (fun x : ℝ => x*(b*j)) e
    dsimp at t v
    linarith only [a,t,v]

#print axioms small
#print axioms step
#print axioms stopped
#print axioms signed
#print axioms selected
#print axioms optimize

end Reached
