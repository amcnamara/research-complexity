import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureCenter
open Finset
variable {I V : Type} [AddCommGroup V] [Module ℝ V]

/-- Take one step size against all dictionary entries. -/
theorem step (S : Finset I) (u v : I → ℝ) (hu : ∀ i, 0 ≤ u i)
    (hv : ∀ i, u i = 0 → 0 ≤ v i) :
    ∃ e : ℝ, 0 < e ∧ ∀ i ∈ S, 0 ≤ u i + e * v i := by
  classical
  induction S using Finset.induction_on with
  | empty => exact ⟨1, zero_lt_one, by simp⟩
  | @insert i S _ ih =>
    obtain ⟨e, he, hall⟩ := ih
    by_cases h : v i < 0
    · have hi : 0 < u i := lt_of_le_of_ne (hu i) (by
        intro hzero
        exact (not_lt_of_ge (hv i hzero.symm)) h)
      let d := min e (u i / (-v i))
      have hd : 0 < d := lt_min he (div_pos hi (neg_pos.mpr h))
      refine ⟨d, hd, ?_⟩
      intro j hj
      rcases mem_insert.mp hj with hji | hj
      · subst j
        have hb : d * (-v i) ≤ u i := (le_div_iff₀ (neg_pos.mpr h)).mp (min_le_right _ _)
        linarith
      · rcases le_total (v j) 0 with hneg | hpos
        · have hd' : d ≤ e := min_le_left _ _
          linarith [mul_le_mul_of_nonpos_right hd' hneg, hall j hj]
        · exact add_nonneg (hu j) (mul_nonneg hd.le hpos)
    · refine ⟨e, he, ?_⟩
      intro j hj
      rcases mem_insert.mp hj with hji | hj
      · subst j
        exact add_nonneg (hu i) (mul_nonneg he.le (le_of_not_gt h))
      · exact hall j hj

/-- Combine the mass, barycenter and negative payment into one linear map M.
    G is the target pairing. The reference mu is the zero-word mean. -/
theorem centered_iff [Fintype I] {W : Type} [AddCommGroup W] [Module ℝ W]
    (M : V →ₗ[ℝ] W) (F : I → V →ₗ[ℝ] ℝ) (G : V →ₗ[ℝ] ℝ) (mu : V)
    (hmu : ∀ i, 0 ≤ F i mu) (hg : G mu = 0) :
    (∃ z, M z = M mu ∧ (∀ i, 0 ≤ F i z) ∧ G z < 0) ↔
    (∃ d, M d = 0 ∧ (∀ i, F i mu = 0 → 0 ≤ F i d) ∧ G d < 0) := by
  constructor
  · rintro ⟨z, hm, hf, hz⟩
    refine ⟨z - mu, by rw [map_sub, hm, sub_self], ?_, by rwa [map_sub, hg, sub_zero]⟩
    intro i hi
    simpa [map_sub, hi] using hf i
  · rintro ⟨d, hm, hf, hd⟩
    obtain ⟨e, he, hall⟩ := step univ (fun i => F i mu) (fun i => F i d) hmu hf
    refine ⟨mu + e • d, by simp [hm], ?_, ?_⟩
    · intro i
      simpa [smul_eq_mul] using hall i (mem_univ i)
    · simpa [hg, smul_eq_mul] using mul_neg_of_pos_of_neg he hd

/-- One dilation suffices at every selected row and negative vertex.
    Indices can range over their whole finite product. -/
theorem dilation [Fintype I] (T d : I → ℝ)
    (ht : ∀ i, 0 ≤ T i) (hd : ∀ i, T i = 0 → d i = 0) :
    ∃ scale : ℝ, 0 < scale ∧ ∀ i, 0 ≤ scale * T i - d i := by
  obtain ⟨e, he, hall⟩ := step univ T (fun i => -d i) ht
    (by intro i hi; simp [hd i hi])
  refine ⟨1 / e, one_div_pos.mpr he, ?_⟩
  intro i
  have hi := hall i (mem_univ i)
  rw [sub_nonneg, one_div, inv_mul_eq_div, le_div_iff₀ he]
  linarith

/-- Paying the residual gives exactly the dilated loss row. -/
theorem split (g t d scale : ℝ) :
    (g + d) + (scale * t - d) = g + scale * t := by ring

#print axioms step
#print axioms centered_iff
#print axioms dilation
#print axioms split
end MixtureCenter
