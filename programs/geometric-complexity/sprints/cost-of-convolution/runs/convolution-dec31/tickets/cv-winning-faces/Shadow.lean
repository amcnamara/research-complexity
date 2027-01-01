import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Analysis.Convex.Hull
import Mathlib.Analysis.Normed.Module.Convex
import Mathlib.Tactic.Linarith

/-! A finite isotropic family whose quotient images lie in the projected convex hull
of points on the same sphere. The hypotheses on the words are proved in the note. -/

open scoped InnerProductSpace
open Submodule Module

namespace WinningFaces

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [FiniteDimensional ℝ E]

/-- For any price annihilating the displacement space, test the translate
by a winner of this price within the common face. -/
theorem cancelSupport {V : Type*} [AddCommGroup V] [Module ℝ V]
    (S : Submodule ℝ V) (p : V →ₗ[ℝ] ℝ) (B F : Set V) (x q : V) (h : ℝ)
    (hp : ∀ d ∈ S, p d = 0) (hq : q ∈ B) (hB : ∀ b ∈ B, p b ≤ p q)
    (hF : ∀ z ∈ F, p z ≤ h)
    (hmove : ∀ b ∈ B, ∃ z ∈ F, ∃ b' ∈ B, x + b - (z + b') ∈ S) :
    p x ≤ h := by
  obtain ⟨z, hz, b, hb, hs⟩ := hmove q hq
  have he := hp _ hs
  rw [map_sub, map_add, map_add] at he
  linarith [hF z hz, hB b hb]

/-- The bound uses distances to individual face vertices even if the destination
is an arbitrary convex combination. -/
theorem pointBound (S : Submodule ℝ E) (x : E) (W : Set E) (h : ℝ)
    (hsphere : ∀ a ∈ W, ‖a‖ = ‖x‖)
    (hfar : ∀ a ∈ W, 4 * h ≤ ‖x - a‖ ^ 2)
    (hmove : ∃ y ∈ convexHull ℝ W, x - y ∈ S) :
    h ≤ ‖S.orthogonalProjection x‖ ^ 2 := by
  obtain ⟨y, hy, hd⟩ := hmove
  have hyb : y ∈ Metric.closedBall (0 : E) ‖x‖ := by
    refine convexHull_min ?_ (convex_closedBall (0 : E) ‖x‖) hy
    intro a ha
    simpa only [Metric.mem_closedBall, dist_zero_right] using (hsphere a ha).le
  have hylen : ‖y‖ ≤ ‖x‖ := by simpa using hyb
  have hyh : ⟪x, y⟫_ℝ ≤ ‖x‖ ^ 2 - 2 * h := by
    have hl : IsLinearMap ℝ (fun z : E => ⟪x, z⟫_ℝ) :=
      ⟨fun a b => inner_add_right x a b, fun r a => real_inner_smul_right x a r⟩
    refine convexHull_min ?_ (convex_halfSpace_le hl (‖x‖ ^ 2 - 2 * h)) hy
    intro a ha
    change ⟪x, a⟫_ℝ ≤ _
    have hdist := hfar a ha
    rw [norm_sub_sq_real, hsphere a ha] at hdist
    linarith
  let d : S := ⟨x - y, hd⟩
  have hp := sq_nonneg ‖(2 : ℝ) • S.orthogonalProjection x - d‖
  rw [norm_sub_sq_real, norm_smul, Real.norm_of_nonneg (by norm_num : (0 : ℝ) ≤ 2),
      real_inner_smul_left, inner_orthogonalProjection_eq_of_mem_right] at hp
  change 0 ≤ (2 * ‖S.orthogonalProjection x‖) ^ 2 -
      2 * (2 * ⟪x, x - y⟫_ℝ) + ‖x - y‖ ^ 2 at hp
  rw [norm_sub_sq_real, inner_sub_right, real_inner_self_eq_norm_sq] at hp
  nlinarith [sq_le_sq' (by linarith [norm_nonneg x, norm_nonneg y] : -‖x‖ ≤ ‖y‖) hylen]

/-- Trace bound with no choice of a linear section of the quotient. -/
theorem dimensionBound {I : Type*} [Fintype I] (v : I → E) (W : Set E)
    (S : Submodule ℝ E) (h : I → ℝ)
    (hiso : ∀ e : E, ‖e‖ = 1 →
      ∑ i, ‖⟪e, v i⟫_ℝ‖ ^ 2 = (Fintype.card I : ℝ))
    (hsphere : ∀ i, ∀ a ∈ W, ‖a‖ = ‖v i‖)
    (hfar : ∀ i, ∀ a ∈ W, 4 * h i ≤ ‖v i - a‖ ^ 2)
    (hmove : ∀ i, ∃ y ∈ convexHull ℝ W, v i - y ∈ S) :
    ∑ i, h i ≤ (finrank ℝ S : ℝ) * Fintype.card I := by
  let b := stdOrthonormalBasis ℝ S
  calc
    ∑ i, h i ≤ ∑ i, ‖S.orthogonalProjection (v i)‖ ^ 2 :=
      Finset.sum_le_sum fun i _ => pointBound S (v i) W (h i) (hsphere i) (hfar i) (hmove i)
    _ = ∑ j, ∑ i, ‖⟪(b j : E), v i⟫_ℝ‖ ^ 2 := by
      simp_rw [← b.sum_sq_norm_inner (S.orthogonalProjection _),
        inner_orthogonalProjection_eq_of_mem_left]
      exact Finset.sum_comm
    _ = _ := by
      have he (j) : ‖(b j : E)‖ = 1 := b.orthonormal.norm_eq_one j
      simp_rw [fun j => hiso (b j) (he j)]
      simp

#print axioms cancelSupport
#print axioms pointBound
#print axioms dimensionBound

end WinningFaces
