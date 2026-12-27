import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.Field.ZMod
import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Data.Fintype.BigOperators

/-! A local affine system with no solution has a Bob cover.
Coefficients are embedded in the direct sum of the equation spaces.
The endpoint decomposition and the even-boundary property are explicit premises. -/

namespace Escape
open Finset
abbrev Bit := ZMod 2

variable {W : Type} [AddCommGroup W] [Module Bit W]
variable {V E : Type} [Fintype V] [Fintype E]

def combine (col : E → W) : (E → Bit) →ₗ[Bit] W where
  toFun x := ∑ e, x e • col e
  map_add' x y := by simp [add_smul, sum_add_distrib]
  map_smul' a x := by simp [smul_sum, mul_smul]

theorem separate (col : E → W) (rhs : W)
    (bad : ¬ ∃ x : E → Bit, (∑ e, x e • col e) = rhs) :
    ∃ φ : W →ₗ[Bit] Bit, φ rhs = 1 ∧ ∀ e, φ (col e) = 0 := by
  classical
  have h : rhs ∉ LinearMap.range (combine col) := bad
  obtain ⟨φ, hn, hz⟩ := Submodule.exists_dual_map_eq_bot_of_nmem h inferInstance
  refine ⟨φ, (show ∀ a : Bit, a ≠ 0 → a = 1 by decide) _ hn, ?_⟩
  intro e
  have hc : col e ∈ LinearMap.range (combine col) := by
    refine ⟨fun i => if i = e then 1 else 0, ?_⟩
    simp [combine, ite_smul]
  have hh : φ (col e) ∈ (LinearMap.range (combine col)).map φ :=
    ⟨_, hc, rfl⟩
  rwa [hz, Submodule.mem_bot] at hh

/-- The variables inside a vertex word are the edge addresses. Only incident
coordinates are read. An enabled tuple satisfies the equations at its vertex. -/
theorem affine_cover
    (star : V → Finset E) (left right : E → V)
    (ends : ∀ w e, e ∈ star w → w = left e ∨ w = right e)
    (even : ∀ t : V → Bit, ∑ w, t w = 0 →
      ∃ p : E → Bit, ∀ w, ∑ e ∈ star w, p e = t w)
    (c : V → Bit) (odd : ∑ w, c w = 1)
    (A : V → E → W) (b : V → W)
    (bad : ¬ ∃ x : E → Bit,
       (∑ e, x e • (A (left e) e + A (right e) e)) = ∑ w, b w) :
    ∃ B : E → Bit → Bit, ∀ w (a : E → Bit),
      (∑ e ∈ star w, a e • A w e) = b w →
      (∑ e ∈ star w, B e (a e)) = c w := by
  obtain ⟨φ, hr, he⟩ :=
    separate (fun e => A (left e) e + A (right e) e) (∑ w, b w) bad
  have matchEnds (w : V) (e : E) (h : e ∈ star w) :
      φ (A (left e) e) = φ (A w e) := by
    rcases ends w e h with rfl | rfl
    · rfl
    · have eq := he e
      rw [map_add] at eq
      exact (show ∀ x y : Bit, x + y = 0 → x = y by decide) _ _ eq
  have total : ∑ w, (c w - φ (b w)) = 0 := by
    rw [sum_sub_distrib, odd, ← map_sum, hr, sub_self]
  obtain ⟨p, hp⟩ := even _ total
  refine ⟨fun e j => p e + j * φ (A (left e) e), ?_⟩
  intro w a ha
  have value : ∑ e ∈ star w, a e * φ (A (left e) e) = φ (b w) := by
    rw [← ha, map_sum]
    refine sum_congr rfl fun e h => ?_
    rw [map_smul, matchEnds w e h]
    rfl
  rw [sum_add_distrib, hp, value, sub_add_cancel]

/-- Equality on three external wires expanded at the three taps of a cycle.
Any even external coefficient pattern admits internal coefficients such that
each tap equation is nonzero. All triples here are coefficient bits. -/
theorem triangle :
    ∀ a b c : Bool, (a ^^ b ^^ c) = false →
    ∃ i j k : Bool,
      (a ^^ i ^^ k) = false ∧ (b ^^ j ^^ i) = false ∧ (c ^^ k ^^ j) = false ∧
      (a || i || k) = true ∧ (b || j || i) = true ∧ (c || k || j) = true := by
  decide

#print axioms separate
#print axioms affine_cover
#print axioms triangle
end Escape
