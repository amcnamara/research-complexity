import Mathlib.Combinatorics.SetFamily.Shatter
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/- Positive slack covers on a family of binary columns.
   The three-way recursion implements the disjoint pair count in
   Kaibel and Weltge, Theorem 1. No optimization oracle is assumed. -/
open Finset
namespace PortBuckets
variable {α : Type} [DecidableEq α]

abbrev Weight (α : Type) := Finset α → Finset α → ℕ

def mass : List α → Weight α → ℕ
  | [], f => f ∅ ∅
  | i :: l, f => mass l f + mass l (fun a b => f (insert i a) b) +
      mass l (fun a b => f a (insert i b))

theorem total (l : List α) : mass l (fun _ _ => 1) = 3 ^ l.length := by
  induction l with
  | nil => rfl
  | cons i l ih =>
    simp only [mass, ih, List.length_cons, pow_succ]
    omega

theorem plus (l : List α) (f g : Weight α) :
    mass l (fun a b => f a b + g a b) = mass l f + mass l g := by
  induction l generalizing f g with
  | nil => rfl
  | cons i l ih =>
    rw [mass, mass, mass, ih f g,
      ih (fun a b => f (insert i a) b) (fun a b => g (insert i a) b),
      ih (fun a b => f a (insert i b)) (fun a b => g a (insert i b))]
    omega

theorem many (l : List α) {β : Type} (s : Finset β) (f : β → Weight α) :
    mass l (fun a b => ∑ i ∈ s, f i a b) = ∑ i ∈ s, mass l (f i) := by
  classical
  induction s using Finset.induction_on with
  | empty =>
    simp only [sum_empty]
    induction l with
    | nil => rfl
    | cons i l ih => simp only [mass, ih, add_zero]
  | @insert i s hi ih =>
    simp only [sum_insert hi]
    rw [plus l (f i) (fun a b => ∑ j ∈ s, f j a b), ih]

theorem mono (l : List α) (nd : l.Nodup) (f g : Weight α)
    (h : ∀ a ⊆ l.toFinset, ∀ b ⊆ l.toFinset, Disjoint a b → f a b ≤ g a b) :
    mass l f ≤ mass l g := by
  induction l generalizing f g with
  | nil => exact h ∅ (empty_subset _) ∅ (empty_subset _) (disjoint_empty_left _)
  | cons i l ih =>
    rw [List.nodup_cons] at nd
    rw [List.toFinset_cons] at h
    have sub : l.toFinset ⊆ insert i l.toFinset := subset_insert _ _
    have out {a : Finset α} (ha : a ⊆ l.toFinset) : i ∉ a :=
      fun hi => nd.1 (List.mem_toFinset.mp (ha hi))
    rw [mass, mass]
    refine Nat.add_le_add (Nat.add_le_add (ih nd.2 _ _ ?_) (ih nd.2 _ _ ?_)) (ih nd.2 _ _ ?_)
    · exact fun a ha b hb => h _ (ha.trans sub) _ (hb.trans sub)
    · intro a ha b hb hab
      exact h _ (insert_subset_insert i ha) _ (hb.trans sub)
        (disjoint_insert_left.mpr ⟨out hb, hab⟩)
    · intro a ha b hb hab
      exact h _ (ha.trans sub) _ (insert_subset_insert i hb)
        (disjoint_insert_right.mpr ⟨out ha, hab⟩)

noncomputable def rect (L R : Finset α → Prop) : Weight α := by
  classical
  exact fun a b => if L a ∧ R b then 1 else 0

theorem rectangle (l : List α) (nd : l.Nodup) (L R : Finset α → Prop)
    (avoid : ∀ a ⊆ l.toFinset, ∀ b ⊆ l.toFinset, L a → R b → (a ∩ b).card ≠ 1) :
    mass l (rect L R) ≤ 2 ^ l.length := by
  classical
  induction l generalizing L R with
  | nil => simp [mass, rect]
           split <;> decide
  | cons i l ih =>
    rw [List.nodup_cons] at nd
    rw [List.toFinset_cons] at avoid
    have sub : l.toFinset ⊆ insert i l.toFinset := subset_insert _ _
    have out {a : Finset α} (ha : a ⊆ l.toFinset) : i ∉ a :=
      fun hi => nd.1 (List.mem_toFinset.mp (ha hi))
    let L' := fun a => L a ∨ L (insert i a)
    let R' := fun b => R b ∨ R (insert i b)
    have left := ih nd.2 L' R (by
      intro a ha b hb h r
      rcases h with h | h
      · exact avoid _ (ha.trans sub) _ (hb.trans sub) h r
      · have p := avoid _ (insert_subset_insert i ha) _ (hb.trans sub) h r
        have e : insert i a ∩ b = a ∩ b := by
          ext t
          by_cases ht : t = i <;> simp [ht, out hb]
        rwa [e] at p)
    have right := ih nd.2 L R' (by
      intro a ha b hb h r
      rcases r with r | r
      · exact avoid _ (ha.trans sub) _ (hb.trans sub) h r
      · have p := avoid _ (ha.trans sub) _ (insert_subset_insert i hb) h r
        have e : a ∩ insert i b = a ∩ b := by
          ext t
          by_cases ht : t = i <;> simp [ht, out ha]
        rwa [e] at p)
    rw [List.length_cons, pow_succ, Nat.mul_two]
    refine le_trans ?_ (Nat.add_le_add left right)
    rw [mass, ← plus, ← plus, ← plus]
    apply mono l nd.2
    intro a ha b hb hab
    have excl : ¬ (L (insert i a) ∧ R (insert i b)) := by
      rintro ⟨h, r⟩
      apply avoid _ (insert_subset_insert i ha) _ (insert_subset_insert i hb) h r
      have e : insert i a ∩ insert i b = insert i (a ∩ b) := by
        ext t
        by_cases ht : t = i <;> simp [ht]
      rw [e, disjoint_iff_inter_eq_empty.mp hab]
      exact card_singleton _
    by_cases p : L a <;> by_cases q : R b <;>
      by_cases u : L (insert i a) <;> by_cases v : R (insert i b) <;>
      simp [rect, L', R', p, q, u, v] at excl ⊢


