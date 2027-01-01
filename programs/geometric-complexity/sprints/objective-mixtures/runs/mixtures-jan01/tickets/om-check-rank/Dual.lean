import Mathlib.Analysis.NormedSpace.HahnBanach.Extension
import Mathlib.Analysis.Normed.Group.Constructions
import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.Tactic.Linarith

/- An independent real-linear check of the uniform correction.
   X is the span of differences tied on the tight masks. The input
   bound on the kernel of the constant is proved in the review. -/
namespace RankCheck
open Finset

variable {X I : Type*} [AddCommGroup X] [Module ℝ X] [Fintype I]

theorem scalar (c r : X →ₗ[ℝ] ℝ) (h : ∀ x, c x = 0 → r x = 0) :
    ∃ a : ℝ, ∀ x, r x = a * c x := by
  by_cases zero : ∀ x, c x = 0
  · exact ⟨0, fun x => by rw [h x (zero x), zero_mul]⟩
  push_neg at zero
  obtain ⟨z, hz⟩ := zero
  refine ⟨r z / c z, fun x => ?_⟩
  have eq := h (c z • x - c x • z) (by simp [mul_comm])
  simp only [map_sub, map_smul, smul_eq_mul] at eq
  rw [div_mul_eq_mul_div, eq_div_iff hz]
  linarith

theorem coordinates (g : (I → ℝ) →L[ℝ] ℝ) :
    ∃ w : I → ℝ, (∑ i, |w i|) ≤ ‖g‖ ∧ ∀ y, g y = ∑ i, w i * y i := by
  classical
  let e := fun i : I => (Pi.single i (1 : ℝ) : I → ℝ)
  let w := fun i => g (e i)
  have represent (y : I → ℝ) : g y = ∑ i, w i * y i := by
    have decomp : ∑ i, y i • e i = y := by
      ext j
      simp [sum_apply, e, Pi.single_apply]
    calc
      g y = g (∑ i, y i • e i) := congrArg g decomp.symm
      _ = _ := by simp [map_sum, w, mul_comm]
  refine ⟨w, ?_, represent⟩
  let s := fun i => if 0 ≤ w i then (1 : ℝ) else -1
  have small : ‖s‖ ≤ 1 := by
    apply (pi_norm_le_iff_of_nonneg zero_le_one).mpr
    intro i
    dsimp [s]
    split <;> simp
  have eq : g s = ∑ i, |w i| := by
    rw [represent]
    apply sum_congr rfl
    intro i _
    dsimp [s]
    split
    next h => rw [abs_of_nonneg h, mul_one]
    next h => rw [abs_of_neg (lt_of_not_ge h), mul_neg_one]
  rw [← eq]
  exact (le_abs_self _).trans (by
    rw [← Real.norm_eq_abs]
    exact (g.le_opNorm s).trans (mul_le_of_le_one_right (norm_nonneg _) small))

/-- The bound is on the entire zero-constant subspace. It need not
    bound the pair readings of individual offset columns. -/
theorem uniform (c q : X →ₗ[ℝ] ℝ) (F : X →ₗ[ℝ] (I → ℝ))
    {K : ℝ} (hk : 0 ≤ K)
    (bound : ∀ x, c x = 0 → ‖q x‖ ≤ K * ‖F x‖) :
    ∃ (a : ℝ) (w : I → ℝ), (∑ i, |w i|) ≤ K ∧
      ∀ x, q x = a * c x + ∑ i, w i * F x i := by
  let f := F.domRestrict (LinearMap.ker c)
  obtain ⟨s, hs⟩ := f.rangeRestrict.exists_rightInverse_of_surjective f.range_rangeRestrict
  have right (z : LinearMap.range f) : F (s z).val = z.val :=
    congrArg Subtype.val (DFunLike.congr_fun hs z)
  let u := (q.domRestrict (LinearMap.ker c)).comp s
  have hu : ∀ z, ‖u z‖ ≤ K * ‖z‖ := by
    intro z
    have bz := bound (s z).val (s z).property
    rw [right] at bz
    exact bz
  obtain ⟨g, extend, normeq⟩ :=
    Real.exists_extension_norm_eq (LinearMap.range f) (u.mkContinuous K hu)
  have hnorm : ‖g‖ ≤ K := normeq.le.trans (u.mkContinuous_norm_le hk hu)
  have kill : ∀ x, c x = 0 → (q - g.toLinearMap.comp F) x = 0 := by
    intro x hx
    let z := f.rangeRestrict ⟨x, hx⟩
    have b := bound (x - (s z).val)
      (by rw [map_sub, hx, show c (s z).val = 0 from (s z).property, sub_zero])
    have eq : F (s z).val = F x := right z
    rw [map_sub, map_sub, eq, sub_self, norm_zero, mul_zero] at b
    have hq := norm_le_zero_iff.mp b
    have eg : g (F x) = q (s z).val := extend z
    change q x - g (F x) = 0
    rwa [eg]
  obtain ⟨a, ha⟩ := scalar c _ kill
  obtain ⟨w, hw, eval⟩ := coordinates g
  refine ⟨a, w, hw.trans hnorm, fun x => ?_⟩
  have eq : q x - g (F x) = a * c x := ha x
  rw [← eval]
  exact sub_eq_iff_eq_add.mp eq

#print axioms scalar
#print axioms coordinates
#print axioms uniform
end RankCheck
