import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! One more equation for a common signed difference.
The old measurements need not be independent. -/

namespace KernelSensitivity

open Module LinearMap
noncomputable section

def mix (e d f : ℝ) : ℝ := ((1 - e) * d + (1 + e) * f) / 2

theorem samePattern (e d f : ℝ) (he : 0 ≤ e) (hd : 0 ≤ d) (hf : 0 ≤ f) :
    (1 - e) * mix 0 d f ≤ mix e d f ∧
    mix e d f ≤ (1 + e) * mix 0 d f := by
  unfold mix
  constructor <;> linarith [mul_nonneg he hd, mul_nonneg he hf]

theorem forceAll {I : Type} (j : I) (d : I → ℝ) (f t e : ℝ) (he : e ≠ 0) :
    ((∀ i, mix 0 (d i) f = t) ∧ mix e (d j) f = t) ↔
    (f = t ∧ ∀ i, d i = t) := by
  unfold mix
  constructor
  · rintro ⟨h, h'⟩
    have eq : f = d j := by
      apply sub_eq_zero.mp
      apply (mul_eq_zero.mp (show e * (f - d j) = 0 by linarith [h j])).resolve_left he
    constructor
    · linarith [h j]
    · intro i
      linarith [h j, h i]
  · rintro ⟨rfl, h⟩
    simp only [h]
    constructor
    · intro i
      ring
    · ring

/-- Old and new kernels in the original coordinates. The unchanged equations
already include the unperturbed mean of the two distinguished readings. -/
theorem loseOne {V : Type} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
    (K K' : Submodule ℝ V) (D F : V →ₗ[ℝ] ℝ) (p : V) (e : ℝ) (he : e ≠ 0)
    (avg : ∀ x ∈ K, mix 0 (D x) (F x) = 0)
    (change : ∀ x, x ∈ K' ↔ x ∈ K ∧ mix e (D x) (F x) = 0)
    (hp : p ∈ K) (value : F p = -1) :
    finrank ℝ K' + 1 = finrank ℝ K := by
  have cut : K' = K ⊓ LinearMap.ker F := by
    ext x
    rw [change, Submodule.mem_inf, LinearMap.mem_ker]
    refine and_congr_right (fun hx => ?_)
    have h := avg x hx
    constructor
    · intro h'
      exact ((forceAll () (fun _ => D x) (F x) 0 e he).mp ⟨fun _ => h, h'⟩).1
    · intro hf
      unfold mix at *
      have hd : D x = 0 := by linarith
      simp [hf, hd]
  have full : K ⊔ LinearMap.ker F = ⊤ := by
    rw [eq_top_iff]
    intro x _
    refine Submodule.mem_sup.mpr ⟨(-F x) • p, K.smul_mem _ hp,
      x - (-F x) • p, ?_, by abel⟩
    rw [LinearMap.mem_ker, map_sub, map_smul, value, smul_eq_mul]
    ring
  have nz : F ≠ 0 := by
    intro h
    rw [h, LinearMap.zero_apply] at value
    linarith
  have dim := Submodule.finrank_sup_add_finrank_inf_eq K (LinearMap.ker F)
  rw [full, finrank_top, ← cut] at dim
  have codim := Module.Dual.finrank_ker_add_one_of_ne_zero nz
  omega

#print axioms samePattern
#print axioms forceAll
#print axioms loseOne

end
end KernelSensitivity
