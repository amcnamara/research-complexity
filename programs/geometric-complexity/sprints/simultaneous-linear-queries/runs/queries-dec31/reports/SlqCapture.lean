import SlqStep
import Mathlib.Data.Finset.Powerset
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas

/- An exact partial-capture test for an arbitrary real dictionary.
   Only the integer requests are counted. The matrix, the measurements
   and all decoding coefficients remain real. -/
namespace SlqCapture
open SlqQuery Finset Module Submodule
noncomputable section
open scoped Classical

variable {u : ℕ}

def point (a : Request u) (i : Fin u) : ℝ := (a i).val

/-- Slice by any coordinate separating two points of the family.
    This is the arbitrary-alphabet version of SlqSpanning.cube. -/
theorem grid (hu : 0 < u) (V : Submodule ℝ (Fin u → ℝ)) (A : Finset (Request u))
    (h : ∀ x ∈ A, ∀ y ∈ A, point x - point y ∈ V) :
    A.card ≤ (u^4)^finrank ℝ V := by
  suffices ∀ n : ℕ, ∀ (U : Submodule ℝ (Fin u → ℝ)) (t : Finset (Request u)),
      finrank ℝ U = n → (∀ x ∈ t, ∀ y ∈ t, point x - point y ∈ U) →
      t.card ≤ (u^4)^n from this _ _ _ rfl h
  intro n
  induction n using Nat.strong_induction_on with
  | h n ih =>
    intro U t hn ht
    by_cases few : t.card ≤ 1
    · exact few.trans (Nat.pow_pos (Nat.pow_pos hu))
    obtain ⟨x,hx,y,hy,hxy⟩ := one_lt_card.mp (Nat.lt_of_not_le few)
    obtain ⟨i,hi⟩ : ∃ i, x i ≠ y i := by
      by_contra he
      exact hxy (funext fun i => by by_contra hne; exact he ⟨i,hne⟩)
    let W := U ⊓ LinearMap.ker (LinearMap.proj i : (Fin u → ℝ) →ₗ[ℝ] ℝ)
    have hW : W < U := by
      apply lt_of_le_of_ne inf_le_left
      intro eq
      have he : U ≤ W := eq.ge
      have hz : point x i - point y i = 0 := (he (ht x hx y hy)).2
      exact hi (Fin.ext (Nat.cast_injective (R := ℝ) (sub_eq_zero.mp hz)))
    have lt : finrank ℝ W < n := hn ▸ Submodule.finrank_lt_finrank_of_lt hW
    have part (b : Fin (u^4)) :
        (t.filter (fun z => z i = b)).card ≤ (u^4)^finrank ℝ W := by
      refine ih _ lt W _ rfl ?_
      intro a ha c hc
      obtain ⟨ma, ea⟩ := mem_filter.mp ha
      obtain ⟨mc, ec⟩ := mem_filter.mp hc
      refine ⟨ht a ma c mc, ?_⟩
      change point a i - point c i = 0
      simp [point, ea, ec]
    have bound := sum_le_sum (s := univ) (fun b _ => part b)
    rw [sum_card_fiberwise_eq_card_filter, sum_const, card_univ, Fintype.card_fin,
      smul_eq_mul, ← pow_succ'] at bound
    simpa using bound.trans (Nat.pow_le_pow_right (Nat.pow_pos hu) lt)

theorem cells {I M : Type} [AddCommGroup M] [Module ℝ M] (D : I → M) (S : Finset I) :
    finrank ℝ (span ℝ (D '' (S : Set I))) ≤ S.card := by
  letI := (S.finite_toSet.image D).fintype
  have le := finrank_span_le_card (R := ℝ) (D '' (S : Set I))
  rw [show (D '' (S : Set I)).toFinset = S.image D by ext; simp] at le
  exact le.trans card_image_le

/-- Joint recovery of d independent requests needs u*d dimensions. -/
theorem joint {B : Type} [Fintype B] (a : B → Request u)
    (ind : LinearIndependent ℝ (point ∘ a)) (D : Store u) (S : Policy u)
    (ok : spans D S) (Y : Finset (Index u)) (cover : ∀ b, S (a b) ⊆ Y) :
    Fintype.card B * u ≤ Y.card := by
  let V := span ℝ (D '' (Y : Set (Index u)))
  let L : (B → Fin u → ℝ) →ₗ[ℝ] Square u :=
    ∑ b, (SlqCheck.outer (a b)).comp (LinearMap.proj b)
  have hv (c : B → Fin u → ℝ) : L c ∈ V := by
    unfold L
    rw [LinearMap.sum_apply]
    apply Submodule.sum_mem
    intro b _
    exact Submodule.span_mono (Set.image_mono (show (S (a b) : Set (Index u)) ⊆ Y
      from cover b)) (ok (a b) (c b))
  have ker (c : B → Fin u → ℝ) (hz : L c = 0) : c = 0 := by
    funext b j
    refine (Fintype.linearIndependent_iff.mp ind (fun t => c t j) ?_ b)
    funext i
    have he := congrFun (congrFun hz i) j
    simp only [L, LinearMap.sum_apply, LinearMap.comp_apply, LinearMap.proj_apply,
      sum_apply, SlqCheck.outer, LinearMap.coe_mk, AddHom.coe_mk, Pi.zero_apply] at he
    simpa [sum_apply, point, mul_comm] using he
  have inj : Function.Injective (L.codRestrict V hv) := by
    intro c d eq
    exact sub_eq_zero.mp (ker _ (by rw [map_sub]; exact sub_eq_zero.mpr (congrArg Subtype.val eq)))
  have rank := LinearMap.finrank_le_finrank_of_injective inj
  have h := rank.trans (cells D Y)
  simpa [finrank_pi_fintype,finrank_pi] using h

/-- A fixed sample of w labels that leaves at most u-j other labels per
    request can cover at most K^(w/j) requests, including zero. -/
theorem captured (hu : 0 < u) (D : Store u) (S : Policy u) (ok : spans D S)
    (X : Finset (Index u)) {j : ℕ} (hj : 0 < j) (ju : j ≤ u)
    (A : Finset (Request u)) (miss : ∀ a ∈ A, (S a \ X).card ≤ u - j) :
    A.card ≤ (u^4)^(X.card / j) := by
  let v : A → Fin u → ℝ := fun a => point a.val
  obtain ⟨B,f,hf,eq,ind⟩ := exists_linearIndependent' ℝ v
  letI := Fintype.ofInjective f hf
  let a : B → Request u := fun b => (f b).val
  let Q (b : B) := S (a b) \ X
  let Y := X ∪ univ.biUnion Q
  have cover (b : B) : S (a b) ⊆ Y := by
    intro i hi
    by_cases h : i ∈ X
    · exact mem_union_left _ h
    · exact mem_union_right _ (mem_biUnion.mpr ⟨b,mem_univ _,mem_sdiff.mpr ⟨hi,h⟩⟩)
  have low := joint a ind D S ok Y cover
  have rem : (univ.biUnion Q).card ≤ Fintype.card B * (u-j) := by
    refine card_biUnion_le.trans ?_
    have h := sum_le_sum (s := univ) (fun b _ => miss (a b) (f b).property)
    simpa [Q] using h
  have count : Fintype.card B ≤ X.card / j := by
    have h := low.trans ((card_union_le _ _).trans (Nat.add_le_add_left rem _))
    rw [Nat.mul_sub, ← Nat.add_sub_assoc (Nat.mul_le_mul_left _ ju)] at h
    apply (Nat.le_div_iff_mul_le hj).mpr
    have := Nat.mul_le_mul_left (Fintype.card B) ju
    omega
  let V := span ℝ (Set.range v)
  have rank : finrank ℝ V ≤ Fintype.card B := by
    unfold V
    rw [← eq]
    have hn := cells (v ∘ f) univ
    rw [card_univ] at hn
    apply le_trans _ hn
    apply Submodule.finrank_mono
    apply Submodule.span_mono
    rintro _ ⟨b,rfl⟩
    exact ⟨b,mem_univ _,rfl⟩
  have mem (x : Request u) (hx : x ∈ A) : point x ∈ V :=
    subset_span (Set.mem_range.mpr ⟨⟨x,hx⟩,rfl⟩)
  have bound := grid hu V A (fun x hx y hy => V.sub_mem (mem x hx) (mem y hy))
  exact bound.trans (Nat.pow_le_pow_right (Nat.pow_pos hu) (rank.trans count))

#print axioms grid
#print axioms joint
#print axioms captured
end
end SlqCapture
