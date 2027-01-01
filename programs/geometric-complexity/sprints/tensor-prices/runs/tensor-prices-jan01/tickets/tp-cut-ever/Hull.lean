import Mathlib.Analysis.Convex.Hull
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace WinnerHull
open Finset

-- b selects the upper endpoint of the p segment. The remaining bits
-- indexed by J are all the edge and guard endpoints with unit reward.
theorem full_score {J : Type} [Fintype J] (a : J → ℝ) (b q q₀ scale : ℝ)
    (bits : ∀ j, a j = 0 ∨ a j = 1) (upper : b = 0 ∨ b = 1)
    (osc : q - q₀ < scale) (pos : 0 < scale)
    (maximal : q₀ + scale * (∑ _j : J, (1 : ℝ)) ≤ q + scale * ((∑ j, a j) - b)) :
    b = 0 ∧ (∀ j, a j = 1) ∧ q₀ ≤ q := by
  classical
  have nn : ∀ j, 0 ≤ 1 - a j := by
    intro j
    rcases bits j with h | h <;> linarith
  have lim : b + (∑ j, (1 - a j)) < 1 := by
    rw [sum_sub_distrib]
    apply lt_of_mul_lt_mul_left _ pos.le
    linarith only [osc, maximal]
  have bound : 0 ≤ ∑ j, (1 - a j) := sum_nonneg (fun j _ => nn j)
  have hb : b = 0 := upper.resolve_right (by intro h; linarith)
  have ha : ∀ j, a j = 1 := by
    intro j
    have hj : 1 - a j ≤ ∑ i, (1 - a i) :=
      single_le_sum (f := fun i => 1 - a i) (fun i _ => nn i) (mem_univ j)
    exact (bits j).resolve_left (by intro h; linarith)
  refine ⟨hb, ha, ?_⟩
  simp only [ha, hb, sub_zero] at maximal
  exact le_of_add_le_add_right maximal

-- The inequalities are weak even at ties on each segment.
theorem weak_endpoints {I : Type} (G : I → I → Prop) (A : Set I) (t : I → ℝ)
    (selected : ∀ i ∈ A, 0 ≤ t i)
    (edges : ∀ i j, G i j → 0 ≤ -1 - t i - t j)
    (guards : ∀ i, 0 ≤ 4 + t i ∧ 0 ≤ 4 - t i) :
    (∀ i, -4 ≤ t i ∧ t i ≤ 4) ∧ (∀ i j, G i j → i ∈ A → j ∉ A) := by
  constructor
  · intro i
    exact ⟨by linarith [(guards i).1], by linarith [(guards i).2]⟩
  · intro i j hij hi hj
    linarith [selected i hi, selected j hj, edges i j hij]

theorem realize {I : Type} (G : I → I → Prop) (A : Set I)
    (stable : ∀ i j, G i j → i ∈ A → j ∉ A) :
    ∃ t : I → ℝ, (∀ i, (i ∈ A → 0 < t i) ∧ (i ∉ A → t i < 0)) ∧
      (∀ i j, G i j → 1 ≤ -1 - t i - t j) ∧
      (∀ i, 1 ≤ 4 + t i ∧ 1 ≤ 4 - t i) := by
  classical
  refine ⟨fun i => if i ∈ A then 1 else -3, ?_, ?_, ?_⟩
  · intro i
    by_cases h : i ∈ A <;> simp [h]
  · intro i j hij
    dsimp only
    by_cases h : i ∈ A
    · rw [if_pos h, if_neg (stable i j hij h)]
      linarith
    · rw [if_neg h]
      by_cases h' : j ∈ A <;> simp only [h', ↓reduceIte] <;> linarith
  · intro i
    by_cases h : i ∈ A <;> simp only [h, ↓reduceIte] <;> constructor <;> linarith

#print axioms full_score
#print axioms weak_endpoints
#print axioms realize

-- A maximizing slice of a hull consists exactly of mixtures of maximizing
-- points. The reverse realization premise allows arbitrary winning points
-- in the hull, even when the chosen decomposition was not a vertex.
theorem exposed_image {V W : Type}
    [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]
    (s : Set V) (T : Set W) (L : V →ₗ[ℝ] ℝ) (A : V →ᵃ[ℝ] W) (B : ℝ)
    (cut : ∀ x ∈ s, L x ≤ B ∧ (L x = B → A x ∈ T))
    (attained : ∀ z ∈ T, ∃ x ∈ convexHull ℝ s, L x = B ∧ A x = z) :
    (∀ x ∈ convexHull ℝ s, L x ≤ B) ∧
      A '' (convexHull ℝ s ∩ {x | L x = B}) = convexHull ℝ T := by
  let U := A ⁻¹' convexHull ℝ T
  have cu : Convex ℝ U := (convex_convexHull ℝ T).affine_preimage A
  let R := {x | L x ≤ B ∧ (L x = B → x ∈ U)}
  have sub : s ⊆ R := fun x hx =>
    ⟨(cut x hx).1, fun he => subset_convexHull ℝ T ((cut x hx).2 he)⟩
  have cr : Convex ℝ R := by
    apply convex_iff_forall_pos.mpr
    intro x hx y hy a b ha hb hab
    have ident : L (a • x + b • y) = a * L x + b * L y := by
      simp only [map_add, map_smul, smul_eq_mul]
    have tot : a*B + b*B = B := by rw [← add_mul, hab, one_mul]
    have xle := mul_le_mul_of_nonneg_left hx.1 ha.le
    have yle := mul_le_mul_of_nonneg_left hy.1 hb.le
    refine ⟨by linarith, fun eq => ?_⟩
    have ex : L x = B := hx.1.eq_of_not_lt (by
      intro H
      linarith [mul_lt_mul_of_pos_left H ha])
    have ey : L y = B := hy.1.eq_of_not_lt (by
      intro H
      linarith [mul_lt_mul_of_pos_left H hb])
    exact cu (hx.2 ex) (hy.2 ey) ha.le hb.le hab
  have sub' := convexHull_min sub cr
  refine ⟨fun _ hx => (sub' hx).1, Set.Subset.antisymm ?_ ?_⟩
  · rintro _ ⟨x, ⟨hx, he⟩, rfl⟩
    exact (sub' hx).2 he
  · have plane : Convex ℝ {x | L x = B} := by
      intro x hx y hy a b _ _ hab
      change L x = B at hx
      change L y = B at hy
      change L (a • x + b • y) = B
      rw [map_add, map_smul, map_smul, hx, hy, ← add_smul, hab, one_smul]
    apply convexHull_min _ (((convex_convexHull ℝ s).inter plane).affine_image A)
    intro z hz
    obtain ⟨x, hx, he, hz'⟩ := attained z hz
    exact ⟨x, ⟨hx, he⟩, hz'⟩

#print axioms exposed_image
end WinnerHull
