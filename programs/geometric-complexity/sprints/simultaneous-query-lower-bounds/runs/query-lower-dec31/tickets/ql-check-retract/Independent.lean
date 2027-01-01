import Mathlib.Analysis.NormedSpace.HahnBanach.Separation
import Mathlib.Analysis.Convex.Topology
import Mathlib.Analysis.Convex.Combination
import Mathlib.Analysis.Normed.Module.FiniteDimension
import FiberRank
import Mathlib.Data.Prod.Lex
import Mathlib.LinearAlgebra.Dimension.DivisionRing
import Mathlib.LinearAlgebra.Dimension.LinearMap
import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.LinearAlgebra.Quotient.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

open Module Finset Submodule

namespace IndependentTests
open scoped Classical
open FiberRank

variable {I V : Type*} [AddCommGroup V] [Module ℝ V] (H : Submodule ℝ V)

/-- For an independent family the deficiency modulo H is exactly
the dimension of the intersection with H. -/
theorem deficiency [FiniteDimensional ℝ V] (x : I → V)
    (hx : LinearIndependent ℝ x) (U : Finset I) :
    finrank ℝ (span ℝ ((H.mkQ ∘ x) '' (U : Set I))) +
      finrank ℝ ((span ℝ (x '' (U : Set I))) ⊓ H : Submodule ℝ V) = U.card := by
  let L := span ℝ (x '' (U : Set I))
  have full : finrank ℝ L = U.card := by
    dsimp [L]
    have hi : LinearIndependent ℝ (fun i : (U : Set I) => x i.val) :=
      hx.comp Subtype.val Subtype.val_injective
    rw [Set.image_eq_range, finrank_span_eq_card hi]
    simp
  have eq := (H.mkQ.comp L.subtype).finrank_range_add_finrank_ker
  rw [LinearMap.range_comp, L.range_subtype, LinearMap.ker_comp, H.ker_mkQ,
    (L.equivSubtypeMap _).finrank_eq, map_comap_eq, L.range_subtype, full] at eq
  dsimp [L] at eq
  rw [map_span, Set.image_image] at eq
  exact eq

variable [Fintype I] [LinearOrder I] [FiniteDimensional ℝ V]

/-- Interpolate a correction on the quotient pivots. A single linear
map then kills all those entries while fixing all of H. -/
theorem kill (x : I → V) :
    ∃ P : V →ₗ[ℝ] H, (∀ v : H, P v = v) ∧
      ∀ i ∈ pivots ℝ (H.mkQ ∘ x), P (x i) = 0 := by
  let y := H.mkQ ∘ x
  let T := pivots ℝ y
  let b : T → (V ⧸ H) := fun i => y i.val
  have hi : LinearIndependent ℝ b := by
    rw [linearIndependent_iff_card_le_finrank_span, Fintype.card_coe]
    apply charge ℝ y
    intro i h
    refine ⟨(mem_filter.mp h).2, y i, subset_span ⟨⟨i, h⟩, rfl⟩, ?_⟩
    rw [sub_self]
    exact zero_mem _
  obtain ⟨Q, hQ⟩ := H.subtype.exists_leftInverse_of_injective H.ker_subtype
  let B := Basis.span hi
  let f : T → H := fun i => Q (x i)
  obtain ⟨C, hC⟩ := (B.constr ℝ f).exists_extend
  refine ⟨Q - C.comp H.mkQ, ?_, ?_⟩
  · intro v
    have hv : H.mkQ v = 0 := (Quotient.mk_eq_zero H).mpr v.property
    change Q v - C (H.mkQ v) = v
    rw [hv, map_zero, sub_zero]
    exact LinearMap.congr_fun hQ v
  · intro i h
    let k : T := ⟨i, h⟩
    have eq : C (B k).val = f k := by
      have e := LinearMap.congr_fun hC (B k)
      rwa [LinearMap.comp_apply, Basis.constr_basis] at e
    rw [Basis.span_apply] at eq
    exact sub_eq_zero.mpr eq.symm

#print axioms deficiency
#print axioms kill

