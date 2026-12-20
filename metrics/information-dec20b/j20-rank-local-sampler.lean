import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Module
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace LocalSampler

/-- Scalar coordinate of the replacement update, allowing the trigger
    to be a function of all earlier site flags. -/
theorem emission (trigger : Bool) (tau q d t p : ℝ) :
    (1-tau)*d + tau/q*(if trigger then (p+(2*t-p))/2 else t) =
      (1-tau)*d + tau/q*t := by
  cases trigger <;> simp

/-- A cone buffer after reserving common weight b at p. -/
theorem residual {V : Type*} [AddCommGroup V] [Module ℝ V]
    (C : V → Prop) (add : ∀ {x y}, C x → C y → C (x+y))
    (scale : ∀ {a : ℝ} {x}, 0 ≤ a → C x → C (a • x))
    (z p h : V) (b : ℝ) (hb : 0 ≤ b)
    (cap : C (z - (2*b) • p)) (inner : C (p + ((1-b)/2) • h)) :
    C (z - b • p + (1-b) • ((b/2) • h)) := by
  have hi := add cap (scale hb inner)
  rw [show z - (2*b) • p + b • (p + ((1-b)/2) • h) =
    z - b • p + (1-b) • ((b/2) • h) by module] at hi
  exact hi

open Finset

/-- Reweight the retained suffix h by each new point's own likelihood.
    m j is a normalized coordinate, v j is unnormalized. -/
theorem roll {ι : Type*} [Fintype ι] (d p m v : ι → ℝ)
    (row : ∀ j, p j * m j = v j) :
    ∑ j, (d j * p j / (∑ k, d k * p k)) * m j =
      (∑ j, d j * v j) / (∑ k, d k * p k) := by
  simp only [div_mul_eq_mul_div, mul_assoc, row]
  simp only [div_eq_mul_inv, sum_mul]

/-- On overflow keep precisely g-1 already emitted sites. -/
def waitAge (g a : ℕ) : ℕ := if a < 2*g-2 then a+1 else g-1

theorem ready (g a : ℕ) :
    g-1 ≤ (waitAge g)^[g-1] a := by
  have h : ∀ k : ℕ, k ≤ g-1 → k ≤ (waitAge g)^[k] a := by
    intro k
    induction k with
    | zero => intro _; exact Nat.zero_le _
    | succ k ih =>
      intro hk
      have hp := ih (by omega)
      rw [Function.iterate_succ_apply']
      rw [waitAge]
      split <;> omega
  exact h _ le_rfl

#print axioms emission
#print axioms residual
#print axioms roll
#print axioms ready
end LocalSampler
