import Mathlib.Data.Finset.Prod
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Tauto

/-! Product recovery on sparse promises. All charges are per physical test. -/
namespace PairTrim
open Finset

variable {X Y : Type} [DecidableEq X] [DecidableEq Y]

abbrev Box (X Y : Type) := Finset X × Finset Y

def Hits (S : Finset (X × Y)) (A : Finset X) (B : Finset Y) := S ∩ (A ×ˢ B)

def EmptyOn (A : Finset X) (B : Finset Y) (R : Box X Y) : Prop :=
  ∀ x ∈ A, ∀ y ∈ B, x ∈ R.1 → y ∈ R.2 → False

def Dense (P : Finset (X × Y)) (b k : ℕ) : Prop :=
  ∀ U V, k ≤ U.card → k ≤ V.card → b * min U.card V.card ≤ (Hits P U V).card

/-- Remove one side. The charged points are erased edges, disjoint from all future
charges, since the current violation disappears on the new live product. -/
theorem one {P E : Finset (X × Y)} {b k : ℕ} (dense : Dense P b k)
    (R : Box X Y) (hole : Hits P R.1 R.2 ⊆ E) (A : Finset X) (B : Finset Y) :
    ∃ A' ⊆ A, ∃ B' ⊆ B, EmptyOn A' B' R ∧
      b*(A.card+B.card) + (Hits E A' B').card ≤
        b*(A'.card+B'.card) + b*k + (Hits E A B).card := by
  let U := A ∩ R.1
  let V := B ∩ R.2
  have charge : b * min U.card V.card ≤ b*k + (Hits P U V).card := by
    by_cases h : k ≤ min U.card V.card
    · exact (dense U V (le_min_iff.mp h).1 (le_min_iff.mp h).2).trans (Nat.le_add_left _ _)
    · exact (Nat.mul_le_mul_left b (le_of_not_ge h)).trans (Nat.le_add_right _ _)
  have part : Hits P U V ⊆ Hits E A B := by
    rintro ⟨x,y⟩ h
    simp only [Hits, U, V, mem_inter, mem_product] at h
    exact mem_inter.mpr ⟨hole (mem_inter.mpr ⟨h.1,mem_product.mpr ⟨h.2.1.2,h.2.2.2⟩⟩),
      mem_product.mpr ⟨h.2.1.1,h.2.2.1⟩⟩
  have step (A' : Finset X) (B' : Finset Y) (ha : A' ⊆ A) (hb : B' ⊆ B)
      (empty : EmptyOn A' B' R)
      (cost : A.card+B.card = A'.card+B'.card + min U.card V.card) :
      b*(A.card+B.card) + (Hits E A' B').card ≤
        b*(A'.card+B'.card) + b*k + (Hits E A B).card := by
    have rest : Hits E A' B' ⊆ Hits E A B := by
      rintro ⟨x,y⟩ h
      simp only [Hits, mem_inter, mem_product] at h ⊢
      exact ⟨h.1,ha h.2.1,hb h.2.2⟩
    have dis : Disjoint (Hits P U V) (Hits E A' B') := by
      apply disjoint_left.mpr
      rintro ⟨x,y⟩ hx hy
      simp only [Hits, U, V, mem_inter, mem_product] at hx hy
      exact empty x hy.2.1 y hy.2.2 hx.2.1.2 hx.2.2.2
    have both := card_le_card (union_subset part rest)
    rw [card_union_of_disjoint dis] at both
    rw [cost, Nat.mul_add]
    omega
  rcases le_total U.card V.card with h | h
  · have empty : EmptyOn (A \ U) B R := by
      intro x hx _ _ hr _
      exact (mem_sdiff.mp hx).2 (mem_inter.mpr ⟨(mem_sdiff.mp hx).1,hr⟩)
    refine ⟨_,sdiff_subset,_,Subset.rfl,empty,step _ _ sdiff_subset Subset.rfl empty ?_⟩
    rw [min_eq_left h,card_sdiff (show U ⊆ A from inter_subset_left)]
    have := card_le_card (show U ⊆ A from inter_subset_left)
    omega
  · have empty : EmptyOn A (B \ V) R := by
      intro _ _ y hy _ hr
      exact (mem_sdiff.mp hy).2 (mem_inter.mpr ⟨(mem_sdiff.mp hy).1,hr⟩)
    refine ⟨_,Subset.rfl,_,sdiff_subset,empty,step _ _ Subset.rfl sdiff_subset empty ?_⟩
    rw [min_eq_right h,card_sdiff (show V ⊆ B from inter_subset_left)]
    have := card_le_card (show V ⊆ B from inter_subset_left)
    omega

