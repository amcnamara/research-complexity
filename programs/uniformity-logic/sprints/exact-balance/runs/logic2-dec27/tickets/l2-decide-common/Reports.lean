import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Simultaneous
open Finset

-- A trial p names a sweep and point. A bucket y at that trial uses
-- a common length offset and a table index. The same table may be
-- used again on other trials.
def coord (m b p y : ℕ) := (p*b + y/m, y%m)

theorem inverse (m b p y : ℕ) (hm : 0 < m) (fit : y < b*m) :
    (coord m b p y).1 / b = p ∧
    (coord m b p y).1 % b * m + (coord m b p y).2 = y := by
  have h := (Nat.div_lt_iff_lt_mul hm).mpr fit
  have hb : 0 < b := lt_of_le_of_lt (Nat.zero_le _) h
  unfold coord
  dsimp
  rw [Nat.mul_comm p b, Nat.add_comm (b*p), Nat.add_mul_div_left _ _ hb,
    Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt h, Nat.div_eq_of_lt h,
    zero_add, Nat.mul_comm, Nat.div_add_mod]
  exact ⟨rfl,rfl⟩

-- Restrict bad lengths to the votes through just one column.
-- Injectivity across trials removes any factor for the table count.
theorem exceptions (A bad : Finset ℕ) (m b : ℕ) (g : ℕ → ℕ)
    (hm : 0 < m) (fit : ∀ p ∈ A, g p < b*m) :
    (A.filter fun p => (coord m b p (g p)).1 ∈ bad).card ≤ bad.card := by
  refine card_le_card_of_injOn (fun p => (coord m b p (g p)).1)
    (fun p hp => (mem_filter.mp hp).2) ?_
  intro p hp t ht eq
  have l := (inverse m b p _ hm (fit p (mem_filter.mp hp).1)).1
  have r := (inverse m b t _ hm (fit t (mem_filter.mp ht).1)).1
  exact l.symm.trans ((congrArg (fun x => x / b) eq).trans r)

-- The two forced-bit rules make no assumption on replies to pools
-- meeting S but avoiding H or to any pool on a bad length.
theorem majority (A bad H S : Finset ℕ) (m b L i : ℕ)
    (f : ℕ → ℕ → ℕ) (Y : Finset (ℕ × ℕ))
    (hm : 0 < m) (pos : 0 < A.card)
    (fit : ∀ p ∈ A, f i p < b*m)
    (hit : ∀ p ∈ A, (coord m b p (f i p)).1 ∉ bad →
      i ∈ H → coord m b p (f i p) ∈ Y)
    (miss : ∀ p ∈ A, (coord m b p (f i p)).1 ∉ bad →
      coord m b p (f i p) ∈ Y → ∃ j ∈ S, f i p = f j p)
    (pair : ∀ j ∈ S, i ≠ j → (A.filter fun p => f i p = f j p).card ≤ L)
    (few : 4*bad.card ≤ A.card) (sparse : 8*(S.card*L) ≤ A.card) :
    let V := A.filter fun p => coord m b p (f i p) ∈ Y
    (i ∈ H → A.card < 2*V.card) ∧ (i ∉ S → 2*V.card < A.card) := by
  let Z := A.filter fun p => (coord m b p (f i p)).1 ∈ bad
  have exc : Z.card ≤ bad.card := exceptions A bad m b (f i) hm fit
  intro V
  constructor
  · intro hi
    have sub : A ⊆ Z ∪ V := by
      intro p hp
      by_cases e : (coord m b p (f i p)).1 ∈ bad
      · exact mem_union_left _ (mem_filter.mpr ⟨hp,e⟩)
      · exact mem_union_right _ (mem_filter.mpr ⟨hp,hit p hp e hi⟩)
    have := (card_le_card sub).trans (card_union_le Z V)
    omega
  · intro out
    let P := fun j => A.filter fun p => f i p = f j p
    have sub : V ⊆ Z ∪ S.biUnion P := by
      intro p hp
      obtain ⟨a,v⟩ := mem_filter.mp hp
      by_cases e : (coord m b p (f i p)).1 ∈ bad
      · exact mem_union_left _ (mem_filter.mpr ⟨a,e⟩)
      obtain ⟨j,hj,eq⟩ := miss p a e v
      exact mem_union_right _ (mem_biUnion.mpr ⟨j,hj,mem_filter.mpr ⟨a,eq⟩⟩)
    have bound : (S.biUnion P).card ≤ S.card*L := by
      calc
        _ ≤ ∑ j ∈ S, (P j).card := card_biUnion_le
        _ ≤ ∑ _j ∈ S, L :=
          sum_le_sum (fun j hj => pair j hj (fun eq => out (eq.symm ▸ hj)))
        _ = _ := sum_const_nat (fun _ _ => rfl)
    have := (card_le_card sub).trans (card_union_le Z (S.biUnion P))
    omega

#print axioms inverse
#print axioms exceptions
#print axioms majority
end Simultaneous