/-- Every initial segment has no more hits than the dimension of
its intersection. Here indices already run in decreasing weight order. -/
theorem prefixes (x : I → V) (hx : LinearIndependent ℝ x) :
    ∃ P : V →ₗ[ℝ] H, (∀ v : H, P v = v) ∧
      ∀ U : Finset I, (∀ i ∈ U, ∀ k, k < i → k ∈ U) →
      (U.filter (fun i => P (x i) ≠ 0)).card ≤
        finrank ℝ ((span ℝ (x '' (U : Set I))) ⊓ H : Submodule ℝ V) := by
  obtain ⟨P, fix, zeros⟩ := kill H x
  refine ⟨P, fix, ?_⟩
  intro U closed
  let y := H.mkQ ∘ x
  have upper := initial ℝ y (fun i => i ∈ U) (fun i j h hi => closed i hi j h)
  have fewer : ((pivots ℝ y).filter fun i => i ∈ U).card ≤
      (U.filter fun i => P (x i) = 0).card := by
    apply card_le_card
    intro i hi
    exact mem_filter.mpr ⟨(mem_filter.mp hi).2, zeros i (mem_filter.mp hi).1⟩
  have h : finrank ℝ (span ℝ ((H.mkQ ∘ x) '' (U : Set I))) ≤
      (U.filter fun i => P (x i) = 0).card := upper.trans fewer
  have total := filter_card_add_filter_neg_card_eq_card (s := U) (fun i => P (x i) = 0)
  have exactRank := deficiency H x hx U
  change (U.filter (fun i => ¬ P (x i) = 0)).card ≤ _
  omega

omit [Fintype I] in
/-- Subtract the last weight and sum over the shorter prefix. -/
theorem abel (z : I → ℝ) (bound : ∀ U : Finset I,
      (∀ i ∈ U, ∀ k, k < i → k ∈ U) → ∑ i ∈ U, z i ≤ 0)
    (U : Finset I) (closed : ∀ i ∈ U, ∀ k, k < i → k ∈ U)
    (w : I → ℝ) (dec : Antitone w) (nn : ∀ i ∈ U, 0 ≤ w i) :
    ∑ i ∈ U, w i * z i ≤ 0 := by
  induction U using Finset.induction_on_max generalizing w with
  | h0 => simp
  | step i S lt ih =>
    have ni : i ∉ S := fun h => (lt i h).false
    have sub : ∀ j ∈ S, ∀ k, k < j → k ∈ S := by
      intro j hj k hkj
      rcases mem_insert.mp (closed j (mem_insert_of_mem hj) k hkj) with e | h
      · exact False.elim ((lt_trans hkj (lt j hj)).ne e)
      · exact h
    have small := ih sub (fun j => w j - w i)
      (fun _ _ h => sub_le_sub (dec h) le_rfl)
      (fun j hj => sub_nonneg.mpr (dec (lt j hj).le))
    have last := mul_nonpos_of_nonneg_of_nonpos (nn i (mem_insert_self _ _))
      (bound _ closed)
    simp only [sub_mul, sum_sub_distrib, ← mul_sum] at small
    rw [sum_insert ni] at last ⊢
    rw [mul_add] at last
    linarith

#print axioms prefixes
#print axioms abel

end IndependentTests

