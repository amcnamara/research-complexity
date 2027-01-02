import Mathlib.Algebra.Module.Submodule.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Module
import Mathlib.Tactic.Module

/-! The two realizable kinds of equivalent-encoding moves span every
    response to the real kernel of signed binary decoding. -/
namespace EquivalentCheck
open Finset
variable {V : Type*} [AddCommGroup V] [Module ℝ V]

/-- Modulo the subspace of observed moves, both unsigned fields
    must read as opposite binary scales of the first positive bit. -/
theorem scales (M : Submodule ℝ V) (p q : ℕ → V) (w : ℕ)
    (e : ∀ h, h < w → p h + q h ∈ M)
    (d : ∀ h, h + 1 < w → p (h+1) + q h - p h ∈ M)
    (h : ℕ) (hw : h < w) :
    p h - (2:ℝ)^h • p 0 ∈ M ∧ q h + (2:ℝ)^h • p 0 ∈ M := by
  have pos : p h - (2:ℝ)^h • p 0 ∈ M := by
    induction h with
    | zero => simp
    | succ h ih =>
      have h' := Nat.lt_of_succ_lt hw
      have step := M.add_mem (M.sub_mem (d h hw) (e h h'))
        (M.smul_mem (2:ℝ) (ih h'))
      rw [pow_succ]
      convert step using 1
      module
  refine ⟨pos, ?_⟩
  convert M.sub_mem (e h hw) pos using 1
  module

/-- Real input changes can be projected to a single decoded coordinate
    modulo the response span, even if they are not bit differences. -/
theorem field (M : Submodule ℝ V) (p q : ℕ → V) (u v : ℕ → ℝ) (w : ℕ)
    (e : ∀ h, h < w → p h + q h ∈ M)
    (d : ∀ h, h + 1 < w → p (h+1) + q h - p h ∈ M) :
    (∑ h ∈ range w, (u h • p h + v h • q h)) -
      (∑ h ∈ range w, (u h - v h) * 2^h) • p 0 ∈ M := by
  have dist (f : ℕ → ℝ) (n : ℕ) :
      (∑ h ∈ range n, f h) • p 0 = ∑ h ∈ range n, f h • p 0 := by
    induction n with
    | zero => simp
    | succ n ih => rw [sum_range_succ, sum_range_succ, add_smul, ih]
  rw [dist, ← sum_sub_distrib]
  apply M.sum_mem
  intro h hh
  obtain ⟨hp,hq⟩ := scales M p q w e d h (mem_range.mp hh)
  convert M.add_mem (M.smul_mem (u h) hp) (M.smul_mem (v h) hq) using 1
  module

theorem kernel {E : Type*} (edges : Finset E) (M : Submodule ℝ V)
    (p q : E → ℕ → V) (u v : E → ℕ → ℝ) (w : ℕ)
    (e : ∀ i ∈ edges, ∀ h, h < w → p i h + q i h ∈ M)
    (d : ∀ i ∈ edges, ∀ h, h + 1 < w → p i (h+1) + q i h - p i h ∈ M)
    (zero : ∀ i ∈ edges, (∑ h ∈ range w, (u i h - v i h) * 2^h) = 0) :
    (∑ i ∈ edges, ∑ h ∈ range w, (u i h • p i h + v i h • q i h)) ∈ M := by
  apply M.sum_mem
  intro i hi
  have hf := field M (p i) (q i) (u i) (v i) w (e i hi) (d i hi)
  rwa [zero i hi, zero_smul, sub_zero] at hf

#print axioms scales
#print axioms field
#print axioms kernel
end EquivalentCheck
