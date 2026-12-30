import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! P indexes unordered block pairs. Each has B formal coordinates.
W carries all exceptional columns, V the internal slot coefficients.
Only block pairs visible in ker F require an independent price direction. -/
namespace RankCharge
open Module Finset

variable {P B V W : Type*} [Fintype P] [Fintype B]
variable [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
variable [AddCommGroup W] [Module ℝ W] [FiniteDimensional ℝ W]

theorem dualCount (u : P → V)
    (read : ∀ i, ∃ l : V →ₗ[ℝ] ℝ, l (u i) ≠ 0 ∧ ∀ j, j ≠ i → l (u j) = 0) :
    Fintype.card P ≤ finrank ℝ V := by
  classical
  have lin : LinearIndependent ℝ u := by
    rw [Fintype.linearIndependent_iff]
    intro a ha i
    obtain ⟨l, nonzero, off⟩ := read i
    have h := congrArg l ha
    rw [map_sum, map_zero, sum_eq_single i] at h
    · rw [map_smul, smul_eq_mul] at h
      exact (mul_eq_zero.mp h).resolve_right nonzero
    · intro j _ ne
      rw [map_smul, off j ne, smul_zero]
    · simp
  exact lin.fintype_card_le_finrank

/-- One measurement F, together with the restriction to live pairs,
is injective on the whole space of formal changes. -/
theorem charge (F : (P → B → ℝ) →ₗ[ℝ] W) (u : P → V)
    (read : ∀ x, F x = 0 → ∀ i, x i ≠ 0 →
      ∃ l : V →ₗ[ℝ] ℝ, l (u i) ≠ 0 ∧ ∀ j, j ≠ i → l (u j) = 0) :
    Fintype.card P * Fintype.card B ≤
      finrank ℝ W + finrank ℝ V * Fintype.card B := by
  classical
  let live (i : P) := ∃ x, F x = 0 ∧ x i ≠ 0
  have bound : Fintype.card (Subtype live) ≤ finrank ℝ V := by
    apply dualCount (fun i : Subtype live => u i.val)
    intro i
    obtain ⟨x, fx, nz⟩ := i.property
    obtain ⟨l, pos, off⟩ := read x fx i.val nz
    exact ⟨l, pos, fun j ne => off j.val (fun e => ne (Subtype.ext e))⟩
  let keep : (P → B → ℝ) →ₗ[ℝ] (Subtype live → B → ℝ) :=
    { toFun := fun x i => x i.val
      map_add' := by intros; rfl
      map_smul' := by intros; rfl }
  have inj : Function.Injective (F.prod keep) := by
    intro x y eq
    have fx : F (x - y) = 0 := by
      rw [map_sub, sub_eq_zero]
      exact congrArg Prod.fst eq
    have ky : keep x = keep y := congrArg Prod.snd eq
    funext i
    by_contra ne
    have a : live i := ⟨x-y, fx, by rw [Pi.sub_apply]; exact sub_ne_zero.mpr ne⟩
    exact ne (congrFun ky ⟨i, a⟩)
  have h := LinearMap.finrank_le_finrank_of_injective inj
  simp only [finrank_prod, finrank_pi_fintype, finrank_pi,
    sum_const, card_univ, smul_eq_mul, finrank_self, mul_one] at h
  exact h.trans (Nat.add_le_add_left (Nat.mul_le_mul_right _ bound) _)

variable [DecidableEq P]

/-- The coefficient vector is evaluated only at a base point and a
one-coordinate step per pair. The reading functional can depend on
both the kernel vector and the chosen pair. -/
theorem steps (F : (P → B → ℝ) →ₗ[ℝ] W) (base : V) (next : P → V)
    (t : P → ℝ) (ε : ℝ) (he : ε ≠ 0)
    (observed : ∀ x, F x = 0 → ∀ i, x i ≠ 0 →
      ∃ (l : V →ₗ[ℝ] ℝ) (b : ℝ), b ≠ 0 ∧ l base = 2*(t i+2)*b ∧
        ∀ j, l (next j) = 2*((t i + if j = i then ε else 0)+2)*b) :
    Fintype.card P * Fintype.card B ≤
      finrank ℝ W + finrank ℝ V * Fintype.card B := by
  apply charge F (fun j => next j - base)
  intro x fx i nz
  obtain ⟨l,b,hb,g,h⟩ := observed x fx i nz
  refine ⟨l, ?_, ?_⟩
  · rw [map_sub, h, if_pos rfl, g]
    convert mul_ne_zero (mul_ne_zero (two_ne_zero : (2:ℝ) ≠ 0) he) hb using 1
    ring
  · intro j ji
    rw [map_sub, h, if_neg ji, g, add_zero, sub_self]

#print axioms dualCount
#print axioms charge
#print axioms steps

end RankCharge
