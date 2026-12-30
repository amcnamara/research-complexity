import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.LinearAlgebra.AffineSpace.AffineMap
import Mathlib.Tactic.Linarith

/-! Parameterize the affine solution set of the free equations by V.
    F are the pulled back slacks. L is the affine optimality gap. -/
namespace PrefixCheck
open AffineMap Finset Filter Topology

variable {I V : Type} [Fintype I] [AddCommGroup V] [Module ℝ V]

def feasible (F : I → V →ᵃ[ℝ] ℝ) (x : V) := ∀ i, 0 ≤ F i x

/-- Every losing point is positive in a row that vanishes on the entire
    optimal face. Neither the set nor its optimal face has to be bounded. -/
theorem separates (F : I → V →ᵃ[ℝ] ℝ) (L : V →ᵃ[ℝ] ℝ)
    (lower : ∀ x, feasible F x → 0 ≤ L x)
    (attained : ∃ x, feasible F x ∧ L x = 0)
    (z : V) (hz : feasible F z) (loss : 0 < L z) :
    ∃ i, 0 < F i z ∧ ∀ x, feasible F x → L x = 0 → F i x = 0 := by
  classical
  by_contra bad
  have combine (s : Finset I) : ∃ x, feasible F x ∧ L x = 0 ∧
      ∀ i ∈ s, 0 < F i z → 0 < F i x := by
    induction s using Finset.induction_on with
    | empty =>
      obtain ⟨x, hx, opt⟩ := attained
      exact ⟨x, hx, opt, by simp⟩
    | @insert i s _ ih =>
      obtain ⟨x, hx, ox, keep⟩ := ih
      by_cases hi : 0 < F i z
      · have witness : ∃ y, feasible F y ∧ L y = 0 ∧ 0 < F i y := by
          by_contra none
          apply bad
          refine ⟨i, hi, fun y hy oy => le_antisymm ?_ (hy i)⟩
          exact le_of_not_gt fun pos => none ⟨y, hy, oy, pos⟩
        obtain ⟨y, hy, oy, pos⟩ := witness
        refine ⟨lineMap x y (1/2 : ℝ), ?_, ?_, ?_⟩
        · intro k
          rw [apply_lineMap, lineMap_apply_ring]
          linarith [hx k, hy k]
        · rw [apply_lineMap, lineMap_apply_ring, ox, oy]
          ring
        · intro k hk pk
          rw [apply_lineMap, lineMap_apply_ring]
          rcases mem_insert.mp hk with rfl | h
          · linarith [hx k]
          · linarith [keep k h pk, hy k]
      · refine ⟨x, hx, ox, fun k hk pk => ?_⟩
        rcases mem_insert.mp hk with rfl | h
        · exact (hi pk).elim
        · exact keep k h pk
  obtain ⟨x, hx, ox, keep⟩ := combine univ
  have small : ∀ᶠ t : ℝ in 𝓝[<] 0, feasible F (lineMap x z t) := by
    unfold feasible
    apply eventually_all.mpr
    intro i
    by_cases hp : 0 < F i x
    · have cont : Continuous (fun t : ℝ => (1 - t) * F i x + t * F i z) := by
        fun_prop
      have pos := (cont.continuousAt (x := 0)).eventually
        (lt_mem_nhds (show 0 < (1 - (0:ℝ)) * F i x + 0 * F i z by simpa using hp))
      filter_upwards [pos.filter_mono nhdsWithin_le_nhds] with t ht
      rw [apply_lineMap, lineMap_apply_ring]
      exact le_of_lt ht
    · have ax := le_antisymm (le_of_not_gt hp) (hx i)
      have az := le_antisymm (le_of_not_gt fun h => hp (keep i (mem_univ _) h)) (hz i)
      exact Eventually.of_forall fun t => by
        rw [apply_lineMap, lineMap_apply_ring, ax, az]
        simp
  have left : ∀ᶠ t : ℝ in 𝓝[<] 0, t < 0 := self_mem_nhdsWithin
  obtain ⟨t, ht, neg⟩ := (small.and left).exists
  have h := lower _ ht
  rw [apply_lineMap, lineMap_apply_ring, ox, mul_zero, zero_add] at h
  exact (not_lt_of_ge h) (mul_neg_of_neg_of_pos neg loss)

#print axioms separates
end PrefixCheck
