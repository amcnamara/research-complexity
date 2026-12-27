import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Card

/-! Marks are columns by row. A good row letter may reserve one new column.
The row scan sees the entire column string. The other scan needs only the
existence of a good mark, and never has to predict which columns were reserved. -/
namespace PrefixCover
open Finset

abbrev Table := ℕ → Finset ℕ
abbrev Record := Finset ℕ × Finset ℕ

def extend (i : ℕ) (row good : Finset ℕ) (z : Record) : Record :=
  if h : (row \ z.2).Nonempty then
    let j := (row \ z.2).min' h
    (insert i z.1, if j ∈ good then insert j z.2 else z.2)
  else z

def scan (marks good : Table) : ℕ → Record
  | 0 => (∅, ∅)
  | n+1 => extend n (marks n) (good n) (scan marks good n)

/-- Today's available columns don't use today's good-letter test. -/
theorem predictable {m g m' g' : Table} {n : ℕ}
    (marks : ∀ i ≤ n, m i = m' i) (goods : ∀ i < n, g i = g' i) :
    m n \ (scan m g n).2 = m' n \ (scan m' g' n).2 := by
  have same (k : ℕ) (h : k ≤ n) : scan m g k = scan m' g' k := by
    induction k with
    | zero => rfl
    | succ k ih =>
      rw [scan, scan, ih (by omega), marks k (by omega), goods k (by omega)]
  rw [same n le_rfl, marks n le_rfl]

structure Valid (m g : Table) (n : ℕ) (z : Record) : Prop where
  past : ∀ i ∈ z.1, i < n
  size : z.2.card ≤ z.1.card
  paid : ∀ j ∈ z.2, ∃ i < n, j ∈ m i ∧ j ∈ g i
  cover : ∀ i < n, ∀ j ∈ m i, i ∈ z.1 ∨ j ∈ z.2

private theorem keep {m g : Table} {n : ℕ} {z : Record} (v : Valid m g n z) :
    Valid m g (n+1) (extend n (m n) (g n) z) := by
  have paid (j : ℕ) (hj : j ∈ z.2) : ∃ i < n+1, j ∈ m i ∧ j ∈ g i := by
    obtain ⟨i, hi, h⟩ := v.paid j hj
    exact ⟨i, by omega, h⟩
  unfold extend
  split
  · next h =>
      let j := (m n \ z.2).min' h
      let b := if j ∈ g n then insert j z.2 else z.2
      have mono : z.2 ⊆ b := by
        unfold b
        split
        · exact subset_insert _ _
        · exact Subset.rfl
      change Valid m g (n+1) (insert n z.1, b)
      constructor
      · intro i hi
        rcases mem_insert.mp hi with eq | old
        · omega
        · exact Nat.lt_succ_of_lt (v.past i old)
      · have absent : n ∉ z.1 := fun hn => (lt_irrefl n) (v.past n hn)
        change b.card ≤ (insert n z.1).card
        rw [card_insert_of_not_mem absent]
        have lim := v.size
        unfold b
        split
        · exact (card_insert_le j z.2).trans (Nat.succ_le_succ lim)
        · omega
      · intro k hk
        change k ∈ b at hk
        unfold b at hk
        split at hk
        · next good =>
            rcases mem_insert.mp hk with eq | old
            · subst k
              exact ⟨n, by omega, (mem_sdiff.mp (min'_mem _ h)).1, good⟩
            · exact paid k old
        · exact paid k hk
      · intro i hi k hk
        by_cases now : i = n
        · exact Or.inl (mem_insert.mpr (.inl now))
        rcases v.cover i (by omega) k hk with old | old
        · exact Or.inl (mem_insert.mpr (.inr old))
        · exact Or.inr (mono old)
  · next h =>
      refine ⟨fun i hi => Nat.lt_succ_of_lt (v.past i hi), v.size, paid, ?_⟩
      intro i hi j hj
      by_cases now : i = n
      · subst i
        exact Or.inr (by
          by_contra no
          exact h ⟨j, mem_sdiff.mpr ⟨hj, no⟩⟩)
      · exact v.cover i (by omega) j hj

theorem valid (m g : Table) (n : ℕ) : Valid m g n (scan m g n) := by
  induction n with
  | zero => constructor <;> simp [scan]
  | succ n ih => exact keep ih

/-- The matching can be selected after both strings are known. -/
theorem trials (m g : Table) (n : ℕ) (hits : Finset ℕ) (x y : ℕ → ℕ)
    (cx : Set.InjOn x hits) (cy : Set.InjOn y hits)
    (marked : ∀ a ∈ hits, y a < n ∧ x a ∈ m (y a)) :
    hits.card ≤ (scan m g n).1.card + (scan m g n).2.card ∧
    hits.card ≤ 2 * (scan m g n).1.card := by
  let z := scan m g n
  have v := valid m g n
  let rows := hits.filter fun i => y i ∈ z.1
  let cols := hits.filter fun i => x i ∈ z.2
  have all : hits ⊆ rows ∪ cols := by
    intro i hi
    obtain ⟨bound, mark⟩ := marked i hi
    rcases v.cover _ bound _ mark with tried | used
    · exact mem_union.mpr (.inl (mem_filter.mpr ⟨hi, tried⟩))
    · exact mem_union.mpr (.inr (mem_filter.mpr ⟨hi, used⟩))
  have hr : rows.card ≤ z.1.card :=
    card_le_card_of_injOn y (fun _ hi => (mem_filter.mp hi).2)
      (cy.mono (fun _ hi => (mem_filter.mp hi).1))
  have hc : cols.card ≤ z.2.card :=
    card_le_card_of_injOn x (fun _ hi => (mem_filter.mp hi).2)
      (cx.mono (fun _ hi => (mem_filter.mp hi).1))
  have bd := (card_le_card all).trans ((card_union_le rows cols).trans (Nat.add_le_add hr hc))
  exact ⟨bd, bd.trans ((Nat.add_le_add_left v.size _).trans_eq (Nat.two_mul _).symm)⟩

#print axioms predictable
#print axioms valid
#print axioms trials
end PrefixCover
