import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset

namespace Charge

/-- At one path, n is the cap times the number of joint tables.
Charging the cap of every oversized table costs at most the mean hits. -/
theorem erased {J : Type*} [Fintype J] [Nonempty J] (n cap : ℕ)
    (hits : J → ℕ) (size : n = cap * Fintype.card J) :
    (∑ j, if n < hits j then (cap : ℝ) else 0) ≤
      (∑ j, (hits j : ℝ)) / Fintype.card J := by
  have pos : 0 < (Fintype.card J : ℝ) := by exact_mod_cast Fintype.card_pos
  rw [le_div_iff₀ pos, sum_mul]
  apply sum_le_sum
  intro j _
  split
  · rename_i h
    exact_mod_cast (size.symm.trans_le h.le)
  · simp

noncomputable def w (m : ℕ) (rho : ℕ → ℝ) (i : ℕ) :=
  ∏ j ∈ Ico i m, rho j

/-- For every possible map separately, propagate the mean rank and charge
the joint tables and the last level exactly once. -/
theorem propagate (m : ℕ) (rho R M : ℕ → ℝ)
    (rates : ∀ i < m, 0 ≤ rho i ∧ rho i ≤ 15/16)
    (step : ∀ i < m, rho i * (R i - M i) ≤ R (i+1))
    (last : R m ≤ M m) :
    w m rho 0 * R 0 ≤ ∑ i ∈ range (m+1), w m rho i * M i ∧
      (∑ i ∈ range (m+1), w m rho i) ≤ 16 := by
  have pos (i : ℕ) : 0 ≤ w m rho i :=
    prod_nonneg fun j hj => (rates j (mem_Ico.mp hj).2).1
  have split (i : ℕ) (hi : i ∈ range m) :
      w m rho i = rho i * w m rho (i+1) :=
    prod_eq_prod_Ico_succ_bot (mem_range.mp hi) rho
  have term : w m rho m = 1 := by simp [w]
  constructor
  · let f := fun i => w m rho i * R i
    have eq : (∑ i ∈ range m, (f i - f (i+1))) ≤
        ∑ i ∈ range m, w m rho i * M i := by
      refine sum_le_sum fun i hi => ?_
      dsimp [f]
      rw [split i hi]
      linarith only [mul_le_mul_of_nonneg_left (step i (mem_range.mp hi)) (pos (i+1))]
    rw [sum_range_sub'] at eq
    dsimp [f] at eq
    rw [term, one_mul] at eq
    rw [sum_range_succ, term, one_mul]
    linarith
  · have h : (∑ i ∈ range m, w m rho i) ≤
        ∑ i ∈ range m, 15 * (w m rho (i+1) - w m rho i) := by
      refine sum_le_sum fun i hi => ?_
      rw [split i hi]
      linarith only [mul_le_mul_of_nonneg_right (rates i (mem_range.mp hi)).2 (pos (i+1))]
    rw [← mul_sum, sum_range_sub, term] at h
    rw [sum_range_succ, term]
    linarith [pos 0]

/-- Any distribution on the finitely many hit patterns inherits the same
lower bound. The occurrence weights are fixed before choosing the law. -/
theorem average {Ω F : Type*} [Fintype Ω] [Fintype F]
    (p : Ω → ℝ) (cost activity : F → ℝ) (hits : Ω → F → ℝ) (B gain : ℝ)
    (prob : ∀ t, 0 ≤ p t) (mass : ∑ t, p t = 1) (price : ∀ f, 0 ≤ cost f)
    (bound : ∀ t, gain ≤ ∑ f, cost f * hits t f)
    (support : (∑ f, cost f * activity f) ≤ 16)
    (nn : 0 ≤ B) (law : ∀ f, ∑ t, p t * hits t f ≤ B * activity f) :
    gain ≤ B * 16 := by
  calc
    gain = ∑ t, p t * gain := by rw [← sum_mul, mass, one_mul]
    _ ≤ ∑ t, p t * ∑ f, cost f * hits t f :=
      sum_le_sum fun t _ => mul_le_mul_of_nonneg_left (bound t) (prob t)
    _ = ∑ f, cost f * ∑ t, p t * hits t f := by
      simp only [mul_sum]
      rw [sum_comm]
      exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => mul_left_comm _ _ _
    _ ≤ ∑ f, cost f * (B * activity f) :=
      sum_le_sum fun f _ => mul_le_mul_of_nonneg_left (law f) (price f)
    _ = B * ∑ f, cost f * activity f := by
      rw [mul_sum]
      exact sum_congr rfl fun _ _ => mul_left_comm _ _ _
    _ ≤ _ := mul_le_mul_of_nonneg_left support nn

/-- Each arity has a summable failure bound and the required retention
rate after rounding the number of bad maps down. -/
theorem parameters (a : ℕ) (ha : a = 2 ∨ a = 3 ∨ a = 4 ∨ a = 5) :
    let b := 104 * a
    let d := 7 * a - 6
    6 * (d - 1) = 7 * (d - a) ∧
    6 * (3*b)^d < d^d * 1024^(d-a) ∧
    0 < b - (2*d - 1) ∧ 16 * (b - (2*d - 1)) < 15*b := by
  rcases ha with rfl | rfl | rfl | rfl <;> decide +kernel

/-- Strict comparisons for the two size endpoints. -/
theorem growth :
    (1460 : ℕ)*104^7 < 463*(373*283*193)^2 ∧
    104^12 < 2880^7 ∧
    (42*2880^2)^18 < 104^6*2880^41 ∧
    104^6*2880^41 < 356515000^18 ∧
    356515000^380 < 1460^1027 ∧
    37*1027 < 380*100 := by
  decide +kernel

#print axioms erased
#print axioms propagate
#print axioms average
#print axioms parameters
#print axioms growth

end Charge
