import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- The tree induction in the switched count. A vertex number denotes a
physical vertex, with fresh numbers for ports. A component can contribute
credit only at the number of its last boundary producer. -/
namespace SwitchedTrees
open Finset

inductive Kind where
  | data | port | other

inductive Tree where
  | tip (key : ℕ) (kind : Kind)
  | fork (key : ℕ) (left right : Tree)

namespace Tree

def root : Tree → ℕ
  | tip v _ | fork v _ _ => v

def sites : Tree → Finset ℕ
  | tip v _ => {v}
  | fork v l r => insert v (l.sites ∪ r.sites)

def leaves : Tree → ℕ
  | tip _ .data => 1
  | tip _ _ => 0
  | fork _ l r => l.leaves + r.leaves

def ports : Tree → ℕ
  | tip _ .port => 1
  | tip _ _ => 0
  | fork _ l r => l.ports + r.ports

inductive Below (u : Tree) : Tree → Prop
  | here : Below u u
  | left {v l r} : Below u l → Below u (fork v l r)
  | right {v l r} : Below u r → Below u (fork v l r)

variable {u t l r : Tree} {E : Finset ℕ}

theorem Below.subset (sub : Below u t) : u.sites ⊆ t.sites := by
  induction sub with
  | here => exact Subset.rfl
  | left _ ih =>
    intro x h
    exact mem_insert_of_mem (mem_union_left _ (ih h))
  | right _ ih =>
    intro x h
    exact mem_insert_of_mem (mem_union_right _ (ih h))

/-- The physical premise for a live child opposite a dead counted leaf.
The common producer sees every counted leaf of this child. There is a
live port outside its subtree. If that subtree is dead the producer
must be the last boundary producer of an eligible component. -/
def Supply (E : Finset ℕ) (t : Tree) : Prop :=
  ∃ u, Below u t ∧ u.leaves = t.leaves ∧ u.ports < t.ports ∧
    (u.ports = 0 → u.root ∈ E)

/-- Local hypotheses only. A meeting of two occupied branches needs
a changing signal. If just one side can change, it satisfies Supply. -/
def Valid (E : Finset ℕ) : Tree → Prop
  | tip _ _ => True
  | fork _ l r =>
    Valid E l ∧ Valid E r ∧ Disjoint l.sites r.sites ∧
    (0 < l.leaves → 0 < r.leaves →
      (r.ports = 0 → Supply E l) ∧ (l.ports = 0 → Supply E r))

def credit (E : Finset ℕ) (t : Tree) : ℕ := (t.sites ∩ E).card

def Bound (E : Finset ℕ) (t : Tree) : Prop :=
  (t.ports = 0 → t.leaves ≤ 1) ∧
  (0 < t.ports → t.leaves ≤ t.ports + credit E t)

theorem slack (s : Supply E t) (ih : ∀ w, Below w t → Bound E w) :
    t.leaves + 1 ≤ t.ports + credit E t ∧ 0 < t.ports := by
  obtain ⟨w, sub, eql, lt, mark⟩ := s
  obtain ⟨small, large⟩ := ih w sub
  have le : credit E w ≤ credit E t :=
    card_le_card (inter_subset_inter sub.subset Subset.rfl)
  by_cases h : w.ports = 0
  · have mem : w.root ∈ w.sites := by cases w <;> simp [root, sites]
    have pos : 0 < credit E w := card_pos.mpr ⟨_, mem_inter.mpr ⟨mem, mark h⟩⟩
    omega
  · omega

theorem combine (v : ℕ) (dis : Disjoint l.sites r.sites) :
    credit E l + credit E r ≤ credit E (fork v l r) := by
  have dj : Disjoint (l.sites ∩ E) (r.sites ∩ E) :=
    dis.mono (inter_subset_left) (inter_subset_left)
  unfold credit
  rw [← card_union_of_disjoint dj]
  apply card_le_card
  intro x h
  simp only [sites, mem_union, mem_inter, mem_insert] at h ⊢
  rcases h with ⟨a,b⟩ | ⟨a,b⟩
  · exact ⟨Or.inr (Or.inl a), b⟩
  · exact ⟨Or.inr (Or.inr a), b⟩

