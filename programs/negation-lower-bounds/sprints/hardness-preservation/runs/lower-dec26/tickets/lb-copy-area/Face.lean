import Mathlib.Topology.MetricSpace.Pseudo.Defs
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.Module.Pi
import Mathlib.Algebra.Module.LinearMap.End
import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

noncomputable section
namespace MatchingFace

variable {I J K L : Type} [Fintype I] [Fintype J]

/-- A common positive step in both directions on the used coordinates. -/
theorem step (x z : I → ℝ) (hx : ∀ i, 0 < x i) :
    ∃ r : ℝ, 0 < r ∧
      (∀ i, 0 ≤ (x + r • z) i) ∧ (∀ i, 0 ≤ (x - r • z) i) := by
  classical
  let b (i : I) := x i / (|z i| + 1)
  have small (s : Finset I) : ∃ r : ℝ, 0 < r ∧ ∀ i ∈ s, r ≤ b i := by
    induction s using Finset.induction_on with
    | empty => exact ⟨1, by norm_num, by simp⟩
    | @insert i s _ ih =>
      obtain ⟨r, hr, hs⟩ := ih
      have hbi : 0 < b i := div_pos (hx i) (by linarith [abs_nonneg (z i)])
      refine ⟨min r (b i), lt_min hr hbi, ?_⟩
      intro j hj
      rcases Finset.mem_insert.mp hj with h | h
      · subst j
        exact min_le_right ..
      · exact (min_le_left ..).trans (hs j h)
  obtain ⟨r, hr, hs⟩ := small Finset.univ
  have bounds (i : I) : r * z i ≤ x i ∧ -(r * z i) ≤ x i := by
    have h := (le_div_iff₀ (show 0 < |z i| + 1 by linarith [abs_nonneg (z i)])).mp
      (hs i (Finset.mem_univ i))
    have h₁ := mul_le_mul_of_nonneg_left (le_abs_self (z i)) hr.le
    have h₂ := mul_le_mul_of_nonneg_left (neg_le_abs (z i)) hr.le
    constructor <;> linarith
  refine ⟨r, hr, ?_, ?_⟩
  · intro i
    change 0 ≤ x i + r * z i
    linarith [(bounds i).2]
  · intro i
    change 0 ≤ x i - r * z i
    linarith [(bounds i).1]

/-- The physical minimum-cost level and the logical degree equations.
    Coordinates of the physical space have already been restricted to
    the union of optimum witnesses. P projects onto the free edge names.
    The two transfer hypotheses follow in the text by decomposing
    nonnegative unit-degree vectors into matchings. -/
theorem directions
    (A : (I → ℝ) →ₗ[ℝ] (K → ℝ)) (B : (J → ℝ) →ₗ[ℝ] (L → ℝ))
    (P : (I → ℝ) →ₗ[ℝ] (J → ℝ)) (cost : (I → ℝ) →ₗ[ℝ] ℝ)
    (x : I → ℝ) (y : J → ℝ) (hx : ∀ i, 0 < x i) (hy : ∀ i, 0 < y i)
    (optimal : ∀ u, A u = A x → (∀ i, 0 ≤ u i) →
      cost x ≤ cost u ∧ (cost u = cost x → B (P u) = B y))
    (lift : ∀ v, B v = B y → (∀ j, 0 ≤ v j) → ∃ u, A u = A x ∧ P u = v)
    (d : J → ℝ) :
    (∃ z, A z = 0 ∧ P z = d) ↔ B d = 0 := by
  constructor
  · rintro ⟨z, hz, rfl⟩
    obtain ⟨r, hr, plus, minus⟩ := step x z hx
    have p := optimal _ (by rw [map_add, map_smul, hz, smul_zero, add_zero]) plus
    have m := optimal _ (by rw [map_sub, map_smul, hz, smul_zero, sub_zero]) minus
    have eq : cost (x + r • z) = cost x := by
      have hp := p.1
      have hm := m.1
      rw [map_add, map_smul, smul_eq_mul] at hp ⊢
      rw [map_sub, map_smul, smul_eq_mul] at hm
      linarith
    have proj := p.2 eq
    have base := (optimal x rfl (fun i => (hx i).le)).2 rfl
    rw [map_add, map_smul, map_add, map_smul, base] at proj
    funext j
    have h := congrFun proj j
    change B y j + r * B (P z) j = B y j at h
    exact (mul_eq_zero.mp (show r * B (P z) j = 0 by linarith)).resolve_left hr.ne'
  · intro hd
    obtain ⟨r, hr, pos, _⟩ := step y d hy
    obtain ⟨u, hu, pu⟩ := lift (y + r • d) (by simp [hd]) pos
    obtain ⟨v, hv, pv⟩ := lift y rfl (fun j => (hy j).le)
    refine ⟨r⁻¹ • (u - v), ?_, ?_⟩
    · rw [map_smul, map_sub, hu, hv, sub_self, smul_zero]
    · rw [map_smul, map_sub, pu, pv, add_sub_cancel_left, smul_smul,
          inv_mul_cancel₀ hr.ne', one_smul]

#print axioms step
#print axioms directions

end MatchingFace
