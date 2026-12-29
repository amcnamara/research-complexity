import Mathlib

namespace ImageGuard

variable {K V Z S : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup Z] [Module K Z] [AddCommGroup S] [Module K S]

/-- Each projected unit may be supplied on a different branch. What matters
    is that the actual span W and the destination auxiliary list E are common. -/
theorem units [FiniteDimensional K V] [FiniteDimensional K Z] {r : ℕ}
    (W : Subspace K V) (C : V →ₗ[K] (Fin r → K)) (E : Z →ₗ[K] (Fin r → K))
    (hits : ∀ i : Fin r, ∃ y ∈ W, ∃ z, C y + E z = Pi.single i 1) :
    r ≤ Module.finrank K W + Module.finrank K Z := by
  let L := (C.domRestrict W).coprod E
  have all : LinearMap.range L = ⊤ := by
    apply top_unique
    rw [← (Pi.basisFun K (Fin r)).span_eq]
    apply Submodule.span_le.mpr
    rintro _ ⟨i, rfl⟩
    obtain ⟨y, hy, z, h⟩ := hits i
    refine ⟨(⟨y, hy⟩, z), ?_⟩
    rw [Pi.basisFun_apply]
    exact h
  have e := L.finrank_range_le
  rw [all, finrank_top, Module.finrank_pi, Fintype.card_fin, Module.finrank_prod] at e
  exact e

/-- Increment on inclusion, after imposing the old zero auxiliary value.
    The identity is written with subtraction for an arbitrary field. -/
theorem correct (W : Subspace K V) (C : V →ₗ[K] S) (E : Z →ₗ[K] S)
    (A y : V) (c : Z) (R : S) :
    (y ∈ (W ⊔ (K ∙ A)) ∧ C y + E c = R) ↔
      ∃ x ∈ W, ∃ a : K, y = x + a • A ∧ C x = R - (a • C A + E c) := by
  constructor
  · rintro ⟨h, eq⟩
    obtain ⟨x, hx, v, hv, t⟩ := Submodule.mem_sup.mp h
    obtain ⟨a, rfl⟩ := Submodule.mem_span_singleton.mp hv
    refine ⟨x, hx, a, t.symm, ?_⟩
    rw [← eq, ← t, map_add, map_smul]
    abel
  · rintro ⟨x, hx, a, rfl, old⟩
    refine ⟨Submodule.mem_sup.mpr
      ⟨x, hx, a • A, Submodule.mem_span_singleton.mpr ⟨a, rfl⟩, rfl⟩, ?_⟩
    rw [map_add, map_smul, old]
    abel

/-- The separation functional can be normalized at the mark. -/
theorem miss (W : Subspace K V) (t : V) :
    t ∉ W ↔ ∃ φ : Module.Dual K V, φ ∈ W.dualAnnihilator ∧ φ t = 1 := by
  constructor
  · intro h
    rw [← Subspace.forall_mem_dualAnnihilator_apply_eq_zero_iff] at h
    push_neg at h
    obtain ⟨φ, hp, ne⟩ := h
    refine ⟨(φ t)⁻¹ • φ, W.dualAnnihilator.smul_mem _ hp, ?_⟩
    rw [LinearMap.smul_apply, smul_eq_mul, inv_mul_cancel₀ ne]
  · rintro ⟨φ, hp, e⟩ ht
    exact one_ne_zero (e.symm.trans (((Submodule.mem_dualAnnihilator φ).mp hp) t ht))

#print axioms units
#print axioms correct
#print axioms miss
end ImageGuard
