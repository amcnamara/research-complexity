import Mathlib.Data.Finset.Prod
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/-!
On the true core, use both orientations of each undirected edge.
The top sum is supplied by its defining upper bound on all sets
of Q+1 vertices. The decoder and circuit size are separate.
-/
namespace YesCore
open Finset

def degree (V : Finset ℕ) (E : Finset (ℕ × ℕ)) (x : ℕ) :=
  (V.filter fun y => x ≠ y ∧ (x,y) ∈ E).card

def high (V : Finset ℕ) (E : Finset (ℕ × ℕ)) (Q : ℕ) :=
  V.filter fun x => Q-1 ≤ degree V E x

def yes (V : Finset ℕ) (E : Finset (ℕ × ℕ)) (Q : ℕ) :=
  ∃ S ⊆ V, S.card = Q ∧ S.offDiag ⊆ E

theorem countHigh (V J : Finset ℕ) (E : Finset (ℕ × ℕ)) (Q h X : ℕ)
    (order : Q = J.card+h)
    (jhigh : J ⊆ high V E Q)
    (joins : ∀ x ∈ J, degree V E x = V.card-1)
    (top : ∀ S ⊆ V, S.card = Q+1 → ∑ x ∈ S, degree V E x ≤ X)
    (room : X < J.card*(V.card-1)+(h+1)*(Q-1)) :
    (high V E Q).card ≤ Q := by
  by_contra tooMany
  have plenty : h+1 ≤ (high V E Q \ J).card := by
    rw [card_sdiff jhigh]
    omega
  obtain ⟨W, sub, size⟩ := exists_subset_card_eq plenty
  have dis : Disjoint J W :=
    disjoint_left.mpr fun _ ja wa => (mem_sdiff.mp (sub wa)).2 ja
  have inH : J ∪ W ⊆ high V E Q := by
    intro x hx
    rcases mem_union.mp hx with hj | hw
    · exact jhigh hj
    · exact (mem_sdiff.mp (sub hw)).1
  have bound := top (J ∪ W) (inH.trans (filter_subset _ _))
    (by rw [card_union_of_disjoint dis, size]; omega)
  have jf : (∑ x ∈ J, degree V E x) = J.card*(V.card-1) := by
    calc
      _ = ∑ _ ∈ J, (V.card-1) := sum_congr rfl joins
      _ = _ := by simp
  have wf : (h+1)*(Q-1) ≤ ∑ x ∈ W, degree V E x := by
    calc
      _ = ∑ _ ∈ W, (Q-1) := by simp [size]
      _ ≤ _ := sum_le_sum fun _ hx => (mem_filter.mp (mem_sdiff.mp (sub hx)).1).2
  rw [sum_union dis, jf] at bound
  omega

/-- A true positive passes the high-edge test, even without a top bound. -/
theorem complete (V : Finset ℕ) (E : Finset (ℕ × ℕ)) (Q : ℕ)
    (pos : yes V E Q) :
    Q ≤ (high V E Q).card ∧
    Q*(Q-1) ≤ ((high V E Q).offDiag ∩ E).card := by
  obtain ⟨S, sub, size, edges⟩ := pos
  have sh : S ⊆ high V E Q := by
    intro x hx
    refine mem_filter.mpr ⟨sub hx, ?_⟩
    have incl : S \ {x} ⊆ V.filter (fun y => x ≠ y ∧ (x,y) ∈ E) := by
      intro y hy
      obtain ⟨ys,ne⟩ := mem_sdiff.mp hy
      have xy : x ≠ y := Ne.symm (fun h => ne (mem_singleton.mpr h))
      exact mem_filter.mpr ⟨sub ys,xy,edges (mem_offDiag.mpr ⟨hx,ys,xy⟩)⟩
    have bound := card_le_card incl
    rw [card_sdiff (singleton_subset_iff.mpr hx), size, card_singleton] at bound
    exact bound
  have inc : S.offDiag ⊆ (high V E Q).offDiag ∩ E := by
    intro p hp
    obtain ⟨ha,hb,ne⟩ := mem_offDiag.mp hp
    exact mem_inter.mpr ⟨mem_offDiag.mpr ⟨sh ha, sh hb, ne⟩, edges hp⟩
  have bound := card_le_card inc
  rw [offDiag_card, size] at bound
  refine ⟨size.ge.trans (card_le_card sh), ?_⟩
  rw [Nat.mul_sub, Nat.mul_one]
  exact bound

