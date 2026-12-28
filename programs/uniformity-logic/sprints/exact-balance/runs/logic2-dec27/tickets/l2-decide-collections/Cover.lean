import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith

namespace Collections
open Finset
abbrev Family := ℕ → Finset ℕ
-- C i consists of the row indices incident to i in a single collection.
def left (C : Family) (i : ℕ) (B : Finset ℕ) :=
  C i \ B.biUnion C

theorem decreasing (C : Family) (i : ℕ) {B D : Finset ℕ} (h : B ⊆ D) :
    left C i D ⊆ left C i B :=
  sdiff_subset_sdiff Subset.rfl (biUnion_subset_biUnion_of_subset_left C h)

def heavy (C : Family) (P : Finset ℕ) (e : ℕ) :=
  P.filter (fun i => e < (left C i (P.erase i)).card)

theorem unique_count (C : Family) (P : Finset ℕ) (W e : ℕ)
    (rows : ∀ i ∈ P, C i ⊆ range W) :
    (heavy C P e).card ≤ W / (e+1) := by
  let A := heavy C P e
  let single := fun i => left C i (P.erase i)
  have part (i : ℕ) (hi : i ∈ A) : i ∈ P := (mem_filter.mp hi).1
  have sub : A.biUnion single ⊆ range W := by
    refine biUnion_subset.mpr (fun i hi => ?_)
    exact sdiff_subset.trans (rows i (part i hi))
  have dis : (↑A : Set ℕ).PairwiseDisjoint single := by
    intro i hi j hj ne
    apply disjoint_left.mpr
    intro s hsi hsj
    have mem : j ∈ P.erase i := mem_erase.mpr ⟨Ne.symm ne, part j hj⟩
    exact (mem_sdiff.mp hsi).2 (mem_biUnion.mpr ⟨j, mem, (mem_sdiff.mp hsj).1⟩)
  apply (Nat.le_div_iff_mul_le (by omega : 0 < e+1)).mpr
  calc
    _ = ∑ _i ∈ A, (e+1) := (sum_const_nat (fun _ _ => rfl)).symm
    _ ≤ ∑ i ∈ A, (single i).card :=
      sum_le_sum (fun _i hi => (mem_filter.mp hi).2)
    _ = (A.biUnion single).card := (card_biUnion dis).symm
    _ ≤ (range W).card := card_le_card sub
    _ = W := card_range _

def difficult (C : Family) (X : Finset ℕ) (e L : ℕ) :=
  X.filter (fun i => ∀ B ∈ X.powerset, i ∉ B → B.card ≤ L → e < (left C i B).card)

theorem difficult_count (C : Family) (X : Finset ℕ) (W e L : ℕ)
    (limit : W / (e+1) = L) (rows : ∀ i ∈ X, C i ⊆ range W) :
    (difficult C X e L).card ≤ L := by
  by_contra! many
  obtain ⟨P, hP, size⟩ := exists_subset_card_eq (show L+1 ≤ _ from many)
  have inside : P ⊆ X := fun _i hi => (mem_filter.mp (hP hi)).1
  have sub : P ⊆ heavy C P e := by
    intro i hi
    refine mem_filter.mpr ⟨hi, (mem_filter.mp (hP hi)).2 (P.erase i)
      (mem_powerset.mpr ((erase_subset _ _).trans inside)) (by simp) ?_⟩
    rw [card_erase_of_mem hi, size]
    omega
  have bound := (card_le_card sub).trans
    (unique_count C P W e (fun i hi => rows i (inside hi)))
  omega

