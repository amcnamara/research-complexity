import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- On the two sides the same nonnegative sums of redundant rows are admissible.
   The second single coordinate forces both extra word coefficients to zero. -/
namespace WallSwitch
open Finset

theorem extra {b c : ℝ} (hb : 0 ≤ b) (hc : 0 ≤ c) (h : -b-c = 0) :
    b = 0 ∧ c = 0 := by
  constructor <;> linarith

theorem aggregate {I : Type*} [Fintype I] (weights m c : I → ℝ)
    (hw : ∀ i, 0 ≤ weights i) (hm : ∀ i, 0 ≤ m i) (hc : ∀ i, 0 ≤ c i)
    (F d : ℝ) :
    let f := ∑ i, weights i * m i
    let z := ∑ i, weights i * c i
    0 ≤ f ∧ 0 ≤ z ∧ ∑ i, weights i * (m i * F + c i * d) = f * F + z * d := by
  dsimp
  refine ⟨sum_nonneg fun i _ => mul_nonneg (hw i) (hm i),
    sum_nonneg fun i _ => mul_nonneg (hw i) (hc i), ?_⟩
  simp only [mul_add, sum_add_distrib, sum_mul, mul_assoc]

theorem forced {a f z a' f' z' : ℝ}
    (ha : 0 ≤ a) (hz : 0 ≤ z) (hz' : 0 ≤ z')
    (hα : a+f = 1) (hd : a+z = 0)
    (hα' : a'+f' = 1) (hd' : 2*f'+z' = 1) :
    a = 0 ∧ f = 1 ∧ z = 0 ∧ 1/2 ≤ a' ∧ ¬(0 < a ↔ 0 < a') := by
  refine ⟨by linarith, by linarith, by linarith, by linarith, ?_⟩
  intro h
  have := h.mpr (by linarith)
  linarith

theorem feasible (A d : ℝ) : A + d = (1/2 : ℝ)*A + (1/2)*(A+2*d) := by
  linarith

#print axioms extra
#print axioms aggregate
#print axioms forced
#print axioms feasible
end WallSwitch
