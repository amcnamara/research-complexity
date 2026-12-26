import Exact
import Square
import Mathlib.Data.Fintype.Sum
import Mathlib.Logic.Equiv.Set

open Finset Real
open scoped Classical
noncomputable section
namespace BoardReplication

variable {C R : Type*} [Fintype C] [Fintype R] [DecidableEq C] [DecidableEq R]

/-- Pad all the way to 2n. Each injection has n! distinct extensions. -/
theorem double_pad {X : Type*} [Fintype X] (m : Fintype.card R = 2 * Fintype.card C)
    (A : C → Finset R) (f : X → C ↪ R) (hf : Function.Injective f)
    (ok : ∀ x j, f x j ∈ A j) :
    (Fintype.card X : ℝ) * (Fintype.card C).factorial ≤
      exp ((∑ j, rate (A j).card) + Fintype.card C * rate (2 * Fintype.card C)) := by
  let extra (x : X) : C ≃ ↥(Set.range (f x))ᶜ := Fintype.equivOfCardEq (by
    rw [Fintype.card_compl_set, Fintype.card_range, m]
    omega)
  let g : (X × Equiv.Perm C) → (C ⊕ C) ≃ R := fun p =>
    ((Equiv.ofInjective (f p.1) (f p.1).injective).sumCongr
      (p.2.trans (extra p.1))).trans (Equiv.Set.sumCompl (Set.range (f p.1)))
  have hg : Function.Injective g := by
    rintro ⟨x,σ⟩ ⟨y,τ⟩ h
    have eq : x = y := hf (Function.Embedding.ext fun j =>
      congrArg (fun v : (C ⊕ C) ≃ R => v (Sum.inl j)) h)
    subst y
    have ep : σ = τ := Equiv.ext fun j => (extra x).injective (Subtype.ext
      (congrArg (fun v : (C ⊕ C) ≃ R => v (Sum.inr j)) h))
    rw [ep]
  let B : C ⊕ C → Finset R := Sum.elim A (fun _ => univ)
  have valid : ∀ p j, g p j ∈ B j := by
    rintro p (j|j)
    · exact ok p.1 j
    · exact mem_univ _
  have h := square B g hg valid
  rw [Fintype.card_prod, Fintype.card_perm, Nat.cast_mul, Fintype.sum_sum_type] at h
  simpa [B, m] using h

omit [Fintype R] in
/-- Embed every surviving subset of forbidden cells as a distinct injection.
    We can charge the whole mask, including any unused positions. -/
lemma assignment (i : R) (P Z : Finset (R × C)) (hd : Disjoint P Z) :
    ∃ f : ↥(choices i P Z) → C ↪ R, Function.Injective f ∧
      ∀ T j, f T j ∈ (fiber (P ∪ Z) j).image Prod.fst := by
  have covered : ∀ T : ↥(choices i P Z), ∀ j : C, ∃ r, (r,j) ∈ P ∪ T.val := by
    intro T j
    have h : full i (P ∪ T.val) := (mem_filter.mp T.property).2
    have all : (P ∪ T.val).image Prod.snd = univ :=
      (card_eq_iff_eq_univ _).mp ((card_image_iff.mpr h.1.2).trans h.2.2)
    have hj : j ∈ (P ∪ T.val).image Prod.snd := by rw [all]; exact mem_univ _
    obtain ⟨⟨r,k⟩,hr,he⟩ := mem_image.mp hj
    exact ⟨r, by rw [← he]; exact hr⟩
  choose x hx using covered
  have inside (T : ↥(choices i P Z)) : T.val ⊆ Z :=
    mem_powerset.mp (mem_filter.mp T.property).1
  have mat (T : ↥(choices i P Z)) : matching (P ∪ T.val) := (mem_filter.mp T.property).2.1
  let f : ↥(choices i P Z) → C ↪ R := fun T => ⟨x T, fun j k h =>
    congrArg Prod.snd ((mat T).1 (hx T j) (hx T k) h)⟩
  have recover (T U : ↥(choices i P Z)) (h : f T = f U) : T.val ⊆ U.val := by
    rintro ⟨r,j⟩ hr
    have eq : (x T j,j) = (r,j) :=
      (mat T).2 (hx T j) (mem_union_right P hr) rfl
    have e : x T j = x U j := congrArg (fun v : C ↪ R => v j) h
    rw [e] at eq
    have hu : (r,j) ∈ P ∪ U.val := eq ▸ hx U j
    exact (mem_union.mp hu).resolve_left (fun hp => disjoint_left.mp hd hp (inside T hr))
  refine ⟨f, fun T U h => Subtype.ext (Subset.antisymm (recover T U h) (recover U T h.symm)),
    fun T j => ?_⟩
  exact mem_image.mpr ⟨(x T j,j), mem_filter.mpr
    ⟨(union_subset_union Subset.rfl (inside T)) (hx T j),rfl⟩,rfl⟩

/-- For any nonzero response obtain column counts of total size at most the
    mask degree. The factorial in the log is the padding correction. -/
