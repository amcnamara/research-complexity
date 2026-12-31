import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Basis.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring

/- Simultaneous real spanning on overlapping supports.
   Assign one vector to a word, even if many columns use the word.
   All counting is over finite sets. No transfer between fields is required. -/
namespace SlqSpanning
open Finset Module Submodule
noncomputable section
open scoped Classical

abbrev Bit (D : ℕ) := Fin D → Bool
abbrev Space (D : ℕ) := Submodule ℝ (Fin D → ℝ)

variable {D : ℕ}
def entry (b : Bit D) (i : Fin D) : ℤ := if b i then 1 else 0
def point (b : Bit D) (i : Fin D) : ℝ := entry b i

theorem cube (V : Space D) (s : Finset (Bit D))
    (h : ∀ x ∈ s, ∀ y ∈ s, point x - point y ∈ V) : s.card ≤ 2^finrank ℝ V := by
  suffices ∀ n : ℕ, ∀ (U : Space D) (t : Finset (Bit D)), finrank ℝ U = n →
      (∀ x ∈ t, ∀ y ∈ t, point x - point y ∈ U) → t.card ≤ 2^n from this _ _ _ rfl h
  intro n
  induction n using Nat.strong_induction_on with
  | h n ih =>
    intro U t hn ht
    by_cases few : t.card ≤ 1
    · exact few.trans (Nat.pow_pos (by decide))
    obtain ⟨x, hx, y, hy, hxy⟩ := one_lt_card.mp (Nat.lt_of_not_le few)
    obtain ⟨i, hi⟩ : ∃ i, x i ≠ y i := by
      by_contra he
      exact hxy (funext fun i => by by_contra hne; exact he ⟨i, hne⟩)
    let f : (Fin D → ℝ) →ₗ[ℝ] ℝ := LinearMap.proj i
    let W : Space D := U ⊓ LinearMap.ker f
    have hW : W < U := by
      refine lt_of_le_of_ne inf_le_left (fun eq => ?_)
      have he : U ≤ W := eq.ge
      have hv := (he (ht x hx y hy)).2
      change point x i - point y i = 0 at hv
      cases ha : x i <;> cases hb : y i <;> simp [point, entry, ha, hb] at hi hv
    have lt : finrank ℝ W < n := hn ▸ Submodule.finrank_lt_finrank_of_lt hW
    have part (b : Bool) : (t.filter (fun z => z i = b)).card ≤ 2^finrank ℝ W := by
      refine ih _ lt W _ rfl ?_
      intro a ha c hc
      obtain ⟨ma, ea⟩ := mem_filter.mp ha
      obtain ⟨mc, ec⟩ := mem_filter.mp hc
      refine ⟨ht a ma c mc, ?_⟩
      change point a i - point c i = 0
      simp [point, entry, ea, ec]
    have hh := Nat.add_le_add (part true) (part false)
    have cover : t ⊆ t.filter (fun z => z i = true) ∪ t.filter (fun z => z i = false) := by
      intro z hz
      cases he : z i <;> simp [hz, he]
    refine (card_le_card cover).trans ((card_union_le _ _).trans (hh.trans ?_))
    rw [← Nat.mul_two, ← pow_succ]
    exact Nat.pow_le_pow_right (by decide) lt

def debt (U : Space D) := 2^(D - finrank ℝ U) - 1
def extend (U : Space D) (b : Bit D) := span ℝ {point b} ⊔ U

theorem dim_le (U : Space D) : finrank ℝ U ≤ D := by
  simpa only [finrank_pi, Fintype.card_fin] using U.finrank_le

