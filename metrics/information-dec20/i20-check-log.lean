import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith

open scoped RealInnerProductSpace
namespace LogRankReview

/-- Work on realifications of complex Hilbert spaces. The coupling
holds only in mixed inner products. No exact intertwining is assumed. -/
theorem defect {E G : Type*}
    [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [NormedAddCommGroup G] [InnerProductSpace ℝ G]
    (t A B : ℝ) (u v : E) (a w : G)
    (hA : ‖u‖^2 + t*‖a‖^2 = A)
    (hB : ‖v‖^2 + t*‖w‖^2 = B)
    (cross : ⟪u,v⟫ + t*⟪a,w⟫ = B) :
    A-B = ‖u-v‖^2 + t*‖a-w‖^2 := by
  rw [norm_sub_sq_real, norm_sub_sq_real]
  linarith only [hA, hB, cross]

/-- Resolvents in weak form. The comparison need only identify the
projection of T b onto the range containing C a. It need not identify
C (W b) and T b as vectors, even at singular input states. -/
theorem resolvent {E G : Type*}
    [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [NormedAddCommGroup G] [InnerProductSpace ℝ G]
    (t : ℝ) (C : E → E) (W T : G → E) (ψ b : G) (a : E)
    (iso : ∀ x y, ⟪W x, W y⟫ = ⟪x,y⟫)
    (proj : ∀ x y, ⟪C x,T y⟫ = ⟪C x,C (W y)⟫)
    (big : ∀ x, ⟪C a,C x⟫ + t*⟪a,x⟫ = ⟪W ψ,x⟫)
    (small : ∀ y, ⟪T b,T y⟫ + t*⟪b,y⟫ = ⟪ψ,y⟫) :
    ⟪W ψ,a⟫ - ⟪ψ,b⟫ = ‖C a-T b‖^2 + t*‖a-W b‖^2 := by
  apply defect
  · simpa only [real_inner_self_eq_norm_sq] using big a
  · rw [← real_inner_self_eq_norm_sq (W b), iso]
    simpa only [real_inner_self_eq_norm_sq] using small b
  · rw [proj, big, iso]

#print axioms defect
#print axioms resolvent
end LogRankReview