lemma response (m : Fintype.card R = 2 * Fintype.card C)
    (P Z : Finset (R × C)) (tag : Option R) (ok : legal P Z tag)
    (hp : 0 < |test (value P Z)|) :
    ∃ a : C → ℕ, (∀ j, 1 ≤ a j ∧ a j ≤ 2 * Fintype.card C) ∧
      (∑ j, a j) ≤ (P ∪ Z).card ∧
      log |test (value P Z)| + log ((Fintype.card C).factorial : ℝ) ≤
        (∑ j, rate (a j)) + Fintype.card C * rate (2 * Fintype.card C) := by
  cases tag with
  | none =>
    have hz : test (value P Z) = test (fun _ : Finset (R × C) => 0) := by
      refine supported fun X hx => ?_
      have hn : ¬P ⊆ X := fun hs => ok.2 ⟨hx.1.mono hs,hx.2.mono hs⟩
      simp [value, monomial, hn]
    rw [hz] at hp
    simp [test, diff] at hp
  | some i =>
    have eq : value P Z = mask i P Z := by
      funext X
      by_cases h : Disjoint Z X
      · have hf : free i X := fun j hj => disjoint_left.mp h (ok.2 j) hj
        simp [value, mask, rowMon, hf]
      · simp [value, mask, h]
    have count : |test (value P Z)| = ((choices i P Z).card : ℝ) := by
      rw [eq, signed _ _ _ ok.1, abs_mul, abs_pow, abs_neg, abs_one,
        one_pow, one_mul, abs_of_nonneg (Nat.cast_nonneg _)]
    obtain ⟨f,hf,allowed⟩ := assignment i P Z ok.1
    let A := fun j => (fiber (P ∪ Z) j).image Prod.fst
    refine ⟨fun j => (A j).card, ?_, ?_, ?_⟩
    · rw [count, Nat.cast_pos] at hp
      obtain ⟨x,hx⟩ := card_pos.mp hp
      intro j
      exact ⟨card_pos.mpr ⟨_,allowed ⟨x,hx⟩ j⟩, (A j).card_le_univ.trans_eq m⟩
    · apply le_trans (b := ∑ j, (fiber (P ∪ Z) j).card)
      · exact sum_le_sum fun _ _ => card_image_le
      · exact le_of_eq (by simpa [fiber] using
          sum_card_fiberwise_eq_card_filter (P ∪ Z) (univ : Finset C) Prod.snd)
    · have h := double_pad m A f hf allowed
      rw [Fintype.card_coe, ← count] at h
      have hfac : 0 < ((Fintype.card C).factorial : ℝ) := Nat.cast_pos.mpr (Nat.factorial_pos _)
      have res := log_le_log (mul_pos hp hfac) h
      rw [log_mul hp.ne' hfac.ne', log_exp] at res
      exact res

/-- One nonzero response suffices, chosen after restricting to the support. -/
theorem profile {I : Type*} (s : Finset I) (c : I → ℝ)
    (P Z : I → Finset (R × C)) (tag : I → Option R) (D : ℕ)
    (m : Fintype.card R = 2 * Fintype.card C)
    (ok : ∀ j ∈ s, legal (P j) (Z j) (tag j))
    (degree : ∀ j ∈ s, c j ≠ 0 → (P j ∪ Z j).card ≤ D)
    (identity : ∀ X, ∑ j ∈ s, c j * value (P j) (Z j) X = 1) :
    ∃ a : C → ℕ, (∀ j, 1 ≤ a j ∧ a j ≤ 2 * Fintype.card C) ∧
      (∑ j, a j) ≤ D ∧
      2 * log ((Fintype.card C).factorial : ℝ) ≤
        log (∑ j ∈ s, |c j|) + (∑ j, rate (a j)) +
          Fintype.card C * rate (2 * Fintype.card C) := by
  let T := fun j => test (value (P j) (Z j))
  have same : test (fun X => ∑ j ∈ s, c j * value (P j) (Z j) X) =
      test (monomial ∅) :=
    supported fun X _ => by rw [identity X]; simp [monomial]
  rw [test_sum s c (fun j => value (P j) (Z j)), on_monomial] at same
  have eq : (∑ j ∈ s, c j * T j) = ((Fintype.card C).factorial : ℝ) :=
    same.trans (by simp [moment, matching])
  have hf : 0 < ((Fintype.card C).factorial : ℝ) := Nat.cast_pos.mpr (Nat.factorial_pos _)
  have hx : (s.filter fun j => c j ≠ 0).Nonempty := by
    by_contra h
    have e : ∀ j ∈ s, c j = 0 :=
      fun j hj => by_contra fun hh => h ⟨j,mem_filter.mpr ⟨hj,hh⟩⟩
    have z := sum_eq_zero (s := s) (f := fun j => c j * T j)
      (fun j hj => by simp [e j hj])
    exact hf.ne' (eq.symm.trans z)
  obtain ⟨k,hk,hmax⟩ := exists_max_image _ (fun j => |T j|) hx
  obtain ⟨hks,hkc⟩ := mem_filter.mp hk
  have bound : ((Fintype.card C).factorial : ℝ) ≤ (∑ j ∈ s, |c j|) * |T k| := by
    calc
      _ = |∑ j ∈ s, c j * T j| := by rw [eq, abs_of_pos hf]
      _ ≤ ∑ j ∈ s, |c j * T j| := abs_sum_le_sum_abs _ _
      _ ≤ _ := by
        rw [sum_mul]
        refine sum_le_sum fun j hj => ?_
        by_cases hc : c j = 0
        · simp [hc]
        rw [abs_mul]
        exact mul_le_mul_of_nonneg_left (hmax j (mem_filter.mpr ⟨hj,hc⟩)) (abs_nonneg _)
  have hm : 0 < ∑ j ∈ s, |c j| :=
    sum_pos' (fun _ _ => abs_nonneg _) ⟨k,hks,abs_pos.mpr hkc⟩
  have hp : 0 < |T k| := pos_of_mul_pos_right (hf.trans_le bound) hm.le
  obtain ⟨a,ha,hs,hl⟩ := response m _ _ _ (ok k hks) hp
  refine ⟨a,ha,hs.trans (degree k hks hkc),?_⟩
  have h := log_le_log hf bound
  rw [log_mul hm.ne' hp.ne'] at h
  dsimp only [T] at h
  linarith

#print axioms double_pad
#print axioms assignment
#print axioms response
#print axioms profile

end BoardReplication