namespace IndependentTests
open scoped Classical
variable {I V : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
    [Fintype I] (H : Submodule ℝ V)

noncomputable def hits (x : I → V) (P : V →ₗ[ℝ] H) : I → ℝ :=
  fun i => if P (x i) ≠ 0 then 1 else 0

/-- The intersection estimate is needed only on sublists of the
given independent family. The entries b are permitted hit probabilities. -/
theorem weighted (x : I → V) (hx : LinearIndependent ℝ x)
    (b : I → ℝ) (cap : ∀ U : Finset I,
      (finrank ℝ ((span ℝ (x '' (U : Set I))) ⊓ H : Submodule ℝ V) : ℝ) ≤ ∑ i ∈ U, b i)
    (w : I → ℝ) (pos : ∀ i, 0 ≤ w i) :
    ∃ P : V →ₗ[ℝ] H, (∀ v : H, P v = v) ∧
      ∑ i, w i * hits H x P i ≤ ∑ i, w i * b i := by
  let ranker := Fintype.equivFin I
  let key := fun i => toLex (-w i, ranker i)
  have inj : Function.Injective key := by
    intro i j eq
    exact ranker.injective (congrArg (fun t => (ofLex t).2) eq)
  letI : LinearOrder I := LinearOrder.lift' key inj
  have dec : Antitone w := by
    intro i j le
    change key i ≤ key j at le
    rcases Prod.Lex.le_iff.mp le with lt | ⟨eq, _⟩
    · exact le_of_lt (neg_lt_neg_iff.mp (show -w i < -w j from lt))
    · exact le_of_eq (neg_inj.mp (show -w i = -w j from eq)).symm
  obtain ⟨P, fix, h⟩ := prefixes H x hx
  refine ⟨P, fix, ?_⟩
  have suff : ∀ U : Finset I, (∀ i ∈ U, ∀ k, k < i → k ∈ U) →
      ∑ i ∈ U, (hits H x P i - b i) ≤ 0 := by
    intro U down
    rw [sum_sub_distrib, sub_nonpos]
    apply le_trans _ (cap U)
    simp only [hits, Finset.sum_boole]
    exact_mod_cast h U down
  have goal := abel _ suff univ (by simp) w dec (fun i _ => pos i)
  simpa only [mul_sub, sum_sub_distrib, sub_nonpos] using goal

#print axioms weighted


/-- Separate the finite convex hull of hit patterns from the lower
orthant. A negative coefficient can be clipped to zero since all hits
and budgets are nonnegative. -/
theorem simultaneous (x : I → V) (hx : LinearIndependent ℝ x)
    (b : I → ℝ) (nn : ∀ i, 0 ≤ b i) (cap : ∀ U : Finset I,
      (finrank ℝ ((span ℝ (x '' (U : Set I))) ⊓ H : Submodule ℝ V) : ℝ) ≤ ∑ i ∈ U, b i) :
    ∃ (Ω : Type) (_ : Fintype Ω) (p : Ω → ℝ) (P : Ω → V →ₗ[ℝ] H),
      (∀ t, 0 ≤ p t) ∧ ∑ t, p t = 1 ∧ (∀ t, ∀ v : H, P t v = v) ∧
      ∀ i, ∑ t, p t * hits H x (P t) i ≤ b i := by
  let Z : Set (I → ℝ) := {z | ∃ P : V →ₗ[ℝ] H, (∀ v : H, P v = v) ∧ hits H x P = z}
  have finite : Z.Finite := by
    apply (Set.finite_range (fun U : Finset I => fun i => if i ∈ U then (1 : ℝ) else 0)).subset
    rintro z ⟨P, _, rfl⟩
    refine ⟨univ.filter (fun i => P (x i) ≠ 0), ?_⟩
    ext i
    simp [hits]
  have both : ¬Disjoint (Set.Iic b) (convexHull ℝ Z) := by
    intro sep
    obtain ⟨L, u, v, left, gap, right⟩ :=
      geometric_hahn_banach_closed_compact (convex_Iic b) isClosed_Iic
        (convex_convexHull ℝ Z) finite.isCompact_convexHull sep
    let e : I → I → ℝ := fun i => Pi.single i (1 : ℝ)
    have expand : ∀ z : I → ℝ, L z = ∑ i, L (e i) * z i := by
      intro z
      have eq : ∑ i, z i • e i = z := by
        ext j
        rw [sum_apply]
        simp [e, Pi.single_apply, mul_ite]
      conv => lhs; rw [← eq, map_sum]
      exact sum_congr rfl fun i _ => by rw [map_smul, smul_eq_mul, mul_comm]
    let w := fun i => max (L (e i)) 0
    obtain ⟨P, fix, cost⟩ := weighted H x hx b cap w (fun _ => le_max_right _ _)
    let y := fun i => if 0 ≤ L (e i) then b i else 0
    have low : y ∈ Set.Iic b := by
      intro i
      dsimp [y]
      split
      · exact le_rfl
      · exact nn i
    have crash : L (hits H x P) ≤ L y := by
      rw [expand, expand]
      apply le_trans _ (cost.trans _)
      · refine sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (le_max_left _ _) ?_
        unfold hits
        split <;> simp
      · apply sum_le_sum
        intro i _
        by_cases h : 0 ≤ L (e i)
        · simp [w, y, h, max_eq_left h]
        · simp [w, y, h, max_eq_right (le_of_not_ge h)]
    exact (not_lt_of_ge crash) ((left y low).trans (gap.trans
      (right _ (subset_convexHull ℝ Z (show hits H x P ∈ Z from ⟨P, fix, rfl⟩)))))
  obtain ⟨z, le, hz⟩ := Set.not_disjoint_iff.mp both
  obtain ⟨Ω, fint, p, v, nonneg, mass, mem, mean⟩ :=
    mem_convexHull_iff_exists_fintype.mp hz
  change ∀ t, ∃ P : V →ₗ[ℝ] H, (∀ r : H, P r = r) ∧ hits H x P = v t at mem
  choose P fixed val using mem
  refine ⟨Ω, fint, p, P, nonneg, mass, fixed, ?_⟩
  intro i
  have eq := congrFun mean i
  rw [sum_apply] at eq
  simpa only [val, Pi.smul_apply, smul_eq_mul] using
    (show ∑ t, p t * v t i ≤ b i by simpa using eq.le.trans (le i))

#print axioms simultaneous

end IndependentTests
