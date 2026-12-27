import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-! Deterministic part of conditioning a pivot matrix to be injective. -/
namespace MeanFlag
open Module LinearMap

variable {F V W : Type} [Field F] [AddCommGroup V] [Module F V]
    [AddCommGroup W] [Module F W] [FiniteDimensional F V] [FiniteDimensional F W]

/-- A functional separating x from every member of the chain avoiding x. -/
theorem cut (D : Finset (Submodule F V)) (base : ⊥ ∈ D)
    (chain : ∀ A ∈ D, ∀ B ∈ D, A ≤ B ∨ B ≤ A) {x : V} (hx : x ≠ 0) :
    ∃ φ : V →ₗ[F] F, φ x ≠ 0 ∧ ∀ A ∈ D, x ∉ A → ∀ v ∈ A, φ v = 0 := by
  classical
  let E := D.filter (fun A => x ∉ A)
  have nz : E.Nonempty := ⟨⊥, Finset.mem_filter.mpr ⟨base, by simpa⟩⟩
  obtain ⟨B,hB,large⟩ := E.exists_max_image (fun A => finrank F A) nz
  obtain ⟨mem,avoid⟩ := Finset.mem_filter.mp hB
  obtain ⟨φ,ne,van⟩ := Submodule.exists_dual_map_eq_bot_of_nmem avoid inferInstance
  refine ⟨φ, ne, ?_⟩
  intro A hA no v hv
  have ab : A ≤ B := by
    rcases chain A hA B mem with h|h
    · exact h
    · exact (Submodule.eq_of_le_of_finrank_le h (large A
        (Finset.mem_filter.mpr ⟨hA,no⟩))).ge
  have hh : φ v ∈ B.map φ := Submodule.mem_map.mpr ⟨v,ab hv,rfl⟩
  rwa [van, Submodule.mem_bot] at hh

/-- Enlarge all images in the flag simultaneously.
The ambient dimension assumption is forced by pivot success. -/
theorem upgrade (D : Finset (Submodule F V)) (base : ⊥ ∈ D)
    (chain : ∀ A ∈ D, ∀ B ∈ D, A ≤ B ∨ B ≤ A)
    (room : finrank F V ≤ finrank F W) (f : V →ₗ[F] W) :
    ∃ g : V →ₗ[F] W, Function.Injective g ∧ ∀ A ∈ D, A.map f ≤ A.map g := by
  classical
  by_cases inj : Function.Injective f
  · exact ⟨f,inj,fun _ _ => le_rfl⟩
  have nk : ker f ≠ ⊥ := fun h => inj (ker_eq_bot.mp h)
  obtain ⟨x,hx,nx⟩ := (Submodule.ne_bot_iff _).mp nk
  obtain ⟨φ,ne,van⟩ := cut D base chain nx
  have rk := Submodule.finrank_lt_finrank_of_lt (bot_lt_iff_ne_bot.mpr nk)
  rw [finrank_bot] at rk
  have dim := f.finrank_range_add_finrank_ker
  obtain ⟨y,hy⟩ := (range f).exists_of_finrank_lt (by omega)
  let u := f + φ.smulRight y
  have eq (v : V) : u v = f v + φ v • y := rfl
  have sub : ker u < ker f := by
    have vanishes (v : V) (hv : v ∈ ker u) : φ v = 0 := by
      rw [mem_ker, eq, add_eq_zero_iff_neg_eq] at hv
      by_contra h
      exact hy (φ v) h ⟨-v, by rw [map_neg, hv]⟩
    constructor
    · intro v hv
      have h := vanishes v hv
      apply mem_ker.mpr
      simpa only [eq,h,zero_smul,add_zero] using (show u v = 0 from hv)
    · exact fun le => ne (vanishes x (le hx))
  have lower := Submodule.finrank_lt_finrank_of_lt sub
  obtain ⟨g,hg,mono⟩ := upgrade D base chain room u
  refine ⟨g,hg,?_⟩
  intro A hA
  apply le_trans _ (mono A hA)
  rintro _ ⟨v,hv,rfl⟩
  by_cases hin : x ∈ A
  · refine ⟨v - (φ v / φ x) • x, A.sub_mem hv (A.smul_mem _ hin), ?_⟩
    simp [eq, map_sub, map_smul, mem_ker.mp hx, div_mul_cancel₀ _ ne]
  · exact ⟨v,hv,by simp [eq,van A hA hin v hv]⟩
termination_by finrank F (ker f)
decreasing_by exact lower

#print axioms cut
#print axioms upgrade
end MeanFlag
