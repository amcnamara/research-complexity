import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CommonErrors
open Finset
abbrev Cells := Finset (ℕ × ℕ)
abbrev Columns := ℕ → Cells
-- First coordinate is the common position. Second coordinate is the table.
def pos (A : Cells) := A.image Prod.fst

-- Singleton high versus a support of possible competitors. Split
-- the differing positions into two error sets, never splitting a position.
theorem common (A B : Cells) (E : ℕ) (near : (pos (A \ B)).card ≤ 2*E) :
    ∃ Y : Cells, A ∩ B ⊆ Y ∧ Y ⊆ A ∧
      (pos (A \ Y)).card ≤ E ∧ (pos (Y \ B)).card ≤ E := by
  let V := pos (A \ B)
  obtain ⟨D, sub, size⟩ := exists_subset_card_eq (min_le_left V.card E)
  let Y := A.filter (fun x => x ∈ B ∨ x.1 ∉ D)
  refine ⟨Y, ?_, filter_subset _ _, ?_, ?_⟩
  · intro x hx
    exact mem_filter.mpr ⟨(mem_inter.mp hx).1, Or.inl (mem_inter.mp hx).2⟩
  · have part : pos (A \ Y) ⊆ D := by
      intro p hp
      obtain ⟨x, hx, rfl⟩ := mem_image.mp hp
      obtain ⟨ha, no⟩ := mem_sdiff.mp hx
      by_contra miss
      exact no (mem_filter.mpr ⟨ha,Or.inr miss⟩)
    exact (card_le_card part).trans (size.le.trans (min_le_right _ _))
  · have part : pos (Y \ B) ⊆ V \ D := by
      intro p hp
      obtain ⟨x, hx, rfl⟩ := mem_image.mp hp
      obtain ⟨hy, no⟩ := mem_sdiff.mp hx
      obtain ⟨ha, h⟩ := mem_filter.mp hy
      exact mem_sdiff.mpr ⟨mem_image_of_mem _ (mem_sdiff.mpr ⟨ha,no⟩), h.resolve_left no⟩
    have sm := card_le_card part
    rw [card_sdiff sub] at sm
    change V.card ≤ 2*E at near
    omega

-- If Y misses at most E positions forced by A and has at most E
-- positions outside B then all directed conflicts fit in 2E positions.
theorem readout (A B Y : Cells) (E : ℕ)
    (missing : (pos (A \ Y)).card ≤ E) (extra : (pos (Y \ B)).card ≤ E) :
    (pos (A \ B)).card ≤ 2*E := by
  have sub : pos (A \ B) ⊆ pos (A \ Y) ∪ pos (Y \ B) := by
    intro p hp
    obtain ⟨x, hx, rfl⟩ := mem_image.mp hp
    obtain ⟨a, b⟩ := mem_sdiff.mp hx
    by_cases y : x ∈ Y
    · exact mem_union_right _ (mem_image_of_mem _ (mem_sdiff.mpr ⟨y,b⟩))
    · exact mem_union_left _ (mem_image_of_mem _ (mem_sdiff.mpr ⟨a,y⟩))
  have h := (card_le_card sub).trans (card_union_le _ _)
  omega

def fresh (C : Columns) (i : ℕ) (P : Finset ℕ) := C i \ P.biUnion C
def uniqueTo (C : Columns) (i : ℕ) (X : Finset ℕ) := fresh C i (X.erase i)
def sep (C : Columns) (X : Finset ℕ) (d t : ℕ) :=
  ∀ i ∈ X, ∀ P ⊆ X, i ∉ P → P.card < d → t ≤ (pos (fresh C i P)).card

-- Count cells only after projecting for the distance requirement.
theorem disjoint_count (C : Columns) (Y P : Finset ℕ) (U : Cells) (t : ℕ)
    (sub : P ⊆ Y) (fit : ∀ i ∈ P, C i ⊆ U)
    (many : ∀ i ∈ P, t ≤ (uniqueTo C i Y).card) :
    P.card*t ≤ U.card := by
  let A := fun i => uniqueTo C i Y
  have dis : (↑P : Set ℕ).PairwiseDisjoint A := by
    intro i hi j hj ne
    apply disjoint_left.mpr
    intro x hx hy
    exact (mem_sdiff.mp hx).2 (mem_biUnion.mpr
      ⟨j, mem_erase.mpr ⟨Ne.symm ne,sub hj⟩, (mem_sdiff.mp hy).1⟩)
  have inside : P.biUnion A ⊆ U :=
    biUnion_subset.mpr (fun i hi => sdiff_subset.trans (fit i hi))
  calc
    _ = ∑ _i ∈ P, t := (sum_const_nat (fun _ _ => rfl)).symm
    _ ≤ ∑ i ∈ P, (A i).card := sum_le_sum many
    _ = (P.biUnion A).card := (card_biUnion dis).symm
    _ ≤ _ := card_le_card inside

