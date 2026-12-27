import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace AffineOrbits

open Finset

variable {X S I J R : Type} [Fintype X] [Fintype S] [Fintype I] [Fintype J] [Fintype R]

def eval (q f : X → ℝ) : ℝ := ∑ x, q x * f x

theorem evalSum (q : X → ℝ) (f : I → X → ℝ) :
    eval q (fun x => ∑ i, f i x) = ∑ i, eval q (f i) := by
  unfold eval
  simp only [Finset.mul_sum]
  rw [Finset.sum_comm]

/-- A signed test has the same value as a local probability test
on any function whose expansion uses only agreed characters. -/
theorem localNonneg (q p f : X → ℝ) (a : S → ℝ) (chi : S → X → ℝ)
    (hp : ∀ x, 0 ≤ p x) (hf : ∀ x, 0 ≤ f x)
    (hexp : ∀ x, f x = ∑ s, a s * chi s x)
    (hagree : ∀ s, a s ≠ 0 → eval q (chi s) = eval p (chi s)) :
    0 ≤ eval q f := by
  have expansion (w : X → ℝ) : eval w f = ∑ s, a s * eval w (chi s) := by
    rw [show f = fun x => ∑ s, a s * chi s x from funext hexp]
    rw [evalSum w (fun s x => a s * chi s x)]
    apply Finset.sum_congr rfl
    intro s _
    unfold eval
    simp only [Finset.mul_sum, mul_left_comm (a s)]
  have same : eval q f = eval p f := by
    rw [expansion, expansion]
    apply Finset.sum_congr rfl
    intro s _
    by_cases h : a s = 0
    · simp [h]
    · rw [hagree s h]
  rw [same]
  exact Finset.sum_nonneg (fun x _ => mul_nonneg (hp x) (hf x))

/-- Test the entire decomposition at once. Every output with positive
price has zero disagreement under the signed test. -/
theorem force (q : X → ℝ) (inputs : I → X → ℝ) (outputs : J → X → ℝ)
    (parts : R → X → ℝ) (price : ℝ) (hprice : 0 < price)
    (eqn : ∀ x, ∑ i, inputs i x =
      (∑ r, parts r x) + price * ∑ j, outputs j x)
    (hi : ∀ i, eval q (inputs i) = 0)
    (hp : ∀ r, 0 ≤ eval q (parts r)) (ho : ∀ j, 0 ≤ eval q (outputs j)) :
    ∀ j, eval q (outputs j) = 0 := by
  have hsum : (∑ i, eval q (inputs i)) =
      (∑ r, eval q (parts r)) + price * ∑ j, eval q (outputs j) := by
    rw [← evalSum, ← evalSum, ← evalSum]
    unfold eval
    simp only [eqn, mul_add, Finset.sum_add_distrib, Finset.mul_sum, mul_left_comm price]
  have l : ∑ i, eval q (inputs i) = 0 := Finset.sum_eq_zero (fun i _ => hi i)
  have s : 0 ≤ ∑ r, eval q (parts r) := Finset.sum_nonneg (fun r _ => hp r)
  intro j
  have hle : eval q (outputs j) ≤ ∑ k, eval q (outputs k) :=
    Finset.single_le_sum (f := fun k => eval q (outputs k)) (fun k _ => ho k)
      (Finset.mem_univ j)
  exact le_antisymm (le_trans hle (le_of_mul_le_mul_left (by linarith) hprice)) (ho j)

#print axioms localNonneg
#print axioms evalSum
#print axioms force
end AffineOrbits
