import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Powerset
import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/- The ambient coordinate set is finite. The label set can index any
   selected prefix arrays. No regularity in the choice of row vectors. -/
namespace MixtureKernel
open Finset Submodule Module
variable {ι Γ : Type*} [Fintype ι] [Fintype Γ]

/-- Every nonnegative supporting vector vanishes on a tight column's support. -/
theorem tight (u f : ι → ℝ) (hu : ∀ i, 0 ≤ u i) (hf : ∀ i, 0 ≤ f i)
    (eq : ∑ i, u i * f i = 0) (i : ι) (hi : 0 < f i) : u i = 0 := by
  have z := (sum_eq_zero_iff_of_nonneg (fun j _ => mul_nonneg (hu j) (hf j))).mp
    eq i (mem_univ i)
  exact (mul_eq_zero.mp z).resolve_right hi.ne'

/-- The perturbation has the same price, unit mass and averaged pure support.
    Here P is the augmented linear map and R is its section on its range. -/
theorem fix_reading {U V : Type*} [AddCommGroup U] [Module ℝ U]
    [AddCommGroup V] [Module ℝ V] (P : U →ₗ[ℝ] V) (R : V →ₗ[ℝ] U)
    (p t : U) (e : ℝ) (hs : P (R (P p)) = P p) :
    P (t + e • (p - R (P p))) = P t := by
  simp [hs]

/-- d is the subtraction at an order row. a and s are the selected corrections
    at an interior base and the nearby equal row. z is the other feasible
    correction at the base, obtained from the nearby row's multiplier. -/
theorem split_change (raw low mult d base near a s z loss e : ℝ)
    (step : near = base + e * (raw - low))
    (actual : mult = raw - d)
    (alternate : base - loss * z = near - loss * s) :
    e * mult = e * low - e * d + loss * ((s - a) - (z - a)) := by
  rw [actual]
  rw [step] at alternate
  linear_combination -alternate

/-- A positive correction can vary even with fixed pure coefficients
    and fixed column matrix. This identity transfers a nearby representative. -/
theorem transfer (avg old other v loss slack : ℝ) (pos : 0 < loss)
    (atBase : avg - loss * v = old) (same : old = other + slack) :
    avg - loss * (v + slack / loss) = other := by
  rw [mul_add, mul_div_cancel₀ _ pos.ne']
  linarith

omit [Fintype ι] in
/-- Coordinate profiles are functions on all the test rows. -/
theorem rank_sum (J : Set ι) (M : ι → Γ → ℝ) (L W : Submodule ℝ (Γ → ℝ))
    (split : ∀ i ∈ J, ∃ l ∈ L, ∃ w ∈ W, M i = l + w) :
    finrank ℝ (span ℝ (M '' J)) ≤ finrank ℝ L + finrank ℝ W := by
  have inc : span ℝ (M '' J) ≤ L ⊔ W := by
    refine span_le.mpr ?_
    rintro _ ⟨i, hi, rfl⟩
    obtain ⟨l, hl, w, hw, eq⟩ := split i hi
    exact mem_sup.mpr ⟨l, hl, w, hw, eq.symm⟩
  exact (finrank_mono inc).trans
    (le_trans (Nat.le_add_right _ _) (L.finrank_sup_add_finrank_inf_eq W).le)

/-- Low rank on the particular zero coordinates of a row gives a short
    certificate that distinguishes that row. Duplicate coordinates are allowed. -/
theorem small_profiles (M : ι → Γ → ℝ) (J : Γ → Set ι)
    (zero : ∀ p, ∀ i ∈ J p, M i p = 0)
    (distinguish : ∀ p q, (∀ i ∈ J p, M i q = 0) → p = q)
    (bad : Finset Γ) (k : ℕ)
    (small : ∀ p ∈ bad, finrank ℝ (span ℝ (M '' J p)) ≤ k) :
    bad.card ≤ ∑ a ∈ range (k+1), (Fintype.card ι).choose a := by
  classical
  let pool := univ.image M
  let codes := (range (k+1)).biUnion (fun a => powersetCard a pool)
  have cert (p : Γ) (hp : p ∈ bad) : ∃ B ∈ codes,
      ∀ q : Γ, (∀ v ∈ B, v q = 0) ↔ p = q := by
    obtain ⟨s, hsub, hspan, hli⟩ := exists_linearIndependent ℝ (M '' J p)
    have fs : s.Finite := ((J p).toFinite.image M).subset hsub
    letI : Fintype s := fs.fintype
    have size : fs.toFinset.card ≤ k := by
      have eq := finrank_span_eq_card hli
      rw [Subtype.range_coe, hspan] at eq
      rw [fs.toFinset_eq_toFinset, Set.toFinset_card, ← eq]
      exact small p hp
    refine ⟨fs.toFinset, ?_, ?_⟩
    · refine mem_biUnion.mpr ⟨_, mem_range.mpr (Nat.lt_succ_of_le size),
        mem_powersetCard.mpr ⟨?_, rfl⟩⟩
      intro v hv
      obtain ⟨i, _, rfl⟩ := hsub (fs.mem_toFinset.mp hv)
      exact mem_image.mpr ⟨i, mem_univ i, rfl⟩
    intro q
    constructor
    · intro hz
      apply distinguish p q
      intro i hi
      have h : M i ∈ span ℝ s := hspan.symm ▸
        (show M i ∈ span ℝ (M '' J p) from subset_span (Set.mem_image_of_mem M hi))
      refine span_induction (p := fun v _ => v q = 0) ?_ ?_ ?_ ?_ h
      · exact fun v hv => hz v (fs.mem_toFinset.mpr hv)
      · rfl
      · intro x y _ _ hx hy
        simp [hx, hy]
      · intro a x _ hx
        simp [hx]
    · rintro rfl v hv
      obtain ⟨i, hi, rfl⟩ := hsub (fs.mem_toFinset.mp hv)
      exact zero p i hi
  choose! code member detects using cert
  have inj : Set.InjOn code ↑bad := by
    intro p hp q hq he
    exact (detects p hp q).mp (he.symm ▸ (detects q hq q).mpr rfl)
  refine (card_le_card_of_injOn code member inj).trans
    (card_biUnion_le.trans (sum_le_sum ?_))
  intro a _
  rw [card_powersetCard]
  exact Nat.choose_le_choose a (card_image_le.trans_eq card_univ)

#print axioms tight
#print axioms fix_reading
#print axioms split_change
#print axioms transfer
#print axioms rank_sum
#print axioms small_profiles
end MixtureKernel
