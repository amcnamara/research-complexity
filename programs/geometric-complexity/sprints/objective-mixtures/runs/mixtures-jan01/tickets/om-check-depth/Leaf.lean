import Depth
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Powerset
import Mathlib.Tactic.FieldSimp

/-! A symmetric finite witness for the ordinary leaf, followed by
the implication for the exact predicate of the depth review. -/
namespace KnownZeroDepth
open Finset
open scoped Classical
noncomputable section
variable {k s : ℕ} {M : Type*} [Fintype M]

omit [Fintype M] in
lemma degree (P : Labels k) {i : Fin k} (hi : i ∈ P) (hs : 0 < s) :
    ((P.powersetCard s).filter fun S => i ∈ S).card =
      (P.card - 1).choose (s-1) := by
  rw [← card_erase_of_mem hi, ← card_powersetCard]
  refine card_bij (fun S _ => S.erase i) ?_ ?_ ?_
  · intro S hS
    obtain ⟨hp,hiS⟩ := mem_filter.mp hS
    obtain ⟨sub,ce⟩ := mem_powersetCard.mp hp
    exact mem_powersetCard.mpr
      ⟨erase_subset_erase _ sub, by rw [card_erase_of_mem hiS, ce]⟩
  · intro S hS T hT he
    change S.erase i = T.erase i at he
    rw [← insert_erase (mem_filter.mp hS).2, ← insert_erase (mem_filter.mp hT).2, he]
  · intro T hT
    obtain ⟨ht,hc⟩ := mem_powersetCard.mp hT
    have hn : i ∉ T := fun h => not_mem_erase _ _ (ht h)
    refine ⟨insert i T, ?_, erase_insert hn⟩
    rw [mem_filter,mem_powersetCard,card_insert_of_not_mem hn]
    exact ⟨⟨insert_subset hi (ht.trans (erase_subset _ _)),by omega⟩,mem_insert_self _ _⟩

/-- Ordinary singleton and pair masses, on any finite list of sets. -/
def single (v : M → Labels k) (w : M → ℝ) (i : Fin k) :=
  ∑ a, if i ∈ v a then w a else 0

def pair (v : M → Labels k) (w : M → ℝ) (i l : Fin k) :=
  ∑ a, if i ∈ v a ∧ l ∈ v a then w a else 0

