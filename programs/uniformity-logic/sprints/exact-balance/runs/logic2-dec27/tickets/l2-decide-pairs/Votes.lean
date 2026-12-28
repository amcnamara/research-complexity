import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PairVotes
open Finset

-- T enumerates distinct common positions used by one target label.
-- P t is its pool there. Y g records all colliding labels for map g.
def votes (G : Finset ℕ) (P Y : ℕ → Finset ℕ) (t : ℕ) :=
  (G.filter (fun g => (P t ∩ Y g).Nonempty)).card

theorem all_maps (G : Finset ℕ) (P Y : ℕ → Finset ℕ) (t i : ℕ)
    (self : i ∈ P t) (hidden : ∀ g ∈ G, i ∈ Y g) :
    votes G P Y t = G.card := by
  unfold votes
  rw [filter_true_of_mem (fun g hg => ⟨i,mem_inter.mpr ⟨self, hidden g hg⟩⟩)]

-- No independence assumption. For each fixed map, the sum over positions
-- is bounded by that map's load times the pair agreement bound L.
theorem traffic (G T : Finset ℕ) (P Y : ℕ → Finset ℕ) (L : ℕ)
    (agree : ∀ g ∈ G, ∀ j ∈ Y g, (T.filter (fun t => j ∈ P t)).card ≤ L) :
    ∑ t ∈ T, votes G P Y t ≤ L * ∑ g ∈ G, (Y g).card := by
  have turn : ∑ t ∈ T, votes G P Y t =
      ∑ g ∈ G, (T.filter (fun t => (P t ∩ Y g).Nonempty)).card := by
    simp only [votes, card_filter]
    exact sum_comm
  rw [turn, mul_sum]
  apply sum_le_sum
  intro g hg
  let A := fun j => T.filter (fun t => j ∈ P t)
  have sub : T.filter (fun t => (P t ∩ Y g).Nonempty) ⊆ (Y g).biUnion A := by
    intro t ht
    obtain ⟨hT, j, hj⟩ := mem_filter.mp ht
    obtain ⟨hp,hy⟩ := mem_inter.mp hj
    exact mem_biUnion.mpr ⟨j,hy,mem_filter.mpr ⟨hT,hp⟩⟩
  calc
    _ ≤ ((Y g).biUnion A).card := card_le_card sub
    _ ≤ ∑ j ∈ Y g, (A j).card := card_biUnion_le
    _ ≤ ∑ _j ∈ Y g, L := sum_le_sum (agree g hg)
    _ = _ := by rw [sum_const_nat (fun _ _ => rfl), Nat.mul_comm]

-- Every positive vote on a clean position consumes at least one fourth
-- of a full vote, including replies whose pooled fraction is intermediate.
theorem exclude (G T U bad : Finset ℕ) (P Y : ℕ → Finset ℕ) (L : ℕ)
    (maps : 0 < G.card) (trials : 0 < T.card)
    (agree : ∀ g ∈ G, ∀ j ∈ Y g, (T.filter (fun t => j ∈ P t)).card ≤ L)
    (budget : 32*L*(∑ g ∈ G, (Y g).card) ≤ G.card*T.card)
    (few : 8*bad.card ≤ T.card)
    (clean : ∀ t ∈ T, t ∈ U → t ∉ bad → G.card ≤ 4*votes G P Y t) :
    4*(T ∩ U).card ≤ T.card ∧ 2*(T ∩ U).card < T.card := by
  let Z := (T ∩ U) \ bad
  have bill : Z.card*G.card ≤ 4 * (∑ t ∈ T, votes G P Y t) := by
    calc
      _ = ∑ _t ∈ Z, G.card := (sum_const_nat (fun _ _ => rfl)).symm
      _ ≤ ∑ t ∈ Z, 4*votes G P Y t := by
        refine sum_le_sum (fun t ht => ?_)
        obtain ⟨h, clear⟩ := mem_sdiff.mp ht
        exact clean t (mem_inter.mp h).1 (mem_inter.mp h).2 clear
      _ ≤ ∑ t ∈ T, 4*votes G P Y t := by
        apply sum_le_sum_of_subset_of_nonneg (sdiff_subset.trans inter_subset_left)
        intros
        exact Nat.zero_le _
      _ = _ := (mul_sum _ _ _).symm
  have cap : 8*Z.card ≤ T.card := by
    apply Nat.le_of_mul_le_mul_right _ maps
    have total := traffic G T P Y L agree
    linarith
  have ht : (T ∩ U).card ≤ bad.card + Z.card := by
    have cover : T ∩ U ⊆ bad ∪ Z := by
      intro t h
      by_cases hb : t ∈ bad
      · exact mem_union_left _ hb
      exact mem_union_right _ (mem_sdiff.mpr ⟨h,hb⟩)
    exact (card_le_card cover).trans (card_union_le bad Z)
  omega

theorem includeHidden (G T U bad : Finset ℕ) (P Y : ℕ → Finset ℕ) (i : ℕ)
    (self : ∀ t ∈ T, i ∈ P t) (hidden : ∀ g ∈ G, i ∈ Y g)
    (trials : 0 < T.card) (few : 8*bad.card ≤ T.card)
    (clean : ∀ t ∈ T, votes G P Y t = G.card → t ∉ bad → t ∈ U) :
    T.card < 2*(T ∩ U).card := by
  have cover : T ⊆ bad ∪ (T ∩ U) := by
    intro t h
    by_cases hb : t ∈ bad
    · exact mem_union_left _ hb
    have v := all_maps G P Y t i (self t h) hidden
    exact mem_union_right _ (mem_inter.mpr ⟨h,clean t h v hb⟩)
  have := (card_le_card cover).trans (card_union_le bad (T ∩ U))
  omega

-- When all singleton reports are exact, choose a best map without
-- knowing the total support size. The count of isolated labels suffices.
theorem best (G S : Finset ℕ) (A Y : ℕ → Finset ℕ) (g r : ℕ)
    (sizes : ∀ j ∈ G, (A j).card + (Y j).card = S.card)
    (good : ∃ j ∈ G, (Y j).card ≤ r)
    (mem : g ∈ G) (most : ∀ j ∈ G, (A j).card ≤ (A g).card) :
    (Y g).card ≤ r := by
  obtain ⟨j,hj,h⟩ := good
  have := most j hj
  have := sizes g mem
  have := sizes j hj
  omega

-- The walk has a single simultaneous correct event. Counts here are
-- for map-seed pairs in a rectangle G by M of equally likely inputs.
theorem gap (G M V F B : ℕ)
    (error : 12*B ≤ G*M) (plus : F ≤ V*M+B) (minus : V*M ≤ F+B) :
    (4*V ≤ G → 3*F ≤ G*M) ∧ (V = G → 2*(G*M) ≤ 3*F) := by
  constructor
  · intro h
    have := Nat.mul_le_mul_right M h
    linarith
  · intro h
    subst V
    omega

#print axioms all_maps
#print axioms traffic
#print axioms exclude
#print axioms includeHidden
#print axioms best
#print axioms gap
end PairVotes
