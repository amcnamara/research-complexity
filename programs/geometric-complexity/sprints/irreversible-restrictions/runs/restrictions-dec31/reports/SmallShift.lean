import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SmallShift
open Module Submodule

variable {I : Type*} [Fintype I]

noncomputable def margin (s : ℝ) (b : I → ℝ) :=
  max 0 (s - ∑ i, max 0 (-b i))

-- The same value bounds the gain from turning on the last bit at every word
-- when the control is positive.
theorem star (s : ℝ) (b x : I → ℝ) (bit : ∀ i, x i = 0 ∨ x i = 1)
    (ht : 0 < margin s b) :
    margin s b ≤ s + ∑ i, b i * x i := by
  have each : ∀ i, -(max 0 (-b i)) ≤ b i * x i := by
    intro i
    rcases bit i with h | h
    · rw [h, mul_zero]
      exact neg_nonpos.mpr (le_max_left _ _)
    · rw [h, mul_one]
      exact neg_le.mp (le_max_right _ _)
  have total := Finset.sum_le_sum (s := Finset.univ) (fun i _ => each i)
  rw [Finset.sum_neg_distrib] at total
  unfold margin at *
  rcases max_choice 0 (s - ∑ i, max 0 (-b i)) with h|h
  · linarith
  · linarith

theorem cap (s : ℝ) (b : I → ℝ) : margin s b ≤ max 0 s := by
  exact max_le_max le_rfl (sub_le_self _ (Finset.sum_nonneg (fun i _ => le_max_left _ _)))

-- h is the full support, old is the shifted support, one is the branch
-- with the final bit one. This proof includes ties.
theorem repair (t h old one : ℝ) (ht : 0 ≤ t) (drop : old ≤ h)
    (branch : one ≤ h) (off : t = 0 → old = h)
    (on : 0 < t → one = h) : max old one = h := by
  apply le_antisymm (max_le drop branch)
  rcases ht.eq_or_lt with h0 | h1
  · exact (off h0.symm).ge.trans (le_max_left _ _)
  · exact (on h1).ge.trans (le_max_right _ _)

-- A scalar intermediate value argument proves existence of a preimage.
-- It adds no price-dependent step to any circuit.
omit [Fintype I] in
theorem preimage (T : (I → ℝ) → ℝ) (v z : I → ℝ) (a : I)
    (cont : Continuous T) (low : ∀ x, 0 ≤ T x)
    (bound : ∀ x, T x ≤ max 0 (x a)) (small : v a < 1) :
    ∃ x, (fun i => x i - T x * v i) = z := by
  let walk := fun r : ℝ => fun i => z i + r * v i
  let endpt := max 0 (z a) / (1 - v a)
  have pos : 0 < 1 - v a := by linarith
  have he : 0 ≤ endpt := div_nonneg (le_max_left _ _) pos.le
  have key : endpt * (1 - v a) = max 0 (z a) := div_mul_cancel₀ _ pos.ne'
  have capend : T (walk endpt) ≤ endpt := by
    apply le_trans (bound _) (max_le he ?_)
    change z a + endpt * v a ≤ endpt
    linarith [le_max_right 0 (z a)]
  have path : Continuous walk :=
    continuous_pi (fun i => continuous_const.add (continuous_id.mul continuous_const))
  have cf : Continuous (fun r => r - T (walk r)) := continuous_id.sub (cont.comp path)
  have between : (0:ℝ) ∈ Set.Icc (0 - T (walk 0)) (endpt - T (walk endpt)) :=
    ⟨by linarith [low (walk 0)], by linarith⟩
  obtain ⟨r, _, hr⟩ := intermediate_value_Icc he cf.continuousOn between
  have eq : r = T (walk r) := sub_eq_zero.mp hr
  refine ⟨walk r, ?_⟩
  funext i
  change z i + r * v i - T (walk r) * v i = z i
  rw [← eq]
  ring

variable {E F : Type*} [AddCommGroup E] [Module ℝ E] [AddCommGroup F] [Module ℝ F]

-- pi is the direction map modulo linear readings on the slice.
theorem outside (pi : E →ₗ[ℝ] F) (X Z : Submodule ℝ E)
    [FiniteDimensional ℝ X] (flat : Z ≤ LinearMap.ker pi)
    (g : ℕ) (need : g ≤ finrank ℝ (X.map pi)) :
    g + finrank ℝ ↥(X ⊓ Z) ≤ finrank ℝ X := by
  have h := (pi.domRestrict X).finrank_range_add_finrank_ker
  rw [LinearMap.range_domRestrict, LinearMap.ker_domRestrict,
      ← finrank_map_subtype_eq X, map_comap_subtype] at h
  have a := finrank_mono (show X ⊓ Z ≤ X ⊓ LinearMap.ker pi from
    inf_le_inf le_rfl flat)
  omega

theorem discard (g d e x shared : ℕ) (cut : g + shared ≤ x)
    (price : x ≤ d + e) (branch : d ≤ 2*g + 1) :
    d / 2 ≤ g ∧ g ≤ (d - shared) + e := by omega

-- Keep exactly d old dimensions after allowing n comparisons of preparation.
theorem tail (d n p g : ℕ) (lo : d ≤ p) (hi : p ≤ d+n) :
    p-d+g+1 ≤ g+n+1 := by omega

-- On a record with C close to M, a prefix with M-Q readings is full
-- enough that the extra child cost already takes the total above M.
theorem record (M C Q d g p : ℕ) (recordLow : C < d)
    (split : d ≤ 2*g+1) (many : M < C+Q) (few : 2*Q < C)
    (full : p+Q=M) : p < d ∧ M < p+g := by omega

#print axioms star
#print axioms cap
#print axioms repair
#print axioms preimage
#print axioms outside
#print axioms discard
#print axioms tail
#print axioms record
end SmallShift
