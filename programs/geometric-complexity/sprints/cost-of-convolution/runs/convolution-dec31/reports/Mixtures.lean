import ExitRows
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- The prices need only agree on the displayed subcube. The support and
   face arguments which supply the factor readings are by hand. -/
namespace Mixtures
open Finset

variable {n b : ℕ}

/-- The scale t may be different for each mask, even for a fixed point. -/
theorem one_point (F : Finset (Finset (Fin n))) (t : Finset (Fin n) → ℝ)
    (w s : Fin b → Finset (Fin n) → ℝ)
    (ht : ∀ A ∈ F, 0 < t A)
    (hw : ∀ i, ∀ A ∈ F, 0 ≤ w i A)
    (hs : ∀ i X, 0 ≤ s i X)
    (h : ∀ A ∈ F, ∀ X, ∑ i, w i A * s i X =
      t A * (((A ∩ X).card : ℝ) - 1) * (((A ∩ X).card : ℝ) - 2) / 2) :
    ExitRows.Covered F b := by
  refine ⟨fun i A => 0 < w i A, fun i X => 0 < s i X, ?_⟩
  intro A ha X
  constructor
  · intro hd
    have positive : 0 < ∑ i, w i A * s i X := by
      rw [h A ha, disjoint_iff_inter_eq_empty.mp hd, card_empty]
      norm_num
      linarith [ht A ha]
    by_contra bad
    apply (ne_of_gt positive)
    apply sum_eq_zero
    intro i _
    by_cases hp : 0 < w i A
    · have hz := le_of_not_gt (fun e => bad ⟨i, hp, e⟩)
      rw [le_antisymm hz (hs i X), mul_zero]
    · rw [le_antisymm (le_of_not_gt hp) (hw i A ha), zero_mul]
  · intro i hi hj he
    have paid := single_le_sum (f := fun l => w l A * s l X)
      (fun l _ => mul_nonneg (hw l A ha) (hs l X)) (mem_univ i)
    rw [h A ha, he] at paid
    norm_num at paid
    exact (not_lt_of_ge paid) (mul_pos hi hj)

theorem common_bound (F : Finset (Finset (Fin n))) (S : Finset (Fin n))
    (h : ExitRows.Covered F b) (sh : F.Shatters S) :
    F.card ≤ (ExitRows.small n b).card ∧ 3 ^ S.card ≤ b * 2 ^ S.card :=
  ⟨ExitRows.thin h, ExitRows.trace_bound h sh⟩

/-- A menu of points need only cover, with repeats permitted. -/
theorem menu {ι : Type} [Fintype ι] (F : ι → Finset (Finset (Fin n)))
    (h : ∀ i, ExitRows.Covered (F i) b) :
    (univ.biUnion F).card ≤ Fintype.card ι * (ExitRows.small n b).card := by
  classical
  refine card_biUnion_le.trans ?_
  simpa using (sum_le_sum (s := univ) (fun i _ => ExitRows.thin (h i)))

/-- Score gain at a slot relative to the old P point.
    j is the integer index change, d is the coefficient drop. -/
theorem slot {K U a j d u : ℝ} (hk : 0 ≤ K) (ha : 0 ≤ a)
    (hu : 0 ≤ u) (hub : u ≤ U) (gap : 2*K*a + U ≤ K)
    (hj : |j| ≤ j^2) (hd : d*j ≤ |j|) :
    2*K*a*(d*j) - K*j^2 + u*(a*d-j) ≤ U * max (a*d) 0 := by
  have h1 := mul_le_mul_of_nonneg_left hd (show 0 ≤ 2*K*a by positivity)
  have h2 := mul_le_mul_of_nonneg_right gap (abs_nonneg j)
  have h3 := mul_le_mul_of_nonneg_left hj hk
  have h4 := mul_le_mul_of_nonneg_left (neg_le_abs j) hu
  have h5 := mul_le_mul_of_nonneg_right hub (abs_nonneg j)
  have h6 := mul_le_mul_of_nonneg_left (le_max_left (a*d) 0) hu
  have h7 := mul_le_mul_of_nonneg_right hub (le_max_right (a*d) 0)
  linarith

/-- A signed change of weights has zero evaluation on every additive
    reading. A and B are the sums of single-label weights, c is the
    constant, p the removed label and z the spare. -/
theorem cancel (r A B c p z : ℝ) :
    (c+B) + (r-1)*(c+A) + r*(c+A-p+z)
      - (r*(c+A+z)-A) - (r*(c+A-p)+B) = 0 := by ring

theorem drop (r : ℝ) :
    2*r + r*(r-1)/2 + r*(r+1) - 2*r*(r+1) = -(r*(r-1)/2) := by ring

#print axioms one_point
#print axioms common_bound
#print axioms menu
#print axioms slot
#print axioms cancel
#print axioms drop
end Mixtures