-- A pivot with few still separating collections after adding the other labels of P.
theorem pivot (J P : Finset ℕ) (A : ℕ → Finset ℕ) (L : ℕ)
    (hp : 0 < P.card) (budget : ∀ j ∈ J, (A j).card ≤ L) :
    ∃ i ∈ P, (J.filter (fun j => i ∈ A j)).card ≤ J.card*L / P.card := by
  by_contra! many
  let count := fun i => (J.filter (fun j => i ∈ A j)).card
  have tally : ∑ i ∈ P, count i = ∑ j ∈ J, (P.filter (fun i => i ∈ A j)).card := by
    simp only [count, card_filter]
    exact sum_comm
  have lt : J.card*L < P.card * (J.card*L / P.card + 1) :=
    (Nat.div_lt_iff_lt_mul hp).mp (by omega) |>.trans_eq (Nat.mul_comm _ _)
  have le : P.card * (J.card*L / P.card + 1) ≤ J.card*L := by
    calc
      _ = ∑ _i ∈ P, (J.card*L / P.card + 1) := (sum_const_nat (fun _ _ => rfl)).symm
      _ ≤ ∑ i ∈ P, count i := sum_le_sum many
      _ = _ := tally
      _ ≤ ∑ _j ∈ J, L := sum_le_sum (fun j hj =>
        (card_le_card (show P.filter (fun i => i ∈ A j) ⊆ A j from
          fun _i hi => (mem_filter.mp hi).2)).trans (budget j hj))
      _ = _ := sum_const_nat (fun _ _ => rfl)
  omega

-- Combine the small covers. For disjunctions the uncovered sets shrink
-- under all the other unions, even when rows repeat at different indices.
theorem mask (X J : Finset ℕ) (C : ℕ → Family) (W e L p : ℕ)
    (limit : W / (e+1) = L) (hp : 0 < p)
    (rows : ∀ j ∈ J, ∀ i ∈ X, C j i ⊆ range W)
    (room : p + J.card*L ≤ X.card) :
    ∃ i ∈ X, ∃ B ⊆ X, i ∉ B ∧ B.card ≤ p-1+(J.card*L/p)*L ∧
      ∀ j ∈ J, (left (C j) i B).card ≤ e := by
  let D := fun j => difficult (C j) X e L
  have excluded : (J.biUnion D).card ≤ J.card*L := by
    calc
      _ ≤ ∑ j ∈ J, (D j).card := card_biUnion_le
      _ ≤ ∑ _j ∈ J, L :=
        sum_le_sum (fun j hj => difficult_count (C j) X W e L limit (rows j hj))
      _ = _ := sum_const_nat (fun _ _ => rfl)
  have space : p ≤ (X \ J.biUnion D).card :=
    le_trans (by omega : p ≤ X.card - (J.biUnion D).card) (le_card_sdiff _ _)
  obtain ⟨P, hP, size⟩ := exists_subset_card_eq space
  have inside : P ⊆ X := hP.trans sdiff_subset
  let A := fun j => heavy (C j) P e
  have bound (j : ℕ) (hj : j ∈ J) : (A j).card ≤ L :=
    (unique_count (C j) P W e (fun i hi => rows j hj i (inside hi))).trans_eq limit
  obtain ⟨i, hi, few⟩ := pivot J P A L (by omega) bound
  let T := J.filter (fun j => i ∈ A j)
  have small : T.card ≤ J.card*L/p := by rw [← size]; exact few
  have can (j : ℕ) (hj : j ∈ T) :
      ∃ B ⊆ X, i ∉ B ∧ B.card ≤ L ∧ (left (C j) i B).card ≤ e := by
    have out : i ∉ D j := fun h =>
      (mem_sdiff.mp (hP hi)).2 (mem_biUnion.mpr ⟨j,(mem_filter.mp hj).1,h⟩)
    by_contra! all
    exact out (mem_filter.mpr ⟨inside hi, fun B hB => all B (mem_powerset.mp hB)⟩)
  choose! U hU using can
  let B := P.erase i ∪ T.biUnion U
  refine ⟨i, inside hi, B, union_subset ((erase_subset _ _).trans inside)
    (biUnion_subset.mpr (fun j hj => (hU j hj).1)), ?_, ?_, ?_⟩
  · intro h
    rcases mem_union.mp h with h | h
    · exact (mem_erase.mp h).1 rfl
    · obtain ⟨j, hj, hji⟩ := mem_biUnion.mp h
      exact (hU j hj).2.1 hji
  · calc
      _ ≤ (P.erase i).card + (T.biUnion U).card := card_union_le _ _
      _ ≤ p-1 + ∑ j ∈ T, (U j).card := by
        rw [card_erase_of_mem hi, size]
        exact Nat.add_le_add_left card_biUnion_le _
      _ ≤ p-1 + ∑ _j ∈ T, L :=
        Nat.add_le_add_left (sum_le_sum (fun j hj => (hU j hj).2.2.1)) _
      _ = p-1 + T.card*L := by rw [sum_const_nat (fun _ _ => rfl)]
      _ ≤ _ := Nat.add_le_add_left (Nat.mul_le_mul_right L small) _
  · intro j hj
    by_cases jt : j ∈ T
    · have sub : U j ⊆ B := fun s hs =>
        mem_union_right _ (mem_biUnion.mpr ⟨j, jt, hs⟩)
      exact (card_le_card (decreasing (C j) i sub)).trans (hU j jt).2.2.2
    · have sub : P.erase i ⊆ B := subset_union_left
      refine (card_le_card (decreasing (C j) i sub)).trans ?_
      by_contra! large
      exact jt (mem_filter.mpr ⟨hj, mem_filter.mpr ⟨hi,large⟩⟩)