/-- Each rectangle may use all rows but only the indicated column family F.
    No special convention for the empty row. Include its own rectangle. -/
def HasCover (F : Finset (Finset α)) (K : ℕ) : Prop :=
  ∃ L R : Fin K → Finset α → Prop, ∀ a b, b ∈ F →
    ((a ∩ b).card ≠ 1 ↔ ∃ j, L j a ∧ R j b)

/-- A shattered set of coordinates gives a full subproblem. Representatives
    need not be unique, but a column predicate cannot depend on the row. -/
theorem shattered {K : ℕ} {F : Finset (Finset α)} {s : Finset α}
    (h : HasCover F K) (sh : F.Shatters s) : 3^s.card ≤ K * 2^s.card := by
  classical
  obtain ⟨L,R,ok⟩ := h
  let V := fun (j : Fin K) b => ∃ x ∈ F, s ∩ x = b ∧ R j x
  have meet {a x : Finset α} (ha : a ⊆ s) : a ∩ (s ∩ x) = a ∩ x := by
    rw [← inter_assoc, inter_eq_left.mpr ha]
  have valid (j : Fin K) : mass s.toList (rect (L j) (V j)) ≤ 2^s.card := by
    have p := rectangle s.toList s.nodup_toList (L j) (V j) (by
      rw [toList_toFinset]
      intro a ha b _ la vb
      obtain ⟨x,hx,rfl,rx⟩ := vb
      rw [meet ha]
      exact (ok a x hx).mpr ⟨j,la,rx⟩)
    rwa [length_toList] at p
  have covered : mass s.toList (fun _ _ => 1) ≤
      mass s.toList (fun a b => ∑ j, rect (L j) (V j) a b) := by
    apply mono _ s.nodup_toList
    rw [toList_toFinset]
    intro a ha b hb hab
    obtain ⟨x,hx,e⟩ := sh hb
    have miss : (a ∩ x).card ≠ 1 := by
      rw [← meet ha, e, disjoint_iff_inter_eq_empty.mp hab]
      simp
    obtain ⟨j,la,rx⟩ := (ok a x hx).mp miss
    have vb : V j b := ⟨x,hx,e,rx⟩
    have one : rect (L j) (V j) a b = 1 := if_pos ⟨la,vb⟩
    rw [← one]
    exact single_le_sum (f := fun k => rect (L k) (V k) a b)
      (fun _ _ => Nat.zero_le _) (mem_univ j)
  rw [total, length_toList, many s.toList univ (fun j => rect (L j) (V j))] at covered
  exact covered.trans (by
    simpa using sum_le_sum (s := univ) (fun j _ => valid j))

/-- Finite bound before rounding the logarithm of the rectangle budget.
    Different buckets can use different covers and overlap arbitrarily. -/
theorem price {n r K : ℕ} (bucket : Finset (Fin r) → Finset (Finset (Fin n)))
    (full : ∀ x, ∃ j, x ∈ bucket j) (thin : ∀ j, HasCover (bucket j) K) :
    2^n ≤ 2^r * (univ.filter (fun s : Finset (Fin n) => 3^s.card ≤ K * 2^s.card)).card := by
  let small := univ.filter (fun s : Finset (Fin n) => 3^s.card ≤ K * 2^s.card)
  have size (j) : (bucket j).card ≤ small.card := by
    apply (card_le_card_shatterer _).trans
    apply card_le_card
    intro s hs
    exact mem_filter.mpr ⟨mem_univ _, shattered (thin j) (mem_shatterer.mp hs)⟩
  have all : (univ : Finset (Finset (Fin n))) ⊆ univ.biUnion bucket := by
    intro x _
    obtain ⟨j,h⟩ := full x
    exact mem_biUnion.mpr ⟨j,mem_univ _,h⟩
  have cnt := ((card_le_card all).trans card_biUnion_le).trans
    (sum_le_sum (fun j _ => size j))
  simpa [small, Fintype.card_finset] using cnt

#print axioms rectangle
#print axioms shattered
#print axioms price
end PortBuckets