-- Each added competitor can remove at least one non-private cell.
theorem increment (C : Columns) (X : Finset ℕ) (d t i : ℕ) (law : sep C X d t)
    (hi : i ∈ X) (cheap : (uniqueTo C i X).card < t)
    (P : Finset ℕ) (sub : P ⊆ X) (out : i ∉ P) (few : P.card < d) :
    t + (d-1-P.card) ≤ (fresh C i P).card := by
  let A := fresh C i P
  let B := uniqueTo C i X
  have below : t ≤ A.card := (law i hi P sub out few).trans card_image_le
  by_contra! small
  have enough : A.card-t+1 ≤ (A \ B).card :=
    le_trans (by change B.card < t at cheap; omega) (le_card_sdiff B A)
  obtain ⟨R, avail, size⟩ := exists_subset_card_eq enough
  have get (x : ℕ × ℕ) (hx : x ∈ R) : ∃ j ∈ X.erase i, x ∈ C j := by
    obtain ⟨a, b⟩ := mem_sdiff.mp (avail hx)
    apply mem_biUnion.mp
    by_contra no
    exact b (mem_sdiff.mpr ⟨(mem_sdiff.mp a).1,no⟩)
  choose! f hf using get
  let Q := P ∪ R.image f
  have safe : Q ⊆ X.erase i := by
    intro j hj
    rcases mem_union.mp hj with p | r
    · exact mem_erase.mpr ⟨fun eq => out (eq ▸ p), sub p⟩
    · obtain ⟨x,hx,rfl⟩ := mem_image.mp r
      exact (hf x hx).1
  have budget : Q.card < d := by
    have h : Q.card ≤ P.card + R.card :=
      (card_union_le _ _).trans (Nat.add_le_add_left card_image_le _)
    change A.card < _ at small
    omega
  have residual : fresh C i Q ⊆ A \ R := by
    intro x hx
    obtain ⟨mem, no⟩ := mem_sdiff.mp hx
    refine mem_sdiff.mpr ⟨mem_sdiff.mpr ⟨mem,fun h =>
      no (biUnion_subset_biUnion_of_subset_left C subset_union_left h)⟩, ?_⟩
    intro xr
    exact no (mem_biUnion.mpr ⟨f x,mem_union_right _ (mem_image_of_mem f xr),(hf x xr).2⟩)
  have low := (law i hi Q (safe.trans (erase_subset _ _))
    (fun h => (mem_erase.mp (safe h)).1 rfl) budget).trans
    (card_image_le.trans (card_le_card residual))
  rw [card_sdiff (avail.trans sdiff_subset)] at low
  change B.card < t at cheap
  omega

theorem capacity (C : Columns) (X : Finset ℕ) (d t : ℕ) (U : Cells)
    (law : sep C X d t) (fit : ∀ i ∈ X, C i ⊆ U)
    (targets : d ≤ X.card) (ht : 0 < t)
    (room : 2*(U.card/t) ≤ X.card) :
    d*t ≤ U.card ∧ ∑ j ∈ range d, (t + (d-1-j)) ≤ U.card := by
  obtain ⟨P, sub, size⟩ := exists_subset_card_eq targets
  have many (i : ℕ) (hi : i ∈ P) : t ≤ (uniqueTo C i P).card := by
    apply (law i (sub hi) (P.erase i) ((erase_subset _ _).trans sub)
      (by simp) ?_).trans card_image_le
    rw [card_erase_of_mem hi]
    have := card_pos.mpr (show P.Nonempty from ⟨i,hi⟩)
    omega
  have base := disjoint_count C P P U t Subset.rfl (fun i hi => fit i (sub hi)) many
  rw [size] at base
  refine ⟨base, ?_⟩
  let H := X.filter (fun i => t ≤ (uniqueTo C i X).card)
  have bound : H.card*t ≤ U.card :=
    disjoint_count C X H U t (filter_subset _ _)
      (fun i hi => fit i (mem_filter.mp hi).1) (fun _ hi => (mem_filter.mp hi).2)
  have low := (Nat.le_div_iff_mul_le ht).mpr base
  have high := (Nat.le_div_iff_mul_le ht).mpr bound
  have space : d ≤ (X \ H).card := le_trans (by omega) (le_card_sdiff H X)
  obtain ⟨Q, hQ, count⟩ := exists_subset_card_eq space
  have acc (Z : Finset ℕ) (good : Z ⊆ X \ H) (limit : Z.card ≤ d) :
      ∑ j ∈ range Z.card, (t + (d-1-j)) ≤ (Z.biUnion C).card := by
    induction Z using Finset.induction_on with
    | empty => simp
    | @insert i S no ih =>
      have inc : S ⊆ X \ H := (subset_insert _ _).trans good
      obtain ⟨ix, avoid⟩ := mem_sdiff.mp (good (mem_insert_self i S))
      have cheap : (uniqueTo C i X).card < t :=
        lt_of_not_ge (fun h => avoid (mem_filter.mpr ⟨ix,h⟩))
      rw [card_insert_of_not_mem no] at limit
      have step := increment C X d t i law ix cheap S (inc.trans sdiff_subset) no limit
      rw [card_insert_of_not_mem no, sum_range_succ, biUnion_insert,
        ← card_sdiff_add_card, add_comm]
      exact Nat.add_le_add step (ih inc (by omega))
  have done := acc Q hQ count.le
  rw [count] at done
  exact done.trans (card_le_card (biUnion_subset.mpr
    (fun i hi => fit i (mem_sdiff.mp (hQ hi)).1)))

