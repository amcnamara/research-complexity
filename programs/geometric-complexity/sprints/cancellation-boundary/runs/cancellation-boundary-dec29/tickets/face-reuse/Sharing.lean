import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic.Linarith

/-! Rank charged to the inequalities and the blocks without a local old
neighborhood. All directions are centered at one average of maximizers. -/
namespace SharedSections

open LinearMap Module

variable {V A B I : Type*}
variable [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
variable [AddCommGroup A] [Module ℝ A] [FiniteDimensional ℝ A]
variable [AddCommGroup B] [Module ℝ B] [FiniteDimensional ℝ B]

theorem charge (C : Set V) (t : V →ₗ[ℝ] (I → ℝ)) (f : V →ₗ[ℝ] ℝ)
    (rows : V →ₗ[ℝ] A) (missing : V →ₗ[ℝ] B)
    (moves : ∀ v, rows v = 0 → missing v = 0 →
        ∃ s : ℝ, 0 < s ∧ s • v ∈ C ∧ -(s • v) ∈ C)
    (support : ∀ v ∈ C, f v ≤ 0)
    (tilt : ∀ i : I, ∃ e : ℝ, 0 < e ∧ ∀ v ∈ C, f v + e * t v i ≤ 0) :
    finrank ℝ (range t) ≤ finrank ℝ A + finrank ℝ B := by
  let g := rows.prod missing
  have h : ker g ≤ ker t := by
    intro v hv
    have hg := mem_ker.mp hv
    have hr : rows v = 0 := congrArg Prod.fst hg
    have hm : missing v = 0 := congrArg Prod.snd hg
    obtain ⟨s, hs, hp, hn⟩ := moves v hr hm
    have hz : f (s • v) = 0 := by
      have ha := support _ hp
      have hb := support _ hn
      rw [map_neg] at hb
      exact le_antisymm ha (neg_nonpos.mp hb)
    apply mem_ker.mpr
    funext i
    obtain ⟨e, he, bound⟩ := tilt i
    have ha := bound _ hp
    have hb := bound _ hn
    rw [map_neg, map_neg, Pi.neg_apply, hz] at hb
    rw [hz] at ha
    have hprod : e * t (s • v) i = 0 := by linarith
    rw [map_smul, Pi.smul_apply, smul_eq_mul] at hprod
    exact (mul_eq_zero.mp ((mul_eq_zero.mp hprod).resolve_left he.ne')).resolve_left hs.ne'
  have h1 := Submodule.finrank_mono h
  have h2 := g.finrank_range_add_finrank_ker
  have h3 := t.finrank_range_add_finrank_ker
  have h4 := (range g).finrank_le
  rw [Module.finrank_prod] at h4
  omega

#print axioms charge

end SharedSections
