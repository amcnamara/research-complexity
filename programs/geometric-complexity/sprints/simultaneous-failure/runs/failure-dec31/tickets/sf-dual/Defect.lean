import Mathlib.Data.Real.Basic
import Mathlib.Analysis.Convex.Radon
import Mathlib.Analysis.Convex.Function
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! The local dimension obstruction for recourse after taking affine relations.
The inputs are real slacks. The passage from the two polyhedra to the finite
lists, and the disjointness count, are separate arguments. -/

open Module
namespace TranslationDefect
variable {ι J : Type*}

/-- If the middle point retains each strict slack of the anchor, extending
the segment a sufficiently small positive distance keeps every row feasible.
Use the reciprocal of that distance as the scale. -/
theorem extend (rows : Finset J) (anchor middle : J → ℝ)
    (ha : ∀ i ∈ rows, 0 ≤ anchor i) (hm : ∀ i ∈ rows, 0 ≤ middle i)
    (live : ∀ i ∈ rows, 0 < anchor i → 0 < middle i) (bound : ℝ) :
    ∃ L : ℝ, bound < L ∧ 0 < L ∧
      ∀ i ∈ rows, 0 ≤ ((1 + L) * middle i - anchor i) / L := by
  classical
  let r : J → ℝ := fun i => anchor i / middle i
  let L := 1 + |bound| + ∑ i ∈ rows, r i
  have hr : ∀ i ∈ rows, 0 ≤ r i := fun i hi => div_nonneg (ha i hi) (hm i hi)
  have hsum := Finset.sum_nonneg hr
  have hL : 0 < L := by dsimp [L]; linarith [abs_nonneg bound]
  refine ⟨L, ?_, hL, ?_⟩
  · dsimp [L]
    linarith [le_abs_self bound]
  intro i hi
  apply div_nonneg _ hL.le
  apply sub_nonneg.mpr
  by_cases h : 0 < anchor i
  · have hl : r i ≤ ∑ j ∈ rows, r j := Finset.single_le_sum hr hi
    have hu : r i ≤ 1 + L := by dsimp [L]; linarith [abs_nonneg bound]
    exact (div_le_iff₀ (live i hi h)).mp hu
  exact le_trans (le_of_not_gt h) (mul_nonneg (by linarith) (hm i hi))

/-- The extrapolation formula cancels every affine reading of the inputs. -/
theorem cancel (a m L : ℝ) (hL : 0 < L) :
    (1 + L) * m - L * (((1 + L) * m - a) / L) = a := by
  rw [mul_div_cancel₀ _ hL.ne']
  ring

/-- The signed payments retain total mass one, with no positive payment
on the rows that vanished throughout the average. -/
theorem payments (s I : Finset ι) (m y : ι → ℝ) (L g : ℝ)
    (hL : 0 < L) (hm : ∑ i ∈ s, m i = 1 + g)
    (hy : ∑ i ∈ s, y i = 1 + ((1 + L) * g) / L)
    (hz : ∀ i ∈ I, m i = 0) (hn : ∀ i ∈ I, 0 ≤ y i) :
    (∑ i ∈ s, ((1 + L) * m i - L * y i)) = 1 ∧
    ∀ i ∈ I, (1 + L) * m i - L * y i ≤ 0 := by
  constructor
  · rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hm, hy,
        mul_add L, mul_div_cancel₀ _ hL.ne']
    ring
  intro i hi
  rw [hz i hi, mul_zero]
  exact sub_nonpos.mpr (mul_nonneg hL.le (hn i hi))

variable {E : Type*} [AddCommGroup E] [Module ℝ E] [FiniteDimensional ℝ E]

/-- A possibly different extrapolation for each small subset forces
dimension at least k even with a shared coordinate error envelope. -/
theorem dimension (s : Finset ι) (k : ℕ) (hs : s.Nonempty)
    (f : ι → E →ₗ[ℝ] ℝ) (c e : ι → ℝ) (herr : 2 * (∑ i ∈ s, e i) < 1)
    (h : ∀ I ⊆ s, I.card ≤ k → ∃ (w : ι → ℝ) (v : E),
      (∑ i ∈ s, w i) = 1 ∧ (∀ i ∈ I, w i ≤ 0) ∧
      ∀ i ∈ s, |f i v - c i - w i| ≤ e i) :
    k ≤ finrank ℝ E := by
  classical
  let T : E →ₗ[ℝ] ℝ := ∑ i ∈ s, f i
  let m := 1 + (∑ i ∈ s, c i) - ∑ i ∈ s, e i
  let F := fun i => {v : E | f i v ≤ c i + e i} ∩ {v : E | m ≤ T v}
  have hc : ∀ i ∈ s, Convex ℝ (F i) := fun i _ =>
    (convex_halfSpace_le (f i).isLinear _).inter (convex_halfSpace_ge T.isLinear _)
  by_contra! hdim
  have common : (⋂ i ∈ s, F i).Nonempty := by
    apply Convex.helly_theorem' hc
    intro I hi hn
    obtain ⟨w, v, hw, hneg, he⟩ := h I hi (hn.trans hdim)
    have hl : (∑ i ∈ s, (w i + c i - e i)) ≤ ∑ i ∈ s, f i v :=
      Finset.sum_le_sum fun i hmem => by linarith [(abs_le.mp (he i hmem)).1]
    rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, hw] at hl
    refine ⟨v, Set.mem_iInter.mpr fun i => Set.mem_iInter.mpr fun hmem => ?_⟩
    change f i v ≤ c i + e i ∧ m ≤ T v
    refine ⟨by linarith [hneg i hmem, (abs_le.mp (he i (hi hmem))).2], ?_⟩
    simpa [T, m, LinearMap.sum_apply] using hl
  obtain ⟨v, hv⟩ := common
  have hall : ∀ i ∈ s, f i v ≤ c i + e i ∧ m ≤ T v := fun i hi =>
    Set.mem_iInter.mp (Set.mem_iInter.mp hv i) hi
  obtain ⟨j, hj⟩ := hs
  have hlo := (hall j hj).2
  have hhi : (∑ i ∈ s, f i v) ≤ ∑ i ∈ s, (c i + e i) :=
    Finset.sum_le_sum fun i hi => (hall i hi).1
  rw [Finset.sum_add_distrib] at hhi
  simp only [T, m, LinearMap.sum_apply] at hlo
  linarith

#print axioms extend
#print axioms cancel
#print axioms payments
#print axioms dimension
end TranslationDefect
