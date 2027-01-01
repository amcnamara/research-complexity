import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! The zero-word restriction, rectangle bound and code for the winner lists.
    The disjoint-pair induction is the count in Kaibel and Weltge, Theorem 1. -/

namespace WinnerLists
open Finset
open scoped Classical
noncomputable section

/-- D lists all disjoint pairs. Hit is the forbidden single intersection. -/
structure Grid where
  X : Type
  D : Finset (X × X)
  Hit : X → X → Prop

def tag {X : Type} (i j : Bool) (p : X × X) :
    (Bool × X) × (Bool × X) := ((i,p.1), (j,p.2))

def join3 {X : Type} (a b c : Finset (X × X)) :
    Finset ((Bool × X) × (Bool × X)) :=
  (a.image (tag false false) ∪ b.image (tag true false)) ∪ c.image (tag false true)

theorem count3 {X : Type} (a b c : Finset (X × X)) :
    (join3 a b c).card = a.card + b.card + c.card := by
  have inj (i j : Bool) : Function.Injective (tag (X := X) i j) := by
    intro p q h
    exact congrArg (fun z => (z.1.2,z.2.2)) h
  have sep (i j u v : Bool) (p q : Finset (X × X)) (ne : (i,j) ≠ (u,v)) :
      Disjoint (p.image (tag i j)) (q.image (tag u v)) := by
    rw [disjoint_left]
    intro x hx hy
    obtain ⟨r, _, rfl⟩ := mem_image.mp hx
    obtain ⟨s, _, eq⟩ := mem_image.mp hy
    exact ne (congrArg (fun z => (z.1.1,z.2.1)) eq.symm)
  unfold join3
  rw [card_union_of_disjoint, card_union_of_disjoint, card_image_of_injective _ (inj _ _),
      card_image_of_injective _ (inj _ _), card_image_of_injective _ (inj _ _)]
  · exact sep _ _ _ _ _ _ (by decide)
  · rw [disjoint_union_left]
    exact ⟨sep _ _ _ _ _ _ (by decide), sep _ _ _ _ _ _ (by decide)⟩

def extend (g : Grid) : Grid where
  X := Bool × g.X
  D := join3 g.D g.D g.D
  Hit x y := if x.1 && y.1 then (x.2, y.2) ∈ g.D else g.Hit x.2 y.2

def cube : ℕ → Grid
  | 0 => ⟨Unit, {((),())}, fun _ _ => False⟩
  | n+1 => extend (cube n)

theorem total (n : ℕ) : (cube n).D.card = 3^n := by
  induction n with
  | zero => exact card_singleton _
  | succ n ih =>
    change (join3 (cube n).D (cube n).D (cube n).D).card = _
    rw [count3, ih, pow_succ]
    omega

def Valid (g : Grid) (S : Finset (g.X × g.X)) : Prop :=
  ∀ p ∈ S, ∀ q ∈ S, ¬ g.Hit p.1 q.2

/-- The inductive inequality for the three projections. -/
theorem compress {X : Type} [DecidableEq X] (A B C : Finset X) (dis : Disjoint B C) :
    A.card + B.card + C.card ≤ (A ∪ B).card + (A ∪ C).card := by
  have sub : (A ∩ B) ∪ (A ∩ C) ⊆ A :=
    union_subset inter_subset_left inter_subset_left
  have hi := card_le_card sub
  rw [card_union_of_disjoint (dis.mono inter_subset_right inter_subset_right)] at hi
  have h1 := card_union_add_card_inter A B
  have h2 := card_union_add_card_inter A C
  omega

