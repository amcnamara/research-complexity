import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Profiles
open Finset

/-- Internal core deficits and internal spare edges have fixed sum. -/
theorem defect (p d x a b y : ℕ) (core : 2 * (p - d) + x = 2 * (p - a) + y)
    (spare : x = 2 * b + y) (hd : d ≤ p) (ha : a ≤ p) :
    a + b = d := by
  omega

/-- A private row of internal deficiency d can only have d cross links.
    At most twice the deficit is then lost from the nominally full block. -/
theorem fullBlock (a b d priv sp lost : ℕ)
    (h : a + b = d) (privateSum : priv ≤ 2 * a)
    (spareSum : sp ≤ 2 * b) (count : lost ≤ priv + sp) :
    lost ≤ 2 * d := by
  omega

/-- Compare a law with point mass at most 1/Q on an exceptional
    subset with counting measure on the whole fibre. -/
theorem compare {Y : Type} (bad allY : Finset Y) (f : Y → ℝ)
    (Q R u : ℝ) (hQ : 0 < Q) (hu : 0 ≤ u)
    (atoms : ∀ y ∈ bad, Q * f y ≤ 1)
    (few : (bad.card : ℝ) ≤ u * allY.card)
    (cover : (allY.card : ℝ) ≤ R * Q) :
    ∑ y ∈ bad, f y ≤ R * u := by
  apply le_of_mul_le_mul_left _ hQ
  rw [mul_sum]
  calc
    _ ≤ ∑ _y ∈ bad, (1 : ℝ) := sum_le_sum atoms
    _ = (bad.card : ℝ) := by simp
    _ ≤ u * allY.card := few
    _ ≤ u * (R * Q) := mul_le_mul_of_nonneg_left cover hu
    _ = Q * (R * u) := by ac_rfl

/-- Degree filtering after hiding at most one edge at a vertex.
    On a separated profile it selects precisely the core. -/
theorem filterGap (K high seen : ℕ) (hdrop : high ≤ seen + 1) (sub : seen ≤ high)
    (gap : high + 2 < K ∨ K ≤ high + 1) :
    K ≤ seen + 2 ↔ K ≤ high + 1 := by
  omega

#print axioms defect
#print axioms fullBlock
#print axioms compare
#print axioms filterGap
end Profiles
