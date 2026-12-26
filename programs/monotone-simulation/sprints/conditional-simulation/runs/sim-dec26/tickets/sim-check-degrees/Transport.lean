import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DegreeCheck
open Finset

/-- Lower product estimate for the high endpoint fractions and the
reciprocals of the low endpoint fractions. Empty sets are allowed. -/
theorem fraction {I : Type} (s : Finset I) (a : I → ℝ) (ε : ℝ)
    (pos : 0 ≤ ε) (small : (s.card : ℝ) * ε ≤ 1)
    (bound : ∀ i ∈ s, 1 - ε ≤ a i) :
    1 - (s.card : ℝ) * ε ≤ ∏ i ∈ s, a i := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    rw [card_insert_of_not_mem hi, Nat.cast_add, Nat.cast_one] at small ⊢
    have hc := mul_nonneg (Nat.cast_nonneg (α := ℝ) s.card) pos
    have prior := ih (by linarith) (fun j hj => bound j (mem_insert_of_mem hj))
    have here := bound i (mem_insert_self i s)
    rw [prod_insert hi]
    refine le_trans ?_ (mul_le_mul here prior (by linarith) (by linarith))
    linarith only [mul_nonneg hc pos]

/-- Work at one final vector. Each i is a tuple of raised edges.
In the auxiliary law sample that tuple first, then force its endpoints.
P0 and P1 are the two probabilities of all prescribed endpoints.
The two identities clear the denominators in the changes of measure. -/
theorem profile {I : Type} (s : Finset I) (actual aux eligible : I → ℝ)
    (P0 P1 x y good μ : ℝ)
    (hx : 0 < x) (hy : 0 < y) (hμ : 0 ≤ μ)
    (low : x ≤ P0) (high : P1 ≤ y)
    (pos : ∀ i ∈ s, 0 ≤ actual i ∧ 0 ≤ aux i)
    (room : ∀ i ∈ s, 7 * eligible i ≤ 8 * x)
    (change : ∀ i ∈ s, actual i * eligible i = aux i * P0)
    (columns : P1 * (∑ i ∈ s, aux i) = μ * good)
    (enough : 15 * y ≤ 16 * good) :
    105 * μ ≤ 128 * ∑ i ∈ s, actual i := by
  have row : ∀ i ∈ s, 7 * aux i ≤ 8 * actual i := by
    intro i hi
    apply le_of_mul_le_mul_right _ hx
    linarith only [change i hi,
      mul_le_mul_of_nonneg_left low (pos i hi).2,
      mul_le_mul_of_nonneg_left (room i hi) (pos i hi).1]
  have total := sum_le_sum row
  rw [← mul_sum, ← mul_sum] at total
  have aux0 : 0 ≤ ∑ i ∈ s, aux i := sum_nonneg fun i hi => (pos i hi).2
  have goodMass : 15 * μ ≤ 16 * ∑ i ∈ s, aux i := by
    apply le_of_mul_le_mul_right _ hy
    linarith only [columns, mul_le_mul_of_nonneg_right high aux0,
      mul_le_mul_of_nonneg_left enough hμ]
  linarith

/-- Each profile may choose a different entry after observing all labels.
Final mass and acceptance are conditional on buying a given entry.
No symmetry or independence between that entry and the profile is assumed. -/
theorem winners {D J : Type} [Fintype J] (s : Finset D)
    (μ : D → ℝ) (win : D → J) (mass hit : J → D → ℝ)
    (good : 1/2 ≤ ∑ d ∈ s, μ d)
    (positive : ∀ j d, 0 ≤ hit j d)
    (column : ∀ d ∈ s, μ d ≤ 2 * mass (win d) d)
    (proof : ∀ d ∈ s, mass (win d) d ≤ 2 * hit (win d) d) :
    1/8 ≤ ∑ j, ∑ d ∈ s, hit j d := by
  have h : ∀ d ∈ s, μ d ≤ 4 * ∑ j, hit j d := by
    intro d hd
    have one : hit (win d) d ≤ ∑ j, hit j d :=
      single_le_sum (f := fun j => hit j d) (fun j _ => positive j d) (mem_univ (win d))
    linarith only [one, column d hd, proof d hd]
  have total := sum_le_sum h
  rw [← mul_sum, sum_comm] at total
  linarith

/-- Flatten the OR of all sampled outputs, including the boundary
between successive layers. The L factor is already in copies. -/
theorem bandCost (layers d copies s : ℕ) (limit : layers ≤ d) :
    layers * copies * s + (layers * copies - 1) ≤ d * copies * (s + 1) := by
  calc
    _ ≤ layers * copies * s + layers * copies :=
      Nat.add_le_add_left (Nat.sub_le _ _) _
    _ = layers * copies * (s + 1) := by ring
    _ ≤ _ := Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ limit)

#print axioms fraction
#print axioms profile
#print axioms winners
#print axioms bandCost
end DegreeCheck