theorem subtree (valid : Valid E t) : ∀ w, Below w t → Bound E w := by
  induction t with
  | tip v k =>
    intro w sub
    cases sub
    cases k <;> simp [Bound, leaves, ports]
  | fork v l r il ir =>
    obtain ⟨hl, hr, dis, need⟩ := valid
    have left := il hl
    have right := ir hr
    intro w sub
    cases sub with
    | left h => exact left _ h
    | right h => exact right _ h
    | here =>
      obtain ⟨ld, ll⟩ := left l .here
      obtain ⟨rd, rl⟩ := right r .here
      have cost := combine (E := E) v dis
      simp only [Bound, leaves, ports]
      by_cases a : 0 < l.leaves
      · by_cases b : 0 < r.leaves
        · obtain ⟨needL, needR⟩ := need a b
          by_cases x : l.ports = 0
          · have := slack (needR x) right
            omega
          · by_cases y : r.ports = 0
            · have := slack (needL y) left
              omega
            · omega
        · omega
      · omega

/-- On live trees the total number of exceptions charged is at most
the number of eligible components. Different components may have
the same last producer. No injectivity of `last` is required. -/
theorem forest {V C : Type} (live : Finset V) (trees : V → Tree)
    (eligible : Finset C) (last : C → ℕ)
    (dis : live.toSet.PairwiseDisjoint (fun i => (trees i).sites))
    (ok : ∀ i ∈ live, Valid (eligible.image last) (trees i))
    (pos : ∀ i ∈ live, 0 < (trees i).ports) :
    (∑ i ∈ live, (trees i).leaves) ≤ (∑ i ∈ live, (trees i).ports) + eligible.card := by
  let E := eligible.image last
  let A := fun i => (trees i).sites ∩ E
  have dj : live.toSet.PairwiseDisjoint A := by
    intro i hi j hj ne
    exact (dis hi hj ne).mono inter_subset_left inter_subset_left
  have total : (∑ i ∈ live, credit E (trees i)) ≤ eligible.card := by
    change (∑ i ∈ live, (A i).card) ≤ eligible.card
    rw [← card_biUnion dj]
    have incl : live.biUnion A ⊆ E := by
      intro x mem
      obtain ⟨i, _, hx⟩ := mem_biUnion.mp mem
      exact (mem_inter.mp hx).2
    exact (card_le_card incl).trans card_image_le
  calc
    _ ≤ ∑ i ∈ live, ((trees i).ports + credit E (trees i)) :=
      sum_le_sum fun i hi => (subtree (ok i hi) _ .here).2 (pos i hi)
    _ ≤ _ := by rw [sum_add_distrib]; exact Nat.add_le_add_left total _

/-- In the switched case each eligible component has one live producer
among its marks. One fewer site can therefore count toward the extra
dead stops. The sets of dead marks need not be disjoint. -/
theorem allowance {C : Type} [DecidableEq C] (components eligible : Finset C)
    (size : C → ℕ) (dead : C → Finset ℕ) (inside : eligible ⊆ components)
    (quota : ∀ i ∈ components, (dead i).card + (if i ∈ eligible then 1 else 0) ≤ size i) :
    (components.biUnion dead).card + eligible.card ≤ ∑ i ∈ components, size i := by
  have ind : (∑ i ∈ components, if i ∈ eligible then 1 else 0 : ℕ) = eligible.card := by
    rw [← sum_filter]
    have eq : components.filter (· ∈ eligible) = eligible := by
      ext i
      exact mem_filter.trans (and_iff_right_of_imp (fun h => inside h))
    simp [eq]
  have all := sum_le_sum quota
  rw [sum_add_distrib, ind] at all
  exact (Nat.add_le_add_right card_biUnion_le eligible.card).trans all

#print axioms allowance
#print axioms subtree
#print axioms forest
end Tree
end SwitchedTrees
