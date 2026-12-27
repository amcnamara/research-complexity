import Mathlib.FieldTheory.Finiteness
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Algebra.Order.BigOperators.Expect
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp

/-! The difference of two certificates on a fixed leaf is a linear
function of the observer's uniform vectors. Count its zero probability
by the functionals annihilating its range, including the zero functional. -/

noncomputable section
open Finset Module
open scoped BigOperators Classical
namespace Certificate
variable {K Y W : Type} [Field K] [Fintype K]
    [AddCommGroup Y] [Module K Y] [Fintype Y] [FiniteDimensional K Y]
    [AddCommGroup W] [Module K W] [Fintype W] [FiniteDimensional K W]
    [Fintype (Dual K W)]

private theorem count (f : Y →ₗ[K] W) :
    Fintype.card W * Fintype.card (LinearMap.ker f) =
    Fintype.card (LinearMap.range f).dualAnnihilator * Fintype.card Y := by
  rw [Module.card_eq_pow_finrank (K := K) (V := W),
    Module.card_eq_pow_finrank (K := K) (V := LinearMap.ker f),
    Module.card_eq_pow_finrank (K := K) (V := (LinearMap.range f).dualAnnihilator),
    Module.card_eq_pow_finrank (K := K) (V := Y),
    ← pow_add, ← pow_add,
    ← Subspace.finrank_add_finrank_dualAnnihilator_eq (LinearMap.range f),
    ← f.finrank_range_add_finrank_ker]
  ac_rfl

private theorem indicators {V : Type} [Fintype V] (A : Set V) [Fintype A] :
    (∑ v, if v ∈ A then (1 : ℝ) else 0) = Fintype.card A := by
  rw [← sum_filter, sum_const, nsmul_eq_mul, mul_one]
  exact congrArg Nat.cast (Fintype.card_subtype (fun v => v ∈ A)).symm

theorem rankIdentity (f : Y →ₗ[K] W) :
    (Fintype.card W : ℝ) * (𝔼 y, if f y = 0 then (1 : ℝ) else 0) =
      1 + ∑ l : {l : Dual K W // l ≠ 0},
        if ∀ y, l.val (f y) = 0 then (1 : ℝ) else 0 := by
  let A := (LinearMap.range f).dualAnnihilator
  let a (l : Dual K W) : ℝ := if l ∈ (A : Set (Dual K W)) then 1 else 0
  have b : (∑ l, a l) = 1 + ∑ l : {l : Dual K W // l ≠ 0},
      if ∀ y, l.val (f y) = 0 then (1 : ℝ) else 0 := by
    rw [← Fintype.sum_subtype_add_sum_subtype (fun l => l = 0)]
    refine congrArg₂ (· + ·) ?_ ?_
    · have eq (l : {l : Dual K W // l = 0}) : a l.val = 1 := by
        simp [l.property, a]
      simp_rw [eq]
      simp
    refine sum_congr rfl fun l _ => ?_
    have h : l.val ∈ (A : Set (Dual K W)) ↔ ∀ y, l.val (f y) = 0 := by
      change l.val ∈ (LinearMap.range f).dualAnnihilator ↔ _
      rw [Submodule.mem_dualAnnihilator]
      exact ⟨fun g y => g _ ⟨y,rfl⟩, fun g _ ⟨y,e⟩ => e ▸ g y⟩
    simp only [a, h]
  have c : (∑ y, if f y = 0 then (1 : ℝ) else 0) =
      Fintype.card (LinearMap.ker f) := by
    simpa using indicators (LinearMap.ker f : Set Y)
  rw [← b, Fintype.expect_eq_sum_div_card, c, ← mul_div_assoc]
  change _ = ∑ l, if l ∈ (A : Set (Dual K W)) then (1 : ℝ) else 0
  rw [indicators, div_eq_iff (by exact_mod_cast Fintype.card_ne_zero)]
  exact_mod_cast count f

#print axioms rankIdentity
end Certificate
