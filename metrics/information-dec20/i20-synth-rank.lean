import Mathlib.Algebra.Module.Basic
import Mathlib.Data.Real.Basic

/-! The same quotient must be used for every lift in the hypothesis.
The cone of admissible operations is closed under positive rescaling.
No semidefinite representability or stationarity theorem is assumed here. -/
namespace RankQuotient

variable {E V : Type} [AddCommGroup V] [Module ℝ V]

def induced (L : E → V) (A : (E → E) → Prop) (T : V → V) :=
  ∃ S, A S ∧ ∀ x, L (S x) = T (L x)

/-- Test only the first branch of each admissible binary instrument.
The ambient class B can restrict to linear endomorphisms. -/
theorem fixed_quotient (L : E → V) (A : (E → E) → Prop)
    (P : E → Prop) (C : V → Prop) (B first : (V → V) → Prop)
    (onto : ∀ y, C y → ∃ x, P x ∧ L x = y)
    (into : ∀ x, P x → C (L x))
    (positive : ∀ S, A S → ∀ x, P x → P (S x))
    (rescale : ∀ T, induced L A T → ∀ c : ℝ, 0 < c →
      induced L A (fun x => c • T x))
    (complete : ∀ T, B T → (∀ y, C y → C (T y)) →
      ∃ c : ℝ, 0 < c ∧ first (fun x => c • T x))
    (universal : ∀ U, first U → induced L A U)
    (T : V → V) (hT : B T) :
    induced L A T ↔ ∀ y, C y → C (T y) := by
  constructor
  · rintro ⟨S, hS, eq⟩ y hy
    obtain ⟨x, hx, rfl⟩ := onto y hy
    rw [← eq]
    exact into _ (positive S hS x hx)
  · intro h
    obtain ⟨c, hc, hf⟩ := complete T hT h
    have h' := rescale _ (universal _ hf) c⁻¹ (inv_pos.mpr hc)
    simpa only [smul_smul, inv_mul_cancel₀ hc.ne', one_smul] using h'

#print axioms fixed_quotient
end RankQuotient
