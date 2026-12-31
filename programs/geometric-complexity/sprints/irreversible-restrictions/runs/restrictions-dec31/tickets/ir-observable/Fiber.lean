import Mathlib.Topology.Separation.Connected
import Mathlib.Topology.Connected.PathConnected
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Tactic.Ring

namespace IrObservable

/-- At a fixed price traverse the whole line from the old interface to
the new one. The suffix selects among finitely many affine pieces. A
single correction cancels the slope of each piece, including new ones. -/
theorem preserveScalar {I : Type*} [Finite I] (y : ℝ → ℝ) (hy : Continuous y)
    (base slope : I → ℝ) (c : ℝ)
    (select : ∀ t : ℝ, ∃ i, y t = base i + t * slope i)
    (cancel : ∀ i, slope i + c = 0) :
    y 1 + c = y 0 := by
  let f : ℝ → ℝ := fun t => y t + t * c
  have cont : Continuous f := hy.add (continuous_id.mul continuous_const)
  have fin : (Set.range f).Finite := by
    apply (Set.finite_range base).subset
    rintro _ ⟨t, rfl⟩
    obtain ⟨i, hi⟩ := select t
    refine ⟨i, ?_⟩
    dsimp [f]
    rw [hi, add_assoc, ← mul_add, cancel, mul_zero, add_zero]
  have eq : f 1 = f 0 := by
    by_contra h
    exact (isPreconnected_range cont).infinite_of_nontrivial
      ⟨f 1, Set.mem_range_self 1, f 0, Set.mem_range_self 0, h⟩ fin
  simpa [f] using eq

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

/-- Work after projection to the target and available columns. A
functional normalized on the target axis encodes one fixed solution. -/
theorem scalarAlternative (rows : Set V) (e : V) :
    e ∉ Submodule.span ℝ rows ↔
      ∃ f : Module.Dual ℝ V, f e = 1 ∧ ∀ x ∈ rows, f x = 0 := by
  constructor
  · intro h
    obtain ⟨f, he, hm⟩ := Submodule.exists_dual_map_eq_bot_of_nmem h (by infer_instance)
    refine ⟨(f e)⁻¹ • f, ?_, ?_⟩
    · simp [he]
    · intro x hx
      have hz : f x ∈ (Submodule.span ℝ rows).map f :=
        ⟨x, Submodule.subset_span hx, rfl⟩
      rw [hm, Submodule.mem_bot] at hz
      simp [hz]
  · rintro ⟨f, he, hz⟩ h
    have sub : Submodule.span ℝ rows ≤ LinearMap.ker f := Submodule.span_le.mpr hz
    have : f e = 0 := sub h
    exact one_ne_zero (he.symm.trans this)

/-- The two parent probes have the same intercept. This lifts every
child obstruction while keeping its full vector of column values. -/
theorem liftProbes (child parent : Set V)
    (rays : ∀ x ∈ child, ∃ (a : V) (t : ℝ), t ≠ 0 ∧
      a + t • x ∈ parent ∧ a + (2 * t) • x ∈ parent) :
    Submodule.span ℝ child ≤ Submodule.span ℝ parent := by
  apply Submodule.span_le.mpr
  intro x hx
  obtain ⟨a,t,ht,lo,hi⟩ := rays x hx
  have h := (Submodule.span ℝ parent).sub_mem
    (Submodule.subset_span hi) (Submodule.subset_span lo)
  rw [add_sub_add_left_eq_sub, ← sub_smul, show 2 * t - t = t by ring] at h
  simpa [smul_smul, ht] using (Submodule.span ℝ parent).smul_mem t⁻¹ h

#print axioms preserveScalar
#print axioms scalarAlternative
#print axioms liftProbes
end IrObservable