theorem reduction (g : Grid) (k : ℕ)
    (prior : ∀ S ⊆ g.D, Valid g S → S.card ≤ k)
    (S : Finset ((Bool × g.X) × (Bool × g.X))) (sub : S ⊆ (extend g).D)
    (ok : Valid (extend g) S) : S.card ≤ k+k := by
  let part := fun i j => g.D.filter (fun p => tag i j p ∈ S)
  let A := part false false
  let B := part true false
  let C := part false true
  have cover : S ⊆ join3 A B C := by
    intro p hp
    obtain hp' := sub hp
    change p ∈ join3 g.D g.D g.D at hp'
    rcases mem_union.mp hp' with hab | hc
    · rcases mem_union.mp hab with ha | hb
      · obtain ⟨x, hx, rfl⟩ := mem_image.mp ha
        exact mem_union_left _ (mem_union_left _
          (mem_image.mpr ⟨x, mem_filter.mpr ⟨hx, hp⟩, rfl⟩))
      · obtain ⟨x, hx, rfl⟩ := mem_image.mp hb
        exact mem_union_left _ (mem_union_right _
          (mem_image.mpr ⟨x, mem_filter.mpr ⟨hx, hp⟩, rfl⟩))
    · obtain ⟨x, hx, rfl⟩ := mem_image.mp hc
      exact mem_union_right _ (mem_image.mpr ⟨x, mem_filter.mpr ⟨hx, hp⟩, rfl⟩)
  have dis : Disjoint B C := by
    rw [disjoint_left]
    intro p hb hc
    exact ok _ (mem_filter.mp hb).2 _ (mem_filter.mp hc).2 (mem_filter.mp hb).1
  have left (p : g.X × g.X) (hp : p ∈ A ∪ B) : ∃ i, tag i false p ∈ S := by
    rcases mem_union.mp hp with h | h
    · exact ⟨false, (mem_filter.mp h).2⟩
    · exact ⟨true, (mem_filter.mp h).2⟩
  have right (p : g.X × g.X) (hp : p ∈ A ∪ C) : ∃ j, tag false j p ∈ S := by
    rcases mem_union.mp hp with h | h
    · exact ⟨false, (mem_filter.mp h).2⟩
    · exact ⟨true, (mem_filter.mp h).2⟩
  have v1 : Valid g (A ∪ B) := by
    intro p hp q hq
    obtain ⟨i, hi⟩ := left p hp
    obtain ⟨j, hj⟩ := left q hq
    cases i <;> exact ok _ hi _ hj
  have v2 : Valid g (A ∪ C) := by
    intro p hp q hq
    obtain ⟨i, hi⟩ := right p hp
    obtain ⟨j, hj⟩ := right q hq
    cases j <;> exact ok _ hi _ hj
  have bound := card_le_card cover
  rw [count3] at bound
  exact (bound.trans (compress A B C dis)).trans (Nat.add_le_add
    (prior _ (union_subset (filter_subset _ _) (filter_subset _ _)) v1)
    (prior _ (union_subset (filter_subset _ _) (filter_subset _ _)) v2))

theorem rectangle (n : ℕ) : ∀ S ⊆ (cube n).D, Valid (cube n) S → S.card ≤ 2^n := by
  induction n with
  | zero =>
    intro S sub _
    exact (card_le_card sub).trans (le_of_eq (total 0))
  | succ n ih =>
    rw [pow_succ, Nat.mul_two]
    exact reduction (cube n) _ ih

/-- A witness for each positive entry. -/
theorem positive {I : Type} [Fintype I] (a b : I → ℝ)
    (na : ∀ i, 0 ≤ a i) (nb : ∀ i, 0 ≤ b i) :
    0 < ∑ i, a i * b i ↔ ∃ i, 0 < a i ∧ 0 < b i := by
  constructor
  · intro h
    by_contra! bad
    apply (not_lt_of_ge (sum_nonpos (s := univ) (f := fun i => a i * b i) ?_)) h
    intro i _
    change a i * b i ≤ 0
    rcases (na i).eq_or_lt with e | p
    · rw [← e, zero_mul]
    · exact mul_nonpos_of_nonneg_of_nonpos (na i) (bad i p)
  · rintro ⟨i, hi, hj⟩
    exact sum_pos' (fun j _ => mul_nonneg (na j) (nb j))
      ⟨i, mem_univ _, mul_pos hi hj⟩

