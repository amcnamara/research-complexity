import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ForcedCells
open Finset

-- Count pairs (label, map) in either order.
def maps (G : Finset ℕ) (R : ℕ → ℕ → Prop) [DecidableRel R] (i : ℕ) :=
  G.filter (R i)

theorem charge (X G : Finset ℕ) (R : ℕ → ℕ → Prop) [DecidableRel R]
    (cap : ℕ → ℕ) (bound : ∀ g ∈ G, (X.filter (fun i => R i g)).card ≤ cap g) :
    ∑ i ∈ X, (maps G R i).card ≤ ∑ g ∈ G, cap g := by
  have flip : ∑ i ∈ X, (maps G R i).card =
      ∑ g ∈ G, (X.filter (fun i => R i g)).card := by
    simp only [maps, card_filter]
    exact sum_comm
  rw [flip]
  exact sum_le_sum bound

-- At most L heavy buckets per map in one size-d chunk
-- may contribute a singleton. All other occurrences are charged
-- against the given collision bound.
theorem heavy (X G : Finset ℕ) (R : ℕ → ℕ → Prop) [DecidableRel R]
    (C : ℕ → Finset ℕ) (L D : ℕ)
    (single : ∀ g ∈ G, ((X.filter (fun i => R i g)) \ C g).card ≤ L)
    (total : ∑ g ∈ G, (C g).card ≤ 2*D*X.card) :
    ∑ i ∈ X, (maps G R i).card ≤ 2*D*X.card + G.card*L := by
  have bound (g : ℕ) (hg : g ∈ G) :
      (X.filter (fun i => R i g)).card ≤ (C g).card + L := by
    have := le_card_sdiff (C g) (X.filter (fun i => R i g))
    have := single g hg
    omega
  refine (charge X G R (fun g => (C g).card + L) bound).trans ?_
  rw [sum_add_distrib, sum_const_nat (fun _ _ => rfl)]
  exact Nat.add_le_add_right total _

-- Count labels above a strict fraction 1/b of all maps.
theorem frequent (X G : Finset ℕ) (R : ℕ → ℕ → Prop) [DecidableRel R] (b : ℕ) :
    (X.filter (fun i => G.card < b*(maps G R i).card)).card * G.card ≤
      b*(∑ i ∈ X, (maps G R i).card) := by
  let A := X.filter (fun i => G.card < b*(maps G R i).card)
  calc
    _ = ∑ _i ∈ A, G.card := (sum_const_nat (fun _ _ => rfl)).symm
    _ ≤ ∑ i ∈ A, b*(maps G R i).card :=
      sum_le_sum (fun _ hi => (mem_filter.mp hi).2.le)
    _ ≤ ∑ i ∈ X, b*(maps G R i).card :=
      sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (by intros; exact Nat.zero_le _)
    _ = _ := (mul_sum _ _ _).symm

-- The only possible first label from T in the selected pool P is i.
-- Later witnesses avoid the light buckets through i. Earlier witnesses
-- may touch them on maps in prev. W is the witness chosen for this cell.
def hit (G P T : Finset ℕ) (f : ℕ → ℕ → ℕ) :=
  G.filter fun g => ∃ x ∈ P, x ∈ T ∧ ∃ y ∈ T, y ≠ x ∧ f g x = f g y

theorem diluted (G P T H prev W : Finset ℕ) (f : ℕ → ℕ → ℕ) (i r : ℕ)
    (only : ∀ x ∈ P, x ∈ T → x = i)
    (history : ∀ g ∈ G, g ∉ H → ∀ j ∈ T, j ≠ i → f g i = f g j →
      g ∈ prev ∨ j ∈ W)
    (pair : ∀ j ∈ W, j ≠ i → (G.filter (fun g => f g i = f g j)).card ≤ r)
    (h : 8*H.card ≤ G.card) (u : 16*prev.card ≤ G.card)
    (v : 16*W.card*r ≤ G.card) :
    4*(hit G P T f).card ≤ G.card := by
  let B := fun j => G.filter (fun g => f g i = f g j)
  have sub : hit G P T f ⊆ (H ∪ prev) ∪ (W.erase i).biUnion B := by
    intro g hg
    obtain ⟨inG,x,xp,xt,j,jt,ne,eq⟩ := mem_filter.mp hg
    have xi := only x xp xt
    subst x
    by_cases big : g ∈ H
    · exact mem_union_left _ (mem_union_left _ big)
    rcases history g inG big j jt ne eq with early | present
    · exact mem_union_left _ (mem_union_right _ early)
    exact mem_union_right _ (mem_biUnion.mpr ⟨j,mem_erase.mpr ⟨ne,present⟩,
      mem_filter.mpr ⟨inG,eq⟩⟩)
  have cost : ((W.erase i).biUnion B).card ≤ W.card*r := by
    calc
      _ ≤ ∑ j ∈ W.erase i, (B j).card := card_biUnion_le
      _ ≤ ∑ _j ∈ W.erase i, r := sum_le_sum
        (fun j hj => pair j (mem_erase.mp hj).2 (mem_erase.mp hj).1)
      _ = (W.erase i).card*r := sum_const_nat (fun _ _ => rfl)
      _ ≤ _ := Nat.mul_le_mul_right r (card_le_card (erase_subset _ _))
  have outer := (card_le_card sub).trans (card_union_le _ _)
  have inner := card_union_le H prev
  linarith

-- One support formed from the union of the selected certificates
-- forces zero at all the chosen positions and retains all positives.
theorem overflow (J : Finset ℕ) (E k d : ℕ) (W : ℕ → Finset ℕ)
    (positive zero : ℕ → Finset ℕ → Prop)
    (size : E < J.card)
    (width : ∀ i ∈ J, (W i).card ≤ k) (fit : J.card*k ≤ d)
    (cert : ∀ i ∈ J, ∀ T, W i ⊆ T → positive i T)
    (forced : ∀ i ∈ J, zero i (J.biUnion W))
    (atMost : ∀ T : Finset ℕ, T.card ≤ d → ∃ bad : Finset ℕ, bad.card ≤ E ∧
      ∀ i ∈ J, zero i T → positive i T → i ∈ bad) : False := by
  let T := J.biUnion W
  have budget : T.card ≤ d := by
    calc
      _ ≤ ∑ i ∈ J, (W i).card := card_biUnion_le
      _ ≤ ∑ _i ∈ J, k := sum_le_sum width
      _ = J.card*k := sum_const_nat (fun _ _ => rfl)
      _ ≤ _ := fit
  obtain ⟨bad,small,err⟩ := atMost T budget
  have sub : J ⊆ bad := by
    intro i hi
    exact err i hi (forced i hi) (cert i hi T (subset_biUnion_of_mem W hi))
  exact (not_lt_of_le ((card_le_card sub).trans small)) size

#print axioms charge
#print axioms heavy
#print axioms frequent
#print axioms diluted
#print axioms overflow
end ForcedCells
