import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/- A matrix is a family of real vector columns. -/
namespace IrRedesign

open Module Finset

/-- When every suffix in X has a substitute with columns in P, a source
outside P costs dim X in addition to all previously paid columns. -/
theorem newColumns {V J : Type*} [AddCommGroup V] [Module ℝ V]
    [FiniteDimensional ℝ V] [Fintype J]
    (L : Submodule ℝ (J → V)) (P : Submodule ℝ V) (s : V) (fresh : s ∉ P)
    (old : Submodule ℝ L) (spent : ∀ a ∈ old, ∀ j : J, a.val j ∈ P)
    (X : Submodule ℝ (J → ℝ))
    (lift : ∀ x ∈ X, ∃ y : J → V, (∀ j, y j ∈ P) ∧ (fun j => x j • s - y j) ∈ L) :
    finrank ℝ X + finrank ℝ old ≤ finrank ℝ L := by
  obtain ⟨f, h, hf⟩ := Submodule.exists_dual_map_eq_bot_of_nmem fresh inferInstance
  have van : ∀ v ∈ P, f v = 0 := by
    intro v hv
    apply (Submodule.mem_bot ℝ).mp
    rw [← hf]
    exact ⟨v, hv, rfl⟩
  let read : L →ₗ[ℝ] (J → ℝ) :=
    { toFun := fun a j => f (a.val j) / f s
      map_add' := by
        intro a b
        ext j
        change f (a.val j + b.val j) / f s = _ + _
        rw [map_add, add_div]
      map_smul' := by
        intro c a
        ext j
        change f (c • a.val j) / f s = c * (f (a.val j) / f s)
        rw [map_smul, smul_eq_mul, mul_div_assoc] }
  have left : X ≤ LinearMap.range read := by
    intro x hx
    obtain ⟨y, support, hy⟩ := lift x hx
    refine ⟨⟨_, hy⟩, ?_⟩
    funext j
    change f (x j • s - y j) / f s = x j
    rw [map_sub, map_smul, van _ (support j), sub_zero,
      smul_eq_mul, mul_div_cancel_right₀ _ h]
  have right : old ≤ LinearMap.ker read := by
    intro a ha
    apply LinearMap.mem_ker.mpr
    funext j
    change f (a.val j) / f s = 0
    rw [van _ (spent a ha j), zero_div]
  exact (Nat.add_le_add (Submodule.finrank_mono left) (Submodule.finrank_mono right)).trans_eq
    read.finrank_range_add_finrank_ker

/-- Clear the denominator before specializing all factors except one.
The set of high slots can differ from column to column. -/
theorem isolate {I : Type*} [DecidableEq I] (all high : Finset I)
    (i : I) (mem : i ∈ all) (a b : ℝ) :
    let w := fun j => if j = i then (2 : ℝ) else 1
    let r := ∏ j ∈ all, w j
    let g := ∏ j ∈ high, w j
    (r - g) * a + (g - 1) * b = if i ∈ high then b else a := by
  dsimp
  rw [Finset.prod_ite_eq' all i, Finset.prod_ite_eq' high i, if_pos mem]
  split <;> norm_num

#print axioms newColumns
#print axioms isolate
end IrRedesign
