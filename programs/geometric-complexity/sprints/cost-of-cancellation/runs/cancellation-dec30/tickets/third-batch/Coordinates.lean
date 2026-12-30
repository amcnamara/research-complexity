import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace BatchCoordinates

open Finset

/-- Count occurrences of one raw price in one parent's output coordinates.
Disjoint extraction sets preserve the bound when forming one child.
There is no disjointness assumption between different children. -/
theorem occurrences {ι κ : Type} [Fintype ι] [Fintype κ] [DecidableEq ι]
    (r : ι → ℕ) (G : κ → Finset ι) (h : ∑ i, r i ≤ 1)
    (disj : (↑(univ : Finset κ) : Set κ).PairwiseDisjoint G) :
    ∑ j, ∑ i ∈ G j, r i ≤ 1 := by
  rw [← sum_biUnion disj]
  exact (sum_le_sum_of_subset (subset_univ _)).trans h

variable {X V Y U A E : Type}
  [AddCommGroup X] [Module ℝ X] [AddCommGroup V] [Module ℝ V]
  [AddCommGroup Y] [Module ℝ Y] [AddCommGroup U] [Module ℝ U]
  [AddCommGroup A] [Module ℝ A] [AddCommGroup E] [Module ℝ E]

/-- From surjectivity on current prices pass to surjectivity with the
frozen raw rows, new observation rows and discarded positions imposed. -/
theorem rawRange (F : X →ₗ[ℝ] U) (Q : X →ₗ[ℝ] V) (J : V →ₗ[ℝ] X)
    (R : X →ₗ[ℝ] A) (Z : V →ₗ[ℝ] E) (G : V →ₗ[ℝ] Y)
    (frozen : ∀ w, F (J w) = 0) (live : ∀ w, Q (J w) = w)
    (full : ∀ y, ∃ w, R (J w) = 0 ∧ Z w = 0 ∧ G w = y) :
    ∀ y, ∃ x, F x = 0 ∧ R x = 0 ∧ Z (Q x) = 0 ∧ G (Q x) = y := by
  intro y
  obtain ⟨w, hw, hz, hy⟩ := full y
  exact ⟨J w, frozen w, hw, by rw [live, hz], by rw [live, hy]⟩

/-- A new section K in the original space is compatible with the old
substitution. One scalar q clears the section for every child. -/
theorem lift (F : X →ₗ[ℝ] U) (Q : X →ₗ[ℝ] V) (J : V →ₗ[ℝ] X)
    (R : X →ₗ[ℝ] A) (Z : V →ₗ[ℝ] E) (G : V →ₗ[ℝ] Y) (K : Y →ₗ[ℝ] X)
    (split : ∀ x, F x = 0 → J (Q x) = x)
    (new : ∀ y, F (K y) = 0 ∧ R (K y) = 0 ∧ Z (Q (K y)) = 0 ∧ G (Q (K y)) = y)
    (q σ : ℝ) (y : Y) (u : V) (x : X) :
    let w := Q (q • K y)
    R (J w) = 0 ∧ Z w = 0 ∧ G w = q • y ∧
      x + σ • J (u + w) = (x + σ • J u) + (σ*q) • K y := by
  obtain ⟨hf, hr, hz, hg⟩ := new y
  dsimp only
  simp only [map_smul, split _ hf, hr, hz, hg, smul_zero, map_add, smul_add, mul_smul,
    add_assoc, and_self]

/-- Sum one-execution dimension debits over an arbitrary number of
nonfinal steps. A debit can include all ordinary losses and batch ranks. -/
theorem telescope (dim cost : ℕ → ℕ) (p : ℕ)
    (step : ∀ i < p, dim i ≤ cost i + dim (i+1)) :
    dim 0 ≤ (∑ i ∈ range p, cost i) + dim p := by
  induction p with
  | zero => simp
  | succ p ih =>
    have prev := ih (fun i hi => step i (by omega))
    have last := step p (by omega)
    rw [sum_range_succ]
    omega

#print axioms occurrences
#print axioms rawRange
#print axioms lift
#print axioms telescope
end BatchCoordinates
