import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Linear algebra for allocating the debit of one support-minimal split. -/

namespace PanelCharge

open Finset
variable {I : Type*} [Fintype I]

/-- Minimal positive support in the row space forces a line even among signed vectors. -/
theorem minimalLine (L : Submodule ℝ (I → ℝ)) (g : I → ℝ) (hg : g ∈ L)
    (pos : ∀ i, 0 ≤ g i) (live : ∃ i, g i ≠ 0)
    (minimal : ∀ u ∈ L, (∀ i, 0 ≤ u i) → (∀ i, g i = 0 → u i = 0) →
      (∃ i, g i ≠ 0 ∧ u i = 0) → u = 0)
    (v : I → ℝ) (hv : v ∈ L) (outside : ∀ i, g i = 0 → v i = 0) :
    ∃ a : ℝ, v = a • g := by
  classical
  let s := univ.filter fun i => g i ≠ 0
  obtain ⟨j, hj⟩ := live
  have hs : s.Nonempty := ⟨j, mem_filter.mpr ⟨mem_univ _, hj⟩⟩
  obtain ⟨t, ht, least⟩ := exists_min_image s (fun i => v i / g i) hs
  have ht' := (mem_filter.mp ht).2
  let a := v t / g t
  refine ⟨a, sub_eq_zero.mp ?_⟩
  apply minimal _ (L.sub_mem hv (L.smul_mem a hg))
  · intro i
    change 0 ≤ v i - a * g i
    by_cases h : g i = 0
    · simp [h, outside i h]
    · exact sub_nonneg.mpr ((le_div_iff₀ (lt_of_le_of_ne (pos i) (Ne.symm h))).mp
        (least i (mem_filter.mpr ⟨mem_univ _, h⟩)))
  · intro i h
    simp [h, outside i h]
  · refine ⟨t, ht', ?_⟩
    change v t - v t / g t * g t = 0
    rw [div_mul_cancel₀ _ ht', sub_self]

/-- Every zero-sum debit on the ray support comes from one change annihilating
the full row space. The coordinates off that support are unrestricted. -/
theorem redistribute (L : Submodule ℝ (I → ℝ)) (g d : I → ℝ)
    (line : ∀ v ∈ L, (∀ i, g i = 0 → v i = 0) → ∃ a : ℝ, v = a • g)
    (out : ∀ i, g i = 0 → d i = 0) (bal : ∑ i, d i = 0) :
    ∃ k : I → ℝ, (∀ v ∈ L, ∑ i, v i * k i = 0) ∧ ∀ i, g i * k i = d i := by
  classical
  let T : Submodule ℝ (I → ℝ) :=
    { carrier := {v | ∀ i, g i = 0 → v i = 0}
      zero_mem' := by intro i _; rfl
      add_mem' := by intro x y hx hy i h; simp [hx i h, hy i h]
      smul_mem' := by intro a x hx i h; simp [hx i h] }
  let f : Module.Dual ℝ (I → ℝ) :=
    { toFun := fun v => ∑ i, v i * (d i / g i)
      map_add' := by intro x y; simp [add_mul, sum_add_distrib]
      map_smul' := by intro a x; simp [mul_assoc, mul_sum] }
  have van : f g = 0 := by
    change ∑ i, g i * (d i / g i) = 0
    refine (sum_congr rfl ?_).trans bal
    intro i _
    by_cases hi : g i = 0
    · simp [hi, out i hi]
    · field_simp
  have mem : f ∈ (L ⊓ T).dualAnnihilator := by
    apply (Submodule.mem_dualAnnihilator _).mpr
    intro v hv
    obtain ⟨a, rfl⟩ := line v hv.1 hv.2
    rw [map_smul, van, smul_zero]
  rw [Subspace.dualAnnihilator_inf_eq, Submodule.mem_sup] at mem
  obtain ⟨p, hp, q, hq, eq⟩ := mem
  refine ⟨fun i => p (Pi.single i 1), ?_, ?_⟩
  · intro v hv
    have exp : (∑ i, (v i) • (Pi.single i 1 : I → ℝ)) = v := by
      refine (sum_congr rfl ?_).trans (univ_sum_single v)
      intro i _
      ext j
      by_cases h : j = i
      · subst j; simp
      · simp [Pi.single_eq_of_ne h]
    have val := (Submodule.mem_dualAnnihilator _).mp hp v hv
    rw [← exp, map_sum] at val
    simpa using val
  · intro i
    by_cases hi : g i = 0
    · simp [hi, out i hi]
    have e : (Pi.single i 1 : I → ℝ) ∈ T := by
      intro j hj
      have h : j ≠ i := by intro hij; subst j; exact hi hj
      simp [Pi.single_eq_of_ne h]
    have eqi := DFunLike.congr_fun eq (Pi.single i 1)
    rw [LinearMap.add_apply, (Submodule.mem_dualAnnihilator _).mp hq _ e, add_zero] at eqi
    change g i * p (Pi.single i 1) = d i
    rw [eqi]
    change g i * (∑ j, (Pi.single i 1 : I → ℝ) j * (d j / g j)) = d i
    rw [sum_eq_single i]
    · simp only [Pi.single_eq_same, one_mul]
      field_simp
    · intro j _ hji
      simp [Pi.single_eq_of_ne hji]
    · simp

#print axioms minimalLine
#print axioms redistribute
end PanelCharge
