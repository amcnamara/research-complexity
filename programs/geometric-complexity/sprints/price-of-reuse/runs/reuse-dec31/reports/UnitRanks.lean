import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Basic

/-! Finite accounting for the physical rank cut. The transversal assertion is by hand. -/
open Finset
namespace UnitRanks

/-- A list of copied recipients relaxes no cut, even if only some copies occur. -/
theorem copies (total active copies B outside value : ℕ)
    (le : copies ≤ B * active)
    (bound : value + B * active ≤ B * total + outside) :
    value + copies ≤ B * total + outside :=
  (Nat.add_le_add_left le value).trans bound

/-- With r physical recipients on the paying side of the cut, all remaining
selected edges must be covered by the outside ranks. -/
theorem cut {ι : Type} (s : Finset ι) (rank count : ι → ℕ) (B r paid : ℕ)
    (cap : paid ≤ B*r) (ind : ∀ i ∈ s, count i ≤ rank i) :
    paid + ∑ i ∈ s, count i ≤ B*r + ∑ i ∈ s, rank i :=
  Nat.add_le_add cap (sum_le_sum ind)

/-- Removing any nonempty part of an inclusion-minimal minimizing cut
strictly increases its objective. -/
theorem returned (B h c r r' : ℕ)
    (minimal : B * (h+c) + r < B * h + r') :
    B * c + r < r' := by
  rw [Nat.mul_add, Nat.add_assoc] at minimal
  exact Nat.add_lt_add_iff_left.mp minimal

/-- The contribution of a single returned row is restricted to pivotal sources. -/
theorem pivotal {ι : Type} (s : Finset ι) (before after : ι → ℕ) (P : ι → Prop)
    [DecidablePred P] (B : ℕ)
    (growth : B + ∑ i ∈ s, before i < ∑ i ∈ s, after i)
    (one : ∀ i ∈ s, after i ≤ (if P i then 1 else 0) + before i) :
    B < (s.filter P).card := by
  have aux := lt_of_lt_of_le growth (sum_le_sum one)
  rw [sum_add_distrib] at aux
  rw [← sum_filter] at aux
  simpa using aux

/-- A uniform incidence distribution on many unit rows gives the plain cut. -/
theorem guard {ι : Type} (s : Finset ι) (inside outside : ι → ℝ)
    (q B r : ℝ) (supply : ∀ i ∈ s, q ≤ inside i + outside i)
    (cap : ∑ i ∈ s, inside i ≤ B*r) :
    (s.card : ℝ) * q ≤ B*r + ∑ i ∈ s, outside i := by
  have h := sum_le_sum supply
  rw [sum_const, nsmul_eq_mul, sum_add_distrib] at h
  exact h.trans (add_le_add_right cap _)

/-- A switch between different endpoints has a unit segment payment. -/
theorem mismatch (length weight : ℝ) (span : 2 ≤ length) (current : 1 ≤ weight) :
    1 ≤ length * weight / 2 := by
  nlinarith

/-- One free split into two slack coordinates can create opposite readings. -/
theorem split (a b c d z : ℝ) :
    ((z-a) - (z-b) - (z-c) + (z-d)) = -(a-b-c+d) := by ring


/-- At a large combined reading some member has an individually
large contribution, hence unit capacity by the component bound. -/
theorem witness {ι : Type} (s : Finset ι) (z y : ι → ℝ) (N a : ℝ)
    (nn : 0 ≤ N) (card : (s.card : ℝ) ≤ a)
    (bound : ∀ i ∈ s, |z i| ≤ N * y i)
    (high : a * N < |∑ i ∈ s, z i|) :
    ∃ i ∈ s, N < |z i| ∧ 1 < y i := by
  by_contra h
  push_neg at h
  have aux : ∀ i ∈ s, |z i| ≤ N := by
    intro i hi
    by_contra! g
    have := (bound i hi).trans (mul_le_mul_of_nonneg_left (h i hi g) nn)
    linarith
  have b := (abs_sum_le_sum_abs z s).trans (sum_le_sum aux)
  rw [sum_const, nsmul_eq_mul] at b
  exact (not_lt.mpr (b.trans (mul_le_mul_of_nonneg_right card nn))) high

/-- Bounding all discarded groups coordinate by coordinate. -/
theorem dropped {ι : Type} (s : Finset ι) (z : ι → ℝ) (N a : ℝ)
    (nn : 0 ≤ N) (na : 0 ≤ a) (card : (s.card : ℝ) ≤ a)
    (small : ∀ i ∈ s, |z i| ≤ a*N) :
    |∑ i ∈ s, z i| ≤ a * (a*N) := by
  have b := (abs_sum_le_sum_abs z s).trans (sum_le_sum small)
  rw [sum_const, nsmul_eq_mul] at b
  exact b.trans (mul_le_mul_of_nonneg_right card (mul_nonneg na nn))

#print axioms witness
#print axioms dropped

#print axioms copies
#print axioms cut
#print axioms returned
#print axioms pivotal
#print axioms guard
#print axioms mismatch
#print axioms split
end UnitRanks
