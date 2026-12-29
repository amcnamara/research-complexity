import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card

/-!
Counting for the shared-summary tradeoff on a finite sample space.
The sample records can include all permutations and all random bits,
with repetitions represented by different indices.
-/
namespace Redesign
open Finset
open scoped Classical

def later (a i : ℕ) : Finset ℕ :=
  (range (2*a)).filter fun j => i < j

variable {S : Type} [Fintype S]

def again (a : ℕ) (msg : ℕ → S) (i : ℕ) : Prop :=
  ∃ j ∈ later a i, msg i = msg j

theorem half (a : ℕ) (size : Fintype.card S ≤ a) (msg : ℕ → S) :
    a ≤ ((range (2*a)).filter (again a msg)).card := by
  let last := (range (2*a)).filter fun i => ¬again a msg i
  have noLater : ∀ i ∈ last, ∀ j ∈ last, i < j → msg i ≠ msg j := by
    intro i hi j hj lt eq
    exact (mem_filter.mp hi).2 ⟨j, mem_filter.mpr ⟨(mem_filter.mp hj).1, lt⟩, eq⟩
  have inj : Set.InjOn msg ↑last := by
    intro i hi j hj eq
    rcases lt_trichotomy i j with h | h | h
    · exact (noLater i hi j hj h eq).elim
    · exact h
    · exact (noLater j hj i hi h eq.symm).elim
  have hle : last.card ≤ a := by
    rw [← card_image_iff.mpr inj]
    exact (card_le_univ _).trans size
  have hsum : ((range (2*a)).filter (again a msg)).card + last.card = 2*a := by
    exact (filter_card_add_filter_neg_card_eq_card (again a msg)).trans (card_range _)
  omega

variable {Ω : Type} [Fintype Ω]

noncomputable def count (p : Ω → Prop) := (univ.filter p).card

theorem charge (a : ℕ) (size : Fintype.card S ≤ a) (msg : Ω → ℕ → S)
    (bad : ℕ → Ω → Prop) (back : ℕ → ℕ → Ω → Prop)
    (replay : ∀ w i, i ∈ range (2*a) → ∀ j ∈ later a i,
      msg w i = msg w j → bad i w ∨ back i j w) :
    Fintype.card Ω * a ≤
      ∑ i ∈ range (2*a), (count (bad i) + ∑ j ∈ later a i, count (back i j)) := by
  have each : ∀ i ∈ range (2*a),
      count (fun w => again a (msg w) i) ≤ count (bad i) +
        ∑ j ∈ later a i, count (back i j) := by
    intro i hi
    let images := (later a i).biUnion fun j => univ.filter (back i j)
    have sub : (univ.filter fun w => again a (msg w) i) ⊆ univ.filter (bad i) ∪ images := by
      intro w hw
      obtain ⟨j, hj, eq⟩ := (mem_filter.mp hw).2
      rcases replay w i hi j hj eq with h | h
      · exact mem_union.mpr (.inl (mem_filter.mpr ⟨mem_univ _, h⟩))
      · exact mem_union.mpr (.inr (mem_biUnion.mpr
          ⟨j, hj, mem_filter.mpr ⟨mem_univ _, h⟩⟩))
    exact (card_le_card sub).trans ((card_union_le _ _).trans
      (Nat.add_le_add_left card_biUnion_le _))
  have h := sum_le_sum (s := (univ : Finset Ω)) fun w _ => half a size (msg w)
  have formula {α : Type} (s : Finset α) (p : α → Prop) [DecidablePred p] :
      (s.filter p).card = ∑ i ∈ s, if p i then 1 else (0 : ℕ) := by
    rw [← sum_filter]
    simp
  apply le_trans _ (sum_le_sum each)
  unfold count
  simp only [formula]
  rw [sum_comm]
  simp only [formula] at h
  simpa using h

theorem disturbance (a b n : ℕ) (ha : 0 < a)
    (total : n * a ≤ 2*a * (b + n/7)) : 5*n ≤ 14*b := by
  have h : a * n ≤ a * (2 * (b + n/7)) := by
    rw [Nat.mul_comm n, Nat.mul_comm 2 a, Nat.mul_assoc] at total
    exact total
  have := Nat.le_of_mul_le_mul_left h ha
  omega

/- In the distributional version a failed level has no obligations.
Only a pair of good levels with the same message activates the premise. -/
theorem good_count (a L : ℕ) (size : Fintype.card S ≤ a) (msg : ℕ → S)
    (good bad : ℕ → Prop) (back : ℕ → ℕ → Prop)
    (replay : ∀ i ∈ range L, good i → ∀ j ∈ range L, good j → i < j →
      msg i = msg j → bad i ∨ back i j) :
    ((range L).filter good).card ≤ a + ((range L).filter bad).card +
      ∑ j ∈ range L, ((range j).filter fun i => back i j).card := by
  let hit := (range L).biUnion fun j => (range j).filter fun i => back i j
  let fail := ((range L).filter bad) ∪ hit
  let clean := ((range L).filter good) \ fail
  have neq : ∀ i ∈ clean, ∀ j ∈ clean, i < j → msg i ≠ msg j := by
    intro i hi j hj lt eq
    obtain ⟨gi, safe⟩ := mem_sdiff.mp hi
    obtain ⟨ri, gi⟩ := mem_filter.mp gi
    obtain ⟨rj, gj⟩ := mem_filter.mp (mem_sdiff.mp hj).1
    apply safe
    rcases replay i ri gi j rj gj lt eq with h | h
    · exact mem_union.mpr (.inl (mem_filter.mpr ⟨ri, h⟩))
    · exact mem_union.mpr (.inr (mem_biUnion.mpr ⟨j, rj,
        mem_filter.mpr ⟨mem_range.mpr lt, h⟩⟩))
  have inj : Set.InjOn msg ↑clean := by
    intro i hi j hj eq
    rcases lt_trichotomy i j with h | h | h
    · exact (neq i hi j hj h eq).elim
    · exact h
    · exact (neq j hj i hi h eq.symm).elim
  have few : clean.card ≤ a := by
    rw [← card_image_iff.mpr inj]
    exact (card_le_univ _).trans size
  have part : (range L).filter good ⊆ clean ∪ fail := by
    intro i hi
    by_cases hf : i ∈ fail
    · exact mem_union.mpr (.inr hf)
    · exact mem_union.mpr (.inl (mem_sdiff.mpr ⟨hi, hf⟩))
  rw [Nat.add_assoc]
  exact (card_le_card part).trans ((card_union_le _ _).trans
    (Nat.add_le_add few ((card_union_le _ _).trans (Nat.add_le_add_left card_biUnion_le _))))

#print axioms half
#print axioms charge
#print axioms disturbance
#print axioms good_count
end Redesign
