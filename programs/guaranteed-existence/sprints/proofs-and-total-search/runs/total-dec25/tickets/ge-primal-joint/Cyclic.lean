import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace CyclicProof
open Finset
variable {I : Type*}

/-- If the orbit of every position is the entire line, a nonconstant
    binary word has a descent from true to false. -/
theorem descent (s : I → I) (moves : ∀ i j, ∃ t : ℕ, s^[t] i = j)
    (x : I → Prop) (hit : ∃ i, x i) (gap : ∃ j, ¬ x j) :
    ∃ i, x i ∧ ¬ x (s i) := by
  by_contra no
  have step (i : I) (hi : x i) : x (s i) := by
    by_contra fail
    exact no ⟨i, hi, fail⟩
  obtain ⟨i, hi⟩ := hit
  obtain ⟨j, hj⟩ := gap
  obtain ⟨t, e⟩ := moves i j
  have all (n : ℕ) : x (s^[n] i) := by
    induction n with
    | zero => exact hi
    | succ n ih => rw [Function.iterate_succ_apply']; exact step _ ih
  exact hj (e ▸ all t)

/-- Two adjacent descent events have zero product. -/
theorem neighbors (a b c : ℤ) (bit : b*b = b) :
    (a*(1-b))*(b*(1-c)) = 0 := by
  calc
    _ = a * (b - b*b) * (1-c) := by ring
    _ = 0 := by rw [bit]; ring

/-- The target of a signed recombination is one, conditional on the
    coset counts and the Bezout relation. -/
theorem combine (s : Finset I) (w c f : I → ℤ) (u : ℤ)
    (cost : ∀ i ∈ s, f i = c i * u)
    (unit : ∑ i ∈ s, w i * c i = 1) :
    (1-u) + ∑ i ∈ s, w i * f i = 1 := by
  have h : ∑ i ∈ s, w i * f i = (∑ i ∈ s, w i * c i)*u := by
    rw [sum_mul]
    exact sum_congr rfl fun i hi => by rw [cost i hi, mul_assoc]
  rw [h, unit]
  ring

#print axioms descent
#print axioms neighbors
#print axioms combine
end CyclicProof
