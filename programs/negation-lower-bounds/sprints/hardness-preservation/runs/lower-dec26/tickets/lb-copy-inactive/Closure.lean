import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Set.Basic

namespace Inactive.Closure

variable {I Y : Type} (S : I → Set Y)

/-- All valid two-way covers of the sets labelling a bit. -/
def step (z : I → Prop) (i : I) : Prop :=
  z i ∧ ∀ j k, S i ⊆ S j ∪ S k → z j ∨ z k

def run (x : I → Prop) : ℕ → I → Prop
  | 0 => x
  | n + 1 => step S (run x n)

def meet (z : I → Prop) (A : Set Y) : Prop :=
  ∀ i, A ⊆ S i → z i

variable {S} {x z : I → Prop}

theorem below (n) (i : I) (h : run S x n i) : x i := by
  induction n with
  | zero => exact h
  | succ _ ih => exact ih h.1

theorem preserve {y : Y} (start : ∀ i, y ∈ S i → x i)
    (n : ℕ) (i : I) (mem : y ∈ S i) : run S x n i := by
  induction n generalizing i with
  | zero => exact start i mem
  | succ _ ih =>
    refine ⟨ih i mem, ?_⟩
    intro j k sub
    exact Or.imp (ih j) (ih k) (sub mem)

theorem stable [Fintype I] (S : I → Set Y) (x : I → Prop) :
    step S (run S x (Fintype.card I)) = run S x (Fintype.card I) := by
  classical
  let support (n : ℕ) := Finset.univ.filter (run S x n)
  have decrease (n : ℕ) (ne : step S (run S x n) ≠ run S x n) :
      (support (n+1)).card < (support n).card := by
    apply Finset.card_lt_card
    constructor
    · intro i hi
      obtain ⟨mem, ok⟩ := Finset.mem_filter.mp hi
      exact Finset.mem_filter.mpr ⟨mem, ok.1⟩
    · intro le
      apply ne
      funext i
      apply propext
      refine ⟨fun h => h.1, fun h => ?_⟩
      exact (Finset.mem_filter.mp (le (Finset.mem_filter.mpr ⟨Finset.mem_univ i, h⟩))).2
  have bound (n : ℕ) (ne : step S (run S x n) ≠ run S x n) :
      (support n).card + n ≤ Fintype.card I := by
    induction n with
    | zero => exact Finset.card_le_univ _
    | succ n ih =>
      have prev : step S (run S x n) ≠ run S x n := by
        intro eq
        apply ne
        rw [run, eq]
        exact eq
      have d := decrease n prev
      have b := ih prev
      omega
  by_contra ne
  have b := bound _ ne
  have d := decrease _ ne
  omega

theorem cover {i : I} {B C : Set Y} (fix : step S z = z)
    (sub : S i ⊆ B ∪ C) (on : z i) : meet S z B ∨ meet S z C := by
  classical
  have all : step S z i := fix.symm ▸ on
  by_cases left : meet S z B
  · exact Or.inl left
  · right
    intro k hk
    by_contra nk
    apply left
    intro j hj
    exact (all.2 j k (sub.trans (Set.union_subset_union hj hk))).resolve_right nk

/-- A signal records its trace and its truth value at the current input.
Only incomparable unions must have a representative in S. -/
inductive Signal (S : I → Set Y) (x : I → Prop) : Set Y → Prop → Prop
  | leaf (i : I) : Signal S x (S i) (x i)
  | both {A B a b} : Signal S x A a → Signal S x B b → Signal S x (A ∩ B) (a ∧ b)
  | either {A B a b} : Signal S x A a → Signal S x B b →
      (A ⊆ B ∨ B ⊆ A ∨ ∃ i, S i = A ∪ B) → Signal S x (A ∪ B) (a ∨ b)

theorem safe {A : Set Y} {a : Prop} (fix : step S z = z)
    (le : ∀ i, z i → x i) (g : Signal S x A a) (h : meet S z A) : a := by
  induction g with
  | leaf i => exact le i (h i (Set.Subset.rfl))
  | both _ _ l r =>
    exact ⟨l (fun i hi => h i (Set.inter_subset_left.trans hi)),
      r (fun i hi => h i (Set.inter_subset_right.trans hi))⟩
  | @either A B a b _ _ choices l r =>
    rcases choices with ab | ba | ⟨i, eq⟩
    · right
      apply r
      intro j bj
      exact h j (Set.union_subset (ab.trans bj) bj)
    · left
      apply l
      intro j aj
      exact h j (Set.union_subset aj (ba.trans aj))
    · exact Or.imp l r (cover (B := A) (C := B) fix (i := i) eq.le (h i eq.ge))

#print axioms below
#print axioms preserve
#print axioms stable
#print axioms cover
#print axioms safe

end Inactive.Closure
