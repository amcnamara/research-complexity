import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Max
import Mathlib.Order.Interval.Finset.Nat

/- Rank codes for pivot and carry positions, and exact positive thresholds
on the number of unobserved positions strictly between them. -/
namespace PositionCodes
open Finset

def code (I : Finset ℕ) (a : ℕ) :=
  (I.filter (· < a)).card + (I.filter (· ≤ a)).card

theorem cap (I : Finset ℕ) (a : ℕ) : code I a ≤ 2*I.card := by
  unfold code
  have h := card_filter_le I (· < a)
  have g := card_filter_le I (· ≤ a)
  omega

theorem ordered {a b : ℕ} {I : Finset ℕ} (ab : a ≤ b) (eq : code I a = code I b) :
    I.filter (· < a) = I.filter (· < b) ∧ I.filter (· ≤ a) = I.filter (· ≤ b) := by
  have lo : I.filter (· < a) ⊆ I.filter (· < b) := by
    intro i hi
    obtain ⟨m,k⟩ := mem_filter.mp hi
    exact mem_filter.mpr ⟨m, lt_of_lt_of_le k ab⟩
  have hi : I.filter (· ≤ a) ⊆ I.filter (· ≤ b) := by
    intro i hi
    obtain ⟨m,k⟩ := mem_filter.mp hi
    exact mem_filter.mpr ⟨m, le_trans k ab⟩
  have := card_le_card lo
  have := card_le_card hi
  unfold code at eq
  exact ⟨eq_of_subset_of_card_le lo (by omega),eq_of_subset_of_card_le hi (by omega)⟩

theorem indist {I : Finset ℕ} {a b i : ℕ} (eq : code I a = code I b)
    (mem : i ∈ I) : (i < a ↔ i < b) ∧ (i = a ↔ i = b) := by
  have hh : I.filter (· < a) = I.filter (· < b) ∧ I.filter (· ≤ a) = I.filter (· ≤ b) := by
    rcases le_total a b with l | r
    · exact ordered l eq
    · have h := ordered r eq.symm
      exact ⟨h.1.symm,h.2.symm⟩
  have lo : i < a ↔ i < b := by
    simpa [mem] using (show i ∈ I.filter (· < a) ↔ i ∈ I.filter (· < b) by rw [hh.1])
  have hi : i ≤ a ↔ i ≤ b := by
    simpa [mem] using (show i ∈ I.filter (· ≤ a) ↔ i ∈ I.filter (· ≤ b) by rw [hh.2])
  omega

def pair (t v i : ℕ) (base mid : Bool) : Bool × Bool :=
  if i < t then (true,false)
  else if i = t then (false,true)
  else if i < v then (mid,mid)
  else if i = v then (!base,!base)
  else (base,base)

def Z (I : Finset ℕ) (n : ℕ) := (range n \ I).card

theorem increasing (I : Finset ℕ) : Monotone (Z I) := by
  intro x y le
  refine card_le_card ?_
  intro a ha
  obtain ⟨h, m⟩ := mem_sdiff.mp ha
  exact mem_sdiff.mpr ⟨(range_mono le) h,m⟩

theorem threshold (I : Finset ℕ) (t v a : ℕ) (positive : 0 < a) :
    a ≤ (Ico (t+1) v \ I).card ↔ Z I (t+1) + a ≤ Z I v := by
  by_cases h : t+1 ≤ v
  · have sub : range (t+1) \ I ⊆ range v \ I := by
      intro i hi
      obtain ⟨h1,h2⟩ := mem_sdiff.mp hi
      exact mem_sdiff.mpr ⟨range_mono h h1,h2⟩
    have dif : (range v \ I) \ (range (t+1) \ I) = Ico (t+1) v \ I := by
      ext i
      by_cases m : i ∈ I <;> simp [mem_Ico,m]
      omega
    have := card_sdiff_add_card_eq_card sub
    rw [dif] at this
    unfold Z
    omega
  · have z := increasing I (le_of_not_ge h)
    have em : Ico (t+1) v = ∅ := by
      ext i
      simp [mem_Ico]
      omega
    rw [em, empty_sdiff, card_empty]
    omega

/-- Every real certificate of positive exponent can be replaced by the
minimum carry and maximum pivot in their separate position classes. -/
theorem representatives (I T U : Finset ℕ) (t v a : ℕ) (pos : 0 < a)
    (tc : t ∈ T) (vc : v ∈ U) (hit : a ≤ (Ico (t+1) v \ I).card) :
    ∃ l ∈ T, ∃ r ∈ U,
      (∀ i ∈ T, code I i = code I t → l ≤ i) ∧ code I l = code I t ∧
      (∀ i ∈ U, code I i = code I v → i ≤ r) ∧ code I r = code I v ∧
      l < r ∧ Z I (l+1) + a ≤ Z I r ∧
      (∀ i ∈ I, ∀ x y : Bool, pair t v i x y = pair l r i x y) := by
  let S := T.filter (fun i => code I i = code I t)
  let R := U.filter (fun i => code I i = code I v)
  have tm : t ∈ S := mem_filter.mpr ⟨tc,rfl⟩
  have vm : v ∈ R := mem_filter.mpr ⟨vc,rfl⟩
  let l := S.min' ⟨t,tm⟩
  let r := R.max' ⟨v,vm⟩
  obtain ⟨lm,lc⟩ := mem_filter.mp (S.min'_mem ⟨t,tm⟩)
  obtain ⟨rm,rc⟩ := mem_filter.mp (R.max'_mem ⟨v,vm⟩)
  have left : l ≤ t := min'_le _ _ tm
  have right : v ≤ r := le_max' _ _ vm
  have hl : Z I (l+1) ≤ Z I (t+1) := increasing I (Nat.succ_le_succ left)
  have hr := increasing I right
  have middle := (threshold I t v a pos).mp hit
  have big : Z I (l+1) + a ≤ Z I r := by omega
  have lr : l < r := by
    by_contra h
    have := increasing I (show r ≤ l+1 by omega)
    omega
  refine ⟨l,lm,r,rm,?_,lc,?_,rc,lr,big,?_⟩
  · exact fun i m c => min'_le S _ (mem_filter.mpr ⟨m,c⟩)
  · exact fun i m c => le_max' R _ (mem_filter.mpr ⟨m,c⟩)
  · intro i mem x y
    have hc := indist lc.symm mem
    have hp := indist rc.symm mem
    unfold pair
    simp only [hc.1, hc.2, hp.1, hp.2, l, r]

#print axioms cap
#print axioms threshold
#print axioms representatives
end PositionCodes