-- b = ceil(q / m). R copies of a sweep of q*b consecutive positions.
theorem packed (m q b W R : ℕ) (fit : q*b ≤ W) (tail : W < (R+1)*(q*b))
    (round : b*m ≤ 2*q) :
    0 < R ∧ m*W ≤ 4*q*(q*R) := by
  have pos : 0 < R := by
    by_contra! h
    rw [show R = 0 by omega, zero_add, one_mul] at tail
    omega
  refine ⟨pos, ?_⟩
  calc
    _ ≤ m*((R+1)*(q*b)) := Nat.mul_le_mul_left _ tail.le
    _ = (R+1)*q*(b*m) := by ring
    _ ≤ (2*R)*q*(2*q) := Nat.mul_le_mul (Nat.mul_le_mul_right _ (by omega)) round
    _ = _ := by ring

theorem weight (m q W R t : ℕ) (positive : 0 < q)
    (cap : m*W ≤ 4*q*(q*R)) (slack : 8*q*t ≤ m*W) :
    2*t ≤ q*R := by
  apply Nat.le_of_mul_le_mul_left _ (show 0 < 4*q by omega)
  calc
    _ = 8*q*t := by ring
    _ ≤ _ := slack.trans cap

-- The b*m rectangle can contain unused values. Only y below q
-- is ever assigned. Different points or copies have disjoint positions.
theorem place (m q b R j x y : ℕ) (hm : 0 < m)
    (slots : q ≤ b*m) (hj : j < R) (hx : x < q) (hy : y < q) :
    let z := (j*q+x)*b + y/m
    z < R*(q*b) ∧ z/b/q = j ∧ z/b%q = x ∧ z%b*m + y%m = y ∧ y%m < m := by
  have hz : y/m < b := (Nat.div_lt_iff_lt_mul hm).mpr (hy.trans_le slots)
  dsimp only
  have div (a c k : ℕ) (hc : c < k) :
      (a*k+c)/k = a ∧ (a*k+c)%k = c := by
    rw [Nat.mul_comm a k, Nat.add_comm (k*a), Nat.add_mul_div_left _ _ (by omega),
      Nat.div_eq_of_lt hc, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hc]
    simp
  rw [(div _ _ _ hz).1, (div _ _ _ hz).2, (div _ _ _ hx).1, (div _ _ _ hx).2]
  refine ⟨?_, rfl, rfl, ?_, Nat.mod_lt _ hm⟩
  · have h : j*q+x < R*q := by
      calc
        _ < (j+1)*q := by rw [Nat.add_mul, one_mul]; omega
        _ ≤ R*q := Nat.mul_le_mul_right q hj
    calc
      _ < (j*q+x+1)*b := by rw [Nat.add_mul _ 1, one_mul]; omega
      _ ≤ (R*q)*b := Nat.mul_le_mul_right b h
      _ = _ := Nat.mul_assoc _ _ _
  · rw [Nat.mul_comm, Nat.div_add_mod]

#print axioms common
#print axioms readout
#print axioms disjoint_count
#print axioms increment
#print axioms capacity
#print axioms packed
#print axioms weight
#print axioms place
end CommonErrors