/-- Only count indices zero on this vertex's zero word and positive
    somewhere on the selected words. Unused and repeated rows are allowed. -/
theorem local_width (n : ℕ) {I : Type} [Fintype I]
    (z : I → ℝ) (c F : (cube n).X → I → ℝ)
    (nz : ∀ i, 0 ≤ z i) (nc : ∀ r i, 0 ≤ c r i) (nf : ∀ x i, 0 ≤ F x i)
    (win : ∀ r, ∑ i, c r i * z i = 0)
    (dis : ∀ p ∈ (cube n).D, 0 < ∑ i, c p.1 i * F p.2 i)
    (single : ∀ r x, (cube n).Hit r x → ∑ i, c r i * F x i = 0) :
    3^n ≤ (univ.filter (fun i => z i = 0 ∧ ∃ x, 0 < F x i)).card * 2^n := by
  let active := univ.filter (fun i => z i = 0 ∧ ∃ x, 0 < F x i)
  let rect := fun i => (cube n).D.filter (fun p => 0 < c p.1 i ∧ 0 < F p.2 i)
  have cv : (cube n).D ⊆ active.biUnion rect := by
    intro p hp
    obtain ⟨i, hc, hf⟩ := (positive _ _ (nc _) (nf _)).mp (dis p hp)
    have hzero : z i = 0 := by
      apply le_antisymm _ (nz i)
      by_contra! bad
      have hx := (positive _ _ (nc p.1) nz).mpr ⟨i, hc, bad⟩
      rw [win] at hx
      exact lt_irrefl _ hx
    exact mem_biUnion.mpr ⟨i, mem_filter.mpr ⟨mem_univ _, hzero, p.2, hf⟩,
      mem_filter.mpr ⟨hp, hc, hf⟩⟩
  have bound (i : I) : (rect i).card ≤ 2^n := by
    apply rectangle n _ (filter_subset _ _)
    intro p hp q hq cross
    have hx := (positive _ _ (nc p.1) (nf q.2)).mpr
      ⟨i, (mem_filter.mp hp).2.1, (mem_filter.mp hq).2.2⟩
    rw [single _ _ cross] at hx
    exact lt_irrefl _ hx
  calc
    _ = (cube n).D.card := (total n).symm
    _ ≤ _ := card_le_card cv
    _ ≤ _ := card_biUnion_le
    _ ≤ _ := by
      simpa only [smul_eq_mul] using
        sum_le_card_nsmul active (fun i => (rect i).card) (2^n) (fun i _ => bound i)

/-- Winner lists are the zero sets of the deficit rows. Incomparable lists
    require distinct subsets of the common factor indices. -/
theorem list_count {I R Q : Type} [Fintype I] [Fintype R]
    (a : R → I → ℝ) (b : Q → I → ℝ)
    (na : ∀ r i, 0 ≤ a r i) (nb : ∀ q i, 0 ≤ b q i)
    (sep : ∀ r s : R, r ≠ s → ∃ q, (∑ i, a r i * b q i) = 0 ∧
                                      0 < ∑ i, a s i * b q i) :
    Fintype.card R ≤ 2 ^ Fintype.card I := by
  let code := fun r => univ.filter (fun i => 0 < a r i)
  have inj : Function.Injective code := by
    intro r s eq
    by_contra ne
    obtain ⟨q, hq, hpos⟩ := sep r s ne
    obtain ⟨i, h, hb⟩ := (positive _ _ (na _) (nb _)).mp hpos
    have hi : i ∈ code s := mem_filter.mpr ⟨mem_univ _, h⟩
    rw [← eq] at hi
    have hr := (positive _ _ (na r) (nb q)).mpr ⟨i, (mem_filter.mp hi).2, hb⟩
    rw [hq] at hr
    exact lt_irrefl _ hr
  simpa only [Fintype.card_finset] using Fintype.card_le_of_injective code inj

#print axioms count3
#print axioms total
#print axioms compress
#print axioms reduction
#print axioms rectangle
#print axioms positive
#print axioms local_width
#print axioms list_count

end
end WinnerLists
