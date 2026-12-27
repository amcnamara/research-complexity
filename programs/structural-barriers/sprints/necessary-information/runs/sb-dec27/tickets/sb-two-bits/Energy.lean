import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A fixed bound on the number of refinements, irrespective of their cost.
The two scalar inequalities for one move are supplied by projection. -/
namespace Forecasts
noncomputable section
open Finset

def cap (x : ℝ) : ℕ → ℝ
  | 0 => 0
  | j+1 => 2*(x+2*Real.sqrt (cap x j)) + 2*cap x j

def budget (x : ℝ) (k : ℕ) : ℝ :=
  ∑ j ∈ range k, (x+2*Real.sqrt (cap x j) + cap x (j+1))

lemma cap_nonneg {x : ℝ} (hx : 0 ≤ x) (j : ℕ) : 0 ≤ cap x j := by
  induction j with
  | zero => exact le_rfl
  | succ j ih =>
    rw [cap]
    linarith [Real.sqrt_nonneg (cap x j)]

lemma cap_zero (j : ℕ) : cap 0 j = 0 := by
  induction j with
  | zero => rfl
  | succ j ih => simp [cap, ih]

lemma cap_cont (j : ℕ) : Continuous (fun x => cap x j) := by
  induction j with
  | zero => exact continuous_const
  | succ j ih =>
    simp only [cap]
    exact (continuous_const.mul (continuous_id.add (continuous_const.mul ih.sqrt))).add
      (continuous_const.mul ih)

theorem budget_cont (k : ℕ) :
    Continuous (fun x => budget x k) ∧ budget 0 k = 0 := by
  constructor
  · apply continuous_finset_sum
    intro j _
    exact (continuous_id.add (continuous_const.mul (cap_cont j).sqrt)).add (cap_cont (j+1))
  · simp [budget, cap_zero]

variable (a b e : ℕ → ℕ → ℝ) (m : ℕ) (x : ℝ)

lemma sum_b (j : ℕ) (hx : 0 ≤ x)
    (hs : ∑ i ∈ range m, b i j ^ 2 ≤ m * cap x j) :
    ∑ i ∈ range m, b i j ≤ m * Real.sqrt (cap x j) := by
  have h : (∑ i ∈ range m, b i j)^2 ≤ (m : ℝ) * ∑ i ∈ range m, b i j^2 := by
    simpa only [card_range] using
      (sq_sum_le_card_mul_sum_sq (s := range m) (f := fun i => b i j))
  have ht : (∑ i ∈ range m, b i j)^2 ≤ ((m : ℝ)*Real.sqrt (cap x j))^2 := by
    refine le_trans h ((mul_le_mul_of_nonneg_left hs (Nat.cast_nonneg m)).trans ?_)
    rw [mul_pow, Real.sq_sqrt (cap_nonneg hx j)]
    exact le_of_eq (by ring)
  have hp := mul_nonneg (Nat.cast_nonneg (α := ℝ) m) (Real.sqrt_nonneg (cap x j))
  nlinarith

lemma sum_a (j : ℕ) (hx : 0 ≤ x) (hm : (m : ℝ)*x = 1)
    (he : ∀ i j, 0 ≤ e i j ∧ e i j ≤ 1)
    (ha : ∀ i j, a i j ≤ e (i+1) j - e i j + 2*b i j)
    (hs : ∑ i ∈ range m, b i j ^ 2 ≤ m * cap x j) :
    ∑ i ∈ range m, a i j ≤ m * (x + 2*Real.sqrt (cap x j)) := by
  have hl := sum_le_sum (s := range m) (fun i _ => ha i j)
  rw [sum_add_distrib, sum_range_sub (fun i => e i j), ← mul_sum] at hl
  linarith only [hl, hm, (he m j).2, (he 0 j).1, sum_b b m x j hx hs]

theorem short_move (k : ℕ) (hx : 0 ≤ x) (hm : (m : ℝ)*x = 1)
    (he : ∀ i j, 0 ≤ e i j ∧ e i j ≤ 1)
    (ha : ∀ i j, a i j ≤ e (i+1) j - e i j + 2*b i j)
    (hb : ∀ i j, b i (j+1)^2 ≤ 2*a i j + 2*b i j^2)
    (hz : ∀ i, b i 0 = 0) :
    ∃ i ∈ range m, (∑ j ∈ range k, (a i j + b i (j+1)^2)) ≤ budget x k := by
  have pos : 0 < m := Nat.pos_of_ne_zero (by intro eq; simp [eq] at hm)
  have hs (j : ℕ) : ∑ i ∈ range m, b i j ^ 2 ≤ m * cap x j := by
    induction j with
    | zero => simp [hz, cap]
    | succ j ih =>
      have hh := sum_le_sum (s := range m) (fun i _ => hb i j)
      rw [sum_add_distrib, ← mul_sum, ← mul_sum] at hh
      rw [cap]
      linarith only [hh, ih, sum_a a b e m x j hx hm he ha ih]
  have total : (∑ i ∈ range m, ∑ j ∈ range k, (a i j + b i (j+1)^2)) ≤ m * budget x k := by
    rw [sum_comm, budget, mul_sum]
    apply sum_le_sum
    intro j _
    rw [sum_add_distrib, mul_add]
    exact add_le_add (sum_a a b e m x j hx hm he ha (hs j)) (hs (j+1))
  by_contra! h
  have strict := sum_lt_sum_of_nonempty (nonempty_range_iff.mpr pos.ne') h
  rw [sum_const, card_range, nsmul_eq_mul] at strict
  exact (not_lt_of_ge total) strict

#print axioms short_move
#print axioms budget_cont
end
end Forecasts