-- A report spends errors only on forced coordinates.
def admissible (lo hi report : Finset ℕ) (E : ℕ) :=
  (lo \ report).card + (report \ hi).card ≤ E

-- A is mandatory on the first input. On the second, any vector in
-- the coordinatewise interval [lo,B] is allowed before errors.
theorem common (A B lo : Finset ℕ) (E : ℕ) (below : lo ⊆ A) (fit : lo ⊆ B)
    (close : (A \ B).card ≤ 2*E) :
    ∃ R, admissible A A R E ∧ admissible lo B R E := by
  obtain ⟨D, sub, sz⟩ := exists_subset_card_eq (min_le_left (A \ B).card E)
  refine ⟨A \ D, ?_, ?_⟩
  · have hit : A \ (A \ D) ⊆ D := by
      intro i hi
      obtain ⟨mem, out⟩ := mem_sdiff.mp hi
      by_contra no
      exact out (mem_sdiff.mpr ⟨mem,no⟩)
    have none : (A \ D) \ A = ∅ := sdiff_eq_empty_iff_subset.mpr sdiff_subset
    unfold admissible
    rw [none, card_empty]
    have small := card_le_card hit
    omega
  · have hit : (A \ D) \ B ⊆ (A \ B) \ D := by
      intro i hi
      obtain ⟨mem, out⟩ := mem_sdiff.mp hi
      exact mem_sdiff.mpr ⟨mem_sdiff.mpr ⟨(mem_sdiff.mp mem).1,out⟩,
        (mem_sdiff.mp mem).2⟩
    have none : lo \ (A \ D) = ∅ := by
      apply sdiff_eq_empty_iff_subset.mpr
      intro i hi
      exact mem_sdiff.mpr ⟨below hi,fun h => (mem_sdiff.mp (sub h)).2 (fit hi)⟩
    unfold admissible
    rw [none, card_empty]
    have small := card_le_card hit
    rw [card_sdiff sub] at small
    omega

-- Monotone tests on the singleton versus interval inputs reduce
-- to disjunctions on their singleton columns.
theorem singleton (f : Finset ℕ → Finset ℕ)
    (mono : ∀ S T, S ⊆ T → f S ⊆ f T)
    (i : ℕ) (B : Finset ℕ) :
    f {i} \ f B ⊆ left (fun j => f {j}) i B := by
  apply sdiff_subset_sdiff Subset.rfl
  exact biUnion_subset.mpr (fun j hj => mono {j} B (singleton_subset_iff.mpr hj))

#print axioms decreasing
#print axioms unique_count
#print axioms difficult_count
#print axioms pivot
#print axioms mask
#print axioms common
#print axioms singleton
end Collections