theorem halve (U : Space D) :
    (∑ b : Bit D, 2 * debt (extend U b)) ≤ 2^D * debt U := by
  let c := D - finrank ℝ U
  have casesBound (b : Bit D) : 2 * debt (extend U b) + 1 ≤
      debt U + (if point b ∈ U then 1 else 0) * 2^c := by
    have hd : debt U + 1 = 2^c := Nat.sub_add_cancel (Nat.pow_pos (by decide))
    by_cases hb : point b ∈ U
    · rw [if_pos hb, one_mul, show extend U b = U from
        sup_eq_right.mpr ((span_singleton_le_iff_mem _ _).mpr hb)]
      omega
    · have hlt : U < extend U b := by
        refine lt_of_le_of_ne le_sup_right (fun eq => hb (eq.ge ?_))
        exact (le_sup_left : span ℝ {point b} ≤ extend U b) (subset_span (Set.mem_singleton _))
      have q := Submodule.finrank_lt_finrank_of_lt hlt
      have up := dim_le (extend U b)
      have hp : 2^(D - finrank ℝ (extend U b) + 1) ≤ (2:ℕ)^c :=
        Nat.pow_le_pow_right (by decide) (by unfold c; omega)
      rw [pow_succ] at hp
      rw [if_neg hb, zero_mul, add_zero]
      have hd' : debt (extend U b) + 1 = 2^(D - finrank ℝ (extend U b)) :=
        Nat.sub_add_cancel (Nat.pow_pos (by decide))
      omega
  have count : (univ.filter (fun b : Bit D => point b ∈ U)).card * 2^c ≤ 2^D := by
    refine (Nat.mul_le_mul_right _ (cube U _ ?_)).trans ?_
    · intro x hx y hy
      exact U.sub_mem (mem_filter.mp hx).2 (mem_filter.mp hy).2
    · rw [← pow_add, Nat.add_sub_of_le (dim_le U)]
  have h := sum_le_sum (s := univ) (fun b _ => casesBound b)
  have hc : Fintype.card (Bit D) = 2^D := by simp [Bit, Fintype.card_fun]
  rw [sum_add_distrib, sum_add_distrib, ← sum_mul, sum_boole] at h
  simp only [sum_const, card_univ, hc, smul_eq_mul, mul_one, Nat.cast_id] at h
  omega

#print axioms cube
#print axioms halve

variable {I : Type} [DecidableEq I]

def seen (p : I → Bit D) (s : Finset I) : Space D :=
  span ℝ ((point ∘ p) '' (s : Set I))

def score (p : I → Bit D) (s T : Finset I) : ℕ :=
  let active := s.filter (· ∈ T)
  2^active.card * debt (seen p active)