theorem sound (V : Finset ℕ) (E : Finset (ℕ × ℕ)) (Q : ℕ)
    (big : 2 ≤ Q) (few : (high V E Q).card ≤ Q)
    (many : Q*(Q-1) ≤ ((high V E Q).offDiag ∩ E).card) :
    yes V E Q := by
  have lim : ((high V E Q).offDiag ∩ E).card ≤ (high V E Q).offDiag.card :=
    card_le_card inter_subset_left
  have sz : (high V E Q).offDiag.card = (high V E Q).card*((high V E Q).card-1) := by
    rw [offDiag_card, Nat.mul_sub, Nat.mul_one]
  have exactSize : (high V E Q).card = Q := by
    by_contra h
    have strict : (high V E Q).card * (Q-1) < Q*(Q-1) :=
      Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
    have weak := Nat.mul_le_mul_left (high V E Q).card
      (Nat.sub_le_sub_right few 1)
    omega
  have equal : (high V E Q).offDiag ∩ E = (high V E Q).offDiag :=
    eq_of_subset_of_card_le inter_subset_left (by rw [sz, exactSize]; exact many)
  refine ⟨high V E Q, filter_subset _ _, exactSize, ?_⟩
  rw [← equal]
  exact inter_subset_right

/-- With Q-2 universal vertices, even one additional high vertex forces
a Q-clique by adjoining that vertex and one neighbor outside the join. -/
theorem comparator (V U : Finset ℕ) (E : Finset (ℕ × ℕ)) (Q : ℕ)
    (symm : ∀ x y, (x,y) ∈ E → (y,x) ∈ E)
    (size : Q = U.card+2) (sub : U ⊆ V)
    (univ : ∀ x ∈ U, ∀ y ∈ V, x ≠ y → (x,y) ∈ E)
    (neg : ¬yes V E Q) : high V E Q ⊆ U := by
  intro x hx
  by_contra xu
  obtain ⟨xv, deg⟩ := mem_filter.mp hx
  unfold degree at deg
  have out : ¬V.filter (fun y => x ≠ y ∧ (x,y) ∈ E) ⊆ U := by
    intro inside
    have small := card_le_card inside
    omega
  obtain ⟨y, nh, yu⟩ := not_subset.mp out
  obtain ⟨yv, ne, edge⟩ := mem_filter.mp nh
  have subset : insert x (insert y U) ⊆ V :=
    insert_subset xv (insert_subset yv sub)
  apply neg
  refine ⟨insert x (insert y U), subset, ?_, ?_⟩
  · rw [card_insert_of_not_mem (by simp [ne,xu]), card_insert_of_not_mem yu]
    omega
  · rintro ⟨a,b⟩ hp
    obtain ⟨ha,hb,n⟩ := mem_offDiag.mp hp
    change a ∈ insert x (insert y U) at ha
    change b ∈ insert x (insert y U) at hb
    change a ≠ b at n
    have av := subset ha
    have bv := subset hb
    by_cases h : a ∈ U
    · exact univ a h b bv n
    by_cases j : b ∈ U
    · exact symm b a (univ b j a av (Ne.symm n))
    simp only [mem_insert, h, j, or_false] at ha hb
    rcases ha with rfl|rfl <;> rcases hb with rfl|rfl
    · exact (n rfl).elim
    · exact edge
    · exact symm _ _ edge
    · exact (n rfl).elim

#print axioms countHigh
#print axioms complete
#print axioms sound
#print axioms comparator
end YesCore