/-- A single product for the whole list, including tests at shared vertices. -/
theorem trim {P E : Finset (X × Y)} {b k : ℕ} (dense : Dense P b k)
    (L : List (Box X Y)) (holes : ∀ R ∈ L, Hits P R.1 R.2 ⊆ E)
    (A : Finset X) (B : Finset Y) :
    ∃ A' ⊆ A, ∃ B' ⊆ B, (∀ R ∈ L, EmptyOn A' B' R) ∧
      b*(A.card+B.card) ≤ b*(A'.card+B'.card) + L.length*(b*k) + (Hits E A B).card := by
  induction L generalizing A B with
  | nil =>
    refine ⟨A,Subset.rfl,B,Subset.rfl,?_,?_⟩ <;> simp
  | cons R L ih =>
    obtain ⟨A₁,ha,B₁,hb,clear,cost⟩ := one dense R (holes R (by simp)) A B
    obtain ⟨A₂,hx,B₂,hy,done,bound⟩ :=
      ih (fun T h => holes T (List.mem_cons_of_mem _ h)) A₁ B₁
    refine ⟨_,hx.trans ha,_,hy.trans hb,?_,?_⟩
    · intro T ht
      rcases List.mem_cons.mp ht with rfl | h
      · exact fun x h₁ y h₂ => clear x (hx h₁) y (hy h₂)
      · exact done T h
    · rw [List.length_cons, Nat.succ_mul]
      omega


def At (R : Box X Y) (x : X) (y : Y) := x ∈ R.1 ∧ y ∈ R.2

/-- Each entry refers to one physical vertex. At a terminal, bad is the list
of rectangles witnessing invalidity of its particular answer. -/
inductive Test (X Y : Type)
  | fork (r left right : Box X Y)
  | sink (r : Box X Y) (bad : List (Box X Y))

def Valid (t : Test X Y) (x : X) (y : Y) : Prop :=
  match t with
  | .fork r u v => At r x y → At u x y ∨ At v x y
  | .sink r bad => At r x y → ∀ z ∈ bad, ¬At z x y

def blocks (t : Test X Y) : List (Box X Y) :=
  match t with
  | .fork r u v =>
      [((r.1 \ u.1) \ v.1, r.2), (r.1 \ u.1, r.2 \ v.2),
       (r.1 \ v.1, r.2 \ u.2), (r.1, (r.2 \ u.2) \ v.2)]
  | .sink r bad => bad.map (fun z => (r.1 ∩ z.1, r.2 ∩ z.2))

lemma failure (t : Test X Y) (x : X) (y : Y) :
    ¬Valid t x y ↔ ∃ z ∈ blocks t, At z x y := by
  classical
  cases t with
  | fork r u v =>
    simp [Valid, blocks, At, mem_sdiff]
    tauto
  | sink r bad =>
    simp only [Valid, blocks, List.mem_map, not_forall, not_not, Classical.not_imp]
    constructor
    · rintro ⟨⟨hx,hy⟩,z,hz,h⟩
      exact ⟨_,⟨z,hz,rfl⟩,mem_inter.mpr ⟨hx,h.1⟩,mem_inter.mpr ⟨hy,h.2⟩⟩
    · rintro ⟨_,⟨z,hz,rfl⟩,hx,hy⟩
      exact ⟨⟨(mem_inter.mp hx).1,(mem_inter.mp hy).1⟩,z,hz,
        (mem_inter.mp hx).2,(mem_inter.mp hy).2⟩

theorem recover {P E : Finset (X × Y)} {b k w : ℕ} (dense : Dense P b k)
    (G : List (Test X Y)) (width : ∀ v ∈ G, (blocks v).length ≤ w)
    (ok : ∀ x y, (x,y) ∈ P \ E → ∀ v ∈ G, Valid v x y)
    (A : Finset X) (B : Finset Y) :
    ∃ A' ⊆ A, ∃ B' ⊆ B, (∀ x ∈ A', ∀ y ∈ B', ∀ v ∈ G, Valid v x y) ∧
      b*(A.card+B.card) ≤ b*(A'.card+B'.card) + (G.length*w)*(b*k) + E.card := by
  classical
  have length : (G.flatMap blocks).length ≤ G.length*w := by
    clear ok
    induction G with
    | nil => simp
    | cons a L ih =>
      rw [List.flatMap_cons, List.length_append, List.length_cons, Nat.succ_mul, Nat.add_comm]
      exact Nat.add_le_add (ih fun v hv => width v (List.mem_cons_of_mem _ hv))
        (width _ List.mem_cons_self)
  have holes : ∀ R ∈ G.flatMap blocks, Hits P R.1 R.2 ⊆ E := by
    intro R h
    obtain ⟨v,hv,hr⟩ := List.mem_flatMap.mp h
    rintro ⟨x,y⟩ hxy
    by_contra ne
    obtain ⟨hp,atR⟩ := mem_inter.mp hxy
    exact (failure v x y).mpr ⟨R,hr,mem_product.mp atR⟩ (ok x y (mem_sdiff.mpr ⟨hp,ne⟩) v hv)
  obtain ⟨A',ha,B',hb,clear,cost⟩ := trim dense _ holes A B
  refine ⟨_,ha,_,hb,?_,?_⟩
  · intro x hx y hy v hv
    by_contra fail
    obtain ⟨R,hr,h⟩ := (failure v x y).mp fail
    exact clear R (List.mem_flatMap.mpr ⟨v,hv,hr⟩) x hx y hy h.1 h.2
  · exact cost.trans (Nat.add_le_add (Nat.add_le_add_left
      (Nat.mul_le_mul_right (b*k) length) _) (card_le_card inter_subset_left))

#print axioms trim
#print axioms recover
end PairTrim
