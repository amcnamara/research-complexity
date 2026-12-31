import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Analysis.Normed.Module.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Two boundary tests for stability. Neither needs a generic image price. -/
namespace BoundaryAudit
open Finset Filter Topology

section Rays
variable {I R : Type*} [Fintype I] [DecidableEq I] [Fintype R]

/-- The two identities need only agree on the generators of the common cone.
    Dominate a disputed summand by the total outside gap on each generator. -/
theorem transfer (S : Finset I) (C : ℝ) (hc : 0 ≤ C)
    (gap : R → I → ℝ) (m : R → ℝ) (a b : I → ℝ)
    (hz : ∀ t i, 0 ≤ gap t i) (hu : ∀ t i, gap t i ≤ C)
    (hl : ∀ t i, 0 < gap t i → 1 ≤ gap t i)
    (hm : ∀ t, 0 ≤ m t) (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i)
    (he : ∀ t, ∑ i, a i * gap t i = ∑ i, b i * gap t i)
    (hs : ∀ i ∈ S, C * (∑ t, m t * (∑ j ∈ Sᶜ, gap t j)) < ∑ t, m t * gap t i)
    (h : ∃ i ∈ S, 0 < a i) : ∃ i ∈ S, 0 < b i := by
  obtain ⟨i, hi, hai⟩ := h
  by_contra hn
  push_neg at hn
  have dom (t : R) : gap t i ≤ C * (∑ j ∈ Sᶜ, gap t j) := by
    by_cases hti : 0 < gap t i
    · have pos : 0 < ∑ j, b j * gap t j := by
        rw [← he]
        exact sum_pos' (fun j _ => mul_nonneg (ha j) (hz t j))
          ⟨i, mem_univ _, mul_pos hai hti⟩
      have ho : ∃ j ∈ Sᶜ, 0 < gap t j := by
        by_contra no
        push_neg at no
        refine (not_le.mpr pos) (sum_nonpos fun j _ => ?_)
        by_cases hj : j ∈ S
        · exact mul_nonpos_of_nonpos_of_nonneg (hn j hj) (hz t j)
        · exact mul_nonpos_of_nonneg_of_nonpos (hb j) (no j (mem_compl.mpr hj))
      obtain ⟨j, hj, htj⟩ := ho
      have h1 : 1 ≤ ∑ l ∈ Sᶜ, gap t l :=
        (hl t j htj).trans (single_le_sum (fun l _ => hz t l) hj)
      exact (hu t i).trans (le_mul_of_one_le_right hc h1)
    · exact (le_of_not_gt hti).trans (mul_nonneg hc (sum_nonneg fun j _ => hz t j))
  apply not_le.mpr (hs i hi)
  rw [Finset.mul_sum]
  refine sum_le_sum fun t _ => ?_
  rw [mul_left_comm C]
  exact mul_le_mul_of_nonneg_left (dom t) (hm t)

end Rays

section Pullback
variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
  {U : Set V} {x : V}

/-- A weakly positive linear gap cannot vanish at an interior point
    without vanishing on the entire chamber, boundary included. -/
theorem collapse (hx : x ∈ interior U) (D : V →ₗ[ℝ] ℝ)
    (hs : ∀ y ∈ U, 0 ≤ D y) (ht : D x = 0) : ∀ y ∈ U, D y = 0 := by
  intro y hy
  have hf : Continuous (fun t : ℝ => x + t • (x - y)) :=
    continuous_const.add (continuous_id.smul continuous_const)
  have pre : ∀ᶠ t : ℝ in 𝓝[>] 0, x + t • (x - y) ∈ U := by
    apply (hf.continuousAt (x := 0)).tendsto.mono_left nhdsWithin_le_nhds
    simpa using mem_interior_iff_mem_nhds.mp hx
  obtain ⟨t, ht', hu⟩ := (eventually_mem_nhdsWithin.and pre).exists
  change 0 < t at ht'
  apply le_antisymm _ (hs y hy)
  by_contra! h
  have q := hs _ hu
  rw [map_add, map_smul, map_sub, ht, smul_eq_mul, zero_sub, mul_neg] at q
  linarith [mul_pos ht' h]

/-- Orient all copied comparisons according to one old chamber incident
    to the image of x. This choice works simultaneously, even at ties. -/
theorem orientations {I : Type*} (hx : x ∈ interior U) (D : I → V →ₗ[ℝ] ℝ)
    (fixed : ∀ i, (∀ y ∈ U, 0 ≤ D i y) ∨ (∀ y ∈ U, D i y ≤ 0))
    (chosen : ∀ i, 0 ≤ D i x) : ∀ i, ∀ y ∈ U, 0 ≤ D i y := by
  intro i
  rcases fixed i with h | h
  · exact h
  · have eq := le_antisymm (h x (interior_subset hx)) (chosen i)
    have he := collapse hx (-D i) (fun y hy => neg_nonneg.mpr (h y hy))
      (by simp [eq])
    intro y hy
    exact ge_of_eq (by simpa using he y hy)

end Pullback

#print axioms transfer
#print axioms collapse
#print axioms orientations
end BoundaryAudit