/-- For a large trace give every s-subset the reciprocal of its degree.
For a short trace simply put unit mass on the whole trace. -/
theorem split_trace (P : Labels k) (hs : 0 < s) :
    ∃ z : Labels k → ℝ,
      (∀ S, 0 ≤ z S) ∧ (∀ S, z S ≠ 0 → S ⊆ P ∧ S.card ≤ s) ∧
      (∀ i, single id z i = if i ∈ P then 1 else 0) ∧
      (s:ℝ) * (∑ S, z S) ≤ (s:ℝ) + (if s < P.card then (P.card:ℝ) else 0) := by
  by_cases hp : P.card ≤ s
  · let z := fun S => if S = P then (1:ℝ) else 0
    refine ⟨z, ?_, ?_, ?_, ?_⟩
    · intro S; unfold z; split <;> simp
    · intro S h
      have he : S = P := by by_contra ne; simp [z,ne] at h
      exact he.symm ▸ (show P ⊆ P ∧ P.card ≤ s from ⟨Subset.rfl,hp⟩)
    · intro i
      unfold single
      rw [sum_eq_single P]
      · simp [z]
      · intro S _ h; simp [z,h]
      · simp
    · simp [z,not_lt.mpr hp]
  have hm : 0 < P.card := by omega
  let b := (P.card-1).choose (s-1)
  have bp : 0 < (b:ℝ) := by
    exact_mod_cast (Nat.choose_pos (show s-1 ≤ P.card-1 by omega))
  let H := P.powersetCard s
  let z (S : Labels k) := if S ∈ H then (b:ℝ)⁻¹ else 0
  refine ⟨z, ?_, ?_, ?_, ?_⟩
  · intro S; unfold z; split <;> positivity
  · intro S h
    have he : S ∈ H := by by_contra ne; simp [z,ne] at h
    exact ⟨(mem_powersetCard.mp he).1,(mem_powersetCard.mp he).2.le⟩
  · intro i
    have eq (S : Labels k) :
        (if i ∈ id S then z S else 0) =
        if S ∈ H.filter (fun T => i ∈ T) then (b:ℝ)⁻¹ else 0 := by
      by_cases h : i ∈ S <;> simp [h,z]
    unfold single
    simp_rw [eq]
    rw [Fintype.sum_ite_mem, sum_const, nsmul_eq_mul]
    by_cases hi : i ∈ P
    · rw [if_pos hi, degree P hi hs]
      exact mul_inv_cancel₀ bp.ne'
    · have he : H.filter (fun S => i ∈ S) = ∅ := by
        ext S
        simp only [mem_filter,not_mem_empty,iff_false]
        exact fun h => hi ((mem_powersetCard.mp h.1).1 h.2)
      simp [hi,he]
  · have eq : s * P.card.choose s = P.card * b := by
      have he := Nat.succ_mul_choose_eq (P.card - 1) (s-1)
      rw [show (P.card-1).succ = P.card by omega, show (s-1).succ = s by omega] at he
      exact (mul_comm _ _).trans he.symm
    have he : (s:ℝ) * P.card.choose s = (P.card:ℝ) * b := by exact_mod_cast eq
    unfold z H
    rw [Fintype.sum_ite_mem, sum_const, nsmul_eq_mul, card_powersetCard,
      ← mul_assoc, he, mul_inv_cancel_right₀ bp.ne', if_pos (not_le.mp hp)]
    exact le_add_of_nonneg_left (by positivity)

variable (v : M → Labels k) (w : M → ℝ)

/-- The displayed F counts each unordered pair twice before division. -/
def mass (U : Labels k) : ℝ :=
  1 - ∑ i ∈ U, single v w i + (∑ i ∈ U, ∑ l ∈ U.erase i, pair v w i l) / 2

lemma pair_sum (i : Fin k) (U : Labels k) :
    ∑ l ∈ U, pair v w i l =
      ∑ a, if i ∈ v a then w a * (hits v U a : ℝ) else 0 := by
  unfold pair
  rw [sum_comm]
  refine sum_congr rfl fun a _ => ?_
  by_cases hi : i ∈ v a
  · simp only [hi,true_and,if_true]
    rw [← sum_filter,sum_const,nsmul_eq_mul,mul_comm]
    congr 2
  · simp [hi]

lemma ordered (U : Labels k) :
    ∑ i ∈ U, ∑ l ∈ U.erase i, pair v w i l =
    ∑ a, w a * (hits v U a : ℝ) * ((hits v U a : ℝ)-1) := by
  simp_rw [pair_sum]
  rw [sum_comm]
  refine sum_congr rfl fun a _ => ?_
  have term (i : Fin k) (hi : i ∈ U) :
      (if i ∈ v a then w a * (hits v (U.erase i) a : ℝ) else 0) =
      if i ∈ v a then w a * ((hits v U a : ℝ)-1) else 0 := by
    split
    · rename_i h
      have hh := mem_inter.mpr (show i ∈ U ∧ i ∈ v a from ⟨hi,h⟩)
      rw [hits, erase_inter, card_erase_of_mem hh,
          Nat.cast_sub (card_pos.mpr ⟨i,hh⟩), Nat.cast_one]
      rfl
    · rfl
  rw [sum_congr rfl term, ← sum_filter, sum_const, nsmul_eq_mul]
  change (hits v U a : ℝ) * _ = _
  ring

theorem mass_lower (hw : ∀ a, 0 ≤ w a) (hn : ∑ a, w a = 1) (U : Labels k) :
    (∑ a, if hits v U a = 0 then w a else 0) + triples v w U ≤ mass v w U := by
  have inc : ∑ i ∈ U, single v w i = ∑ a, w a * (hits v U a : ℝ) := incidence v U w
  unfold triples mass
  rw [inc, ← hn, ordered, ← sum_sub_distrib, div_eq_mul_inv, sum_mul,
    ← sum_add_distrib, ← sum_add_distrib]
  refine sum_le_sum fun a _ => ?_
  have ha := hw a
  rcases (show hits v U a = 0 ∨ hits v U a = 1 ∨ hits v U a = 2 ∨
      3 ≤ hits v U a by omega) with h|h|h|h
  · norm_num [h]
  · norm_num [h]
  · norm_num [h]; linarith
  · have hh : (3:ℝ) ≤ hits v U a := by exact_mod_cast h
    rw [if_neg (by omega : hits v U a ≠ 0), if_neg (not_lt.mpr h)]
    linarith [mul_nonneg ha (mul_nonneg (show (0:ℝ) ≤ hits v U a by positivity)
      (sub_nonneg.mpr hh))]

/-- All sets are indexed, with zeros off the allowed domain. -/
structure Fits (s : ℕ) (U D : Labels k) (x : Labels k → ℝ) : Prop where
  pos : ∀ S, 0 ≤ x S
  support : ∀ S, x S ≠ 0 → S ⊆ D ∧ S.card ≤ s
  cost : ∑ S, x S ≤ mass v w U
  demand : ∀ i ∈ D, single v w i - ∑ l ∈ U, pair v w i l ≤ single id x i
  joint : ∀ i ∈ D, ∀ l ∈ D, i ≠ l → pair id x i l ≤ pair v w i l

lemma pair_bound {P : Labels k} (z : Labels k → ℝ)
    (hz : ∀ S, 0 ≤ z S) (supp : ∀ S, z S ≠ 0 → S ⊆ P)
    (one : ∀ i, single id z i = if i ∈ P then 1 else 0)
    (i l : Fin k) : pair id z i l ≤ if i ∈ P ∧ l ∈ P then 1 else 0 := by
  by_cases good : i ∈ P ∧ l ∈ P
  · rw [if_pos good, ← (show single id z i = 1 by rw [one,if_pos good.1])]
    refine sum_le_sum fun S _ => ?_
    by_cases ii : i ∈ S
    · simp only [id_eq,ii,true_and,if_true]
      split
      · exact le_rfl
      · exact hz S
    · simp [ii]
  · rw [if_neg good]
    refine sum_nonpos fun S _ => ?_
    by_cases z0 : z S = 0
    · simp [z0]
    · have no : ¬(i ∈ S ∧ l ∈ S) :=
        fun h => good ⟨supp S z0 h.1, supp S z0 h.2⟩
      simp [no]

theorem witness (hw : ∀ a, 0 ≤ w a) (hn : ∑ a, w a = 1) (hs : 0 < s)
    (U D : Labels k) (small : total v w s U D ≤ (s:ℝ)*triples v w U) :
    ∃ x, Fits v w s U D x := by
  choose z zp supp one size using fun a => split_trace (D ∩ v a) hs
  let b (a : M) : ℝ := if hits v U a = 0 then w a else 0
  have bp (a : M) : 0 ≤ b a := by
    unfold b
    split
    · exact hw a
    · exact le_rfl
  let x (S : Labels k) := ∑ a, b a * z a S
  refine ⟨x,?_,?_,?_,?_,?_⟩
  · exact fun S => sum_nonneg fun a _ => mul_nonneg (bp a) (zp a S)
  · intro S hS
    by_contra bad
    refine hS (sum_eq_zero fun a _ => ?_)
    have hz : z a S = 0 := by
      by_contra ne
      obtain ⟨sub,card⟩ := supp a S ne
      exact bad ⟨sub.trans inter_subset_left,card⟩
    rw [hz,mul_zero]
  · have lower : (∑ a, b a) + triples v w U ≤ mass v w U := mass_lower v w hw hn U
    apply le_of_mul_le_mul_left _ (show (0:ℝ) < s by positivity)
    calc
      _ ≤ (s:ℝ) * (∑ a, b a) + total v w s U D := by
        unfold x total
        rw [sum_comm, mul_sum, mul_sum, ← sum_add_distrib]
        refine sum_le_sum fun a _ => ?_
        rw [← mul_sum,mul_left_comm]
        apply le_trans (mul_le_mul_of_nonneg_left (size a) (bp a))
        change b a * ((s:ℝ) + (if s < hits v D a then (hits v D a:ℝ) else 0)) ≤ _
        by_cases h : hits v U a = 0 <;> by_cases t : s < hits v D a <;>
          simp [b,large,h,t] <;> linarith
      _ ≤ _ := by linarith [mul_le_mul_of_nonneg_left lower (show (0:ℝ) ≤ s by positivity)]
  · intro i hi
    rw [pair_sum]
    have eq : single id x i = ∑ a, b a * single id (z a) i := by
      unfold single x
      rw [← sum_filter, sum_comm]
      exact sum_congr rfl fun a _ => by rw [← sum_filter, mul_sum]
    rw [eq]
    conv_lhs => unfold single
    rw [← sum_sub_distrib]
    refine sum_le_sum fun a _ => ?_
    rw [one a]
    by_cases mem : i ∈ v a
    · by_cases h : hits v U a = 0
      · simp [hi,mem,b,h]
      · have hj : (1:ℝ) ≤ hits v U a := by
          exact_mod_cast (show 1 ≤ hits v U a by omega)
        simp [hi,mem,b,h]
        nlinarith [hw a]
    · simp [mem]
  · intro i hi l hl _
    have eq : pair id x i l = ∑ a, b a * pair id (z a) i l := by
      unfold pair x
      rw [← sum_filter, sum_comm]
      exact sum_congr rfl fun a _ => by rw [← sum_filter, mul_sum]
    rw [eq]
    refine sum_le_sum fun a _ => ?_
    have h := pair_bound (P := D ∩ v a) (z a) (zp a)
      (fun S hS => (supp a S hS).1) (one a) i l
    apply le_trans (mul_le_mul_of_nonneg_left h (bp a))
    simp only [mem_inter,hi,hl,true_and]
    split
    · rw [mul_one]
      unfold b
      split
      · exact le_rfl
      · exact hw a
    · simp

/-- A fixed predicate can have arbitrary additional successes. -/
theorem accepted (hw : ∀ a, 0 ≤ w a) (hn : ∑ a, w a = 1)
    (hk : 0 < k) (hs : 0 < s) (B : Predicate k)
    (admits : ∀ U D, Disjoint U D → (∃ x, Fits v w s U D x) → B U D) :
    atDepth B ((7*k+s-1)/s) ∅ univ := by
  apply root (v := v) hw hk hs
  intro U D sep h
  exact lt_of_not_ge fun small => h (admits U D sep (witness v w hw hn hs U D small))

#print axioms split_trace
#print axioms mass_lower
#print axioms witness
#print axioms accepted

end
end KnownZeroDepth