theorem next (p : I → Bit D) (s T : Finset I) (i : I) (hi : i ∉ s) :
    (∑ b : Bit D, score (Function.update p i b) (insert i s) T) ≤
       ∑ _b : Bit D, score p s T := by
  let A := s.filter (· ∈ T)
  have ha : i ∉ A := fun he => hi (mem_filter.mp he).1
  have he (b : Bit D) : (point ∘ Function.update p i b) '' (A : Set I) =
      (point ∘ p) '' (A : Set I) := by
    apply Set.EqOn.image_eq
    intro x hx
    have hx' : x ≠ i := by rintro rfl; exact ha hx
    simp [Function.update_of_ne hx']
  by_cases h : i ∈ T
  · have hs (b : Bit D) : score (Function.update p i b) (insert i s) T =
        2^A.card * (2 * debt (extend (seen p A) b)) := by
      unfold score
      rw [filter_insert, if_pos h]
      change 2^(insert i A).card * debt (seen _ (insert i A)) = _
      rw [card_insert_of_not_mem ha, pow_succ, Nat.mul_assoc, seen, coe_insert, Set.image_insert_eq,
        he, Function.comp_apply, Function.update_self, span_insert]
      rfl
    simp_rw [hs]
    rw [← mul_sum, sum_const, card_univ]
    have hc : Fintype.card (Bit D) = 2^D := by simp [Bit, Fintype.card_fun]
    rw [hc, smul_eq_mul]
    exact (Nat.mul_le_mul_left _ (halve (seen p A))).trans
      (Nat.mul_left_comm _ _ _).le
  · refine sum_le_sum fun b _ => le_of_eq ?_
    unfold score
    rw [filter_insert, if_neg h]
    change 2^A.card * debt (seen _ A) = 2^A.card * debt (seen _ A)
    rw [seen, he]
    rfl

/-- Charge each still missing dimension through the rank deficit.
    Select one binary vector shared across all supports containing the new word. -/
theorem fill {J : ℕ} (D : ℕ) (T : Fin J → Finset I) (s : Finset I) :
    ∃ p : I → Bit D, (∑ j, score p s (T j)) ≤ J * (2^D - 1) := by
  induction s using Finset.induction_on with
  | empty =>
    refine ⟨fun _ _ => false, ?_⟩
    calc
      _ = ∑ _j : Fin J, (2^D - 1 : ℕ) := by
        refine sum_congr rfl fun j _ => ?_
        have he : (∅ : Finset I).filter (· ∈ T j) = ∅ := by ext; simp
        unfold score
        rw [he]
        change 2^(∅ : Finset I).card * debt (seen _ ∅) = _
        rw [card_empty, pow_zero, one_mul, debt, seen, coe_empty, Set.image_empty,
          span_empty, finrank_bot, Nat.sub_zero]
      _ ≤ _ := by simp
  | @insert i s hi ih =>
    obtain ⟨p, hp⟩ := ih
    have h := sum_le_sum (s := univ) (fun j _ => next p s (T j) i hi)
    rw [sum_comm, sum_comm (s := univ) (t := univ) (f := fun j (_ : Bit D) => score p s (T j))] at h
    obtain ⟨b, _, hb⟩ := exists_le_of_sum_le univ_nonempty h
    exact ⟨Function.update p i b, hb.trans hp⟩

theorem simultaneous {J : ℕ} (D : ℕ) (T : Fin J → Finset I)
    (big : ∀ j, J * (2^D - 1) < 2^(T j).card) :
    ∃ p : I → Bit D, ∀ j, seen p (T j) = ⊤ := by
  let all := univ.biUnion T
  obtain ⟨p, hp⟩ := fill D T all
  refine ⟨p, fun j => ?_⟩
  have hj : score p all (T j) < 2^(T j).card :=
    (single_le_sum (f := fun e => score p all (T e)) (fun _ _ => Nat.zero_le _)
      (mem_univ j)).trans_lt (hp.trans_lt (big j))
  have he : all.filter (· ∈ T j) = T j := by
    ext x
    rw [mem_filter]
    exact ⟨fun h => h.2, fun h => ⟨mem_biUnion.mpr ⟨j, mem_univ j, h⟩, h⟩⟩
  unfold score at hj
  rw [he] at hj
  by_contra ne
  have hr := Submodule.finrank_lt ne
  rw [finrank_pi, Fintype.card_fin] at hr
  have hpow : 2^1 ≤ (2:ℕ)^(D - finrank ℝ (seen p (T j))) :=
    Nat.pow_le_pow_right (by decide) (by omega)
  have hpos : 0 < debt (seen p (T j)) := by unfold debt; omega
  exact (not_le_of_gt hj) (Nat.le_mul_of_pos_right _ hpos)

#print axioms simultaneous


/-- Choose exactly D words in each support. Coefficients for an arbitrary
    real target are allowed. The vector at each word remains binary. -/
theorem chooseRows {J : ℕ} (D : ℕ) (T : Fin J → Finset I)
    (big : ∀ j, J * (2^D - 1) < 2^(T j).card) :
    ∃ (p : I → Fin D → ℤ) (a : Fin J → Fin D → I),
      (∀ w h, |p w h| ≤ 1) ∧ (∀ j k, a j k ∈ T j) ∧
      ∀ j (v : Fin D → ℝ), ∃ u : Fin D → ℝ, ∀ h, (∑ k, u k * (p (a j k) h : ℝ)) = v h := by
  obtain ⟨p, hp⟩ := simultaneous D T big
  have get (j : Fin J) : ∃ a : Fin D → I, (∀ k, a k ∈ T j) ∧
      ∀ v : Fin D → ℝ, ∃ u : Fin D → ℝ, ∀ h, (∑ k, u k * point (p (a k)) h) = v h := by
    let g : ↥(T j) → (Fin D → ℝ) := fun w => point (p w)
    have hg : span ℝ (Set.range g) = ⊤ := by
      have hh := hp j
      rw [seen, Set.image_eq_range] at hh
      exact hh
    obtain ⟨K, f, inj, hs, lin⟩ := exists_linearIndependent' ℝ g
    letI : Finite K := Finite.of_injective _ inj
    letI : Fintype K := Fintype.ofFinite K
    let basis := Basis.mk lin (hs.trans hg).ge
    have hc : Fintype.card K = D := by
      rw [← finrank_eq_card_basis basis, finrank_pi, Fintype.card_fin]
    let e := Fintype.equivFinOfCardEq hc
    refine ⟨fun k => f (e.symm k), fun k => (f (e.symm k)).property, fun v => ?_⟩
    refine ⟨fun i => (basis.reindex e).repr v i, fun h => ?_⟩
    have eq := congrFun ((basis.reindex e).sum_repr v) h
    rw [sum_apply] at eq
    simpa only [Basis.coe_reindex, Function.comp_apply, basis, Basis.mk_apply, Pi.smul_apply,
      smul_eq_mul, g] using eq
  choose a ha he using get
  refine ⟨entry ∘ p, a, ?_, ha, he⟩
  intro w h
  simp only [Function.comp_apply, entry]
  split <;> decide

#print axioms chooseRows

end
end SlqSpanning
