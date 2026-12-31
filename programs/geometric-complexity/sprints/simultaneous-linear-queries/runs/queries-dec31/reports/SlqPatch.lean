import SlqLocal
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.Ring

/- An adaptive region has a single set of relevant requests. The SAME
   minimizer both controls all ranks and isolates all short combinations.
   The uncrossing step is INFORMATION's SampleRegion.restrict_min. -/
namespace SlqPatch
open SampleRegion Finset

variable {Q C : Type} [DecidableEq Q] [DecidableEq C]
variable {S : Q → Finset C} {u l H k : ℕ} {R : Finset C} {A : Finset Q}

def Spread (S : Q → Finset C) (u l H : ℕ) : Prop :=
  ∀ B : Finset Q, B.card ≤ H → (u+l)*B.card ≤ (B.biUnion S).card

def Best (S : Q → Finset C) (u H : ℕ) (R : Finset C) (A : Finset Q) : Prop :=
  A.card ≤ H ∧ ∀ B : Finset Q, B.card ≤ H → cost S u R A ≤ cost S u R B

omit [DecidableEq Q] in
theorem margin (h : Spread S u l H) (X : Finset C) {B : Finset Q} (hb : B.card ≤ H) :
    ((l*B.card : ℕ) : ℤ) ≤ cost S u X B := by
  have le : (u+l)*B.card ≤ (cells S X B).card :=
    (h B hb).trans (card_le_card subset_union_right)
  rw [Nat.add_mul] at le
  unfold cost
  rw [← Nat.cast_mul]
  omega

omit [DecidableEq Q] in
theorem select [Fintype Q] (h : Spread S u l H) (hl : 0 < l)
    (room : R.card + l*k ≤ l*H) :
    ∃ A, Best S u H R A ∧ l*A.card ≤ R.card ∧ A.card + k ≤ H := by
  let choices := univ.powerset.filter (fun B : Finset Q => B.card ≤ H)
  have mem (B : Finset Q) : B ∈ choices ↔ B.card ≤ H := by simp [choices]
  obtain ⟨A,ha,good⟩ := exists_min_image choices (cost S u R)
    ⟨∅,(mem _).mpr (by simp)⟩
  have best : Best S u H R A :=
    ⟨(mem _).mp ha,fun B hb => good B ((mem _).mpr hb)⟩
  have le := (margin h R best.1).trans (best.2 ∅ (by simp))
  have b : l*A.card ≤ R.card := by
    simp [cost,cells] at le
    exact_mod_cast le
  refine ⟨A,best,b,Nat.le_of_mul_le_mul_left ?_ hl⟩
  rw [Nat.mul_add]
  exact (Nat.add_le_add_right b _).trans room

/-- The remaining requests have enough distinct coordinates even
    outside the entire neighborhood of A and the chosen region. -/
theorem outside (best : Best S u H R A) {B : Finset Q} (dis : Disjoint A B)
    (room : A.card + B.card ≤ H) :
    u*B.card ≤ (B.biUnion S \ cells S R A).card := by
  have eq : cells S R (A ∪ B) = B.biUnion S ∪ cells S R A := by
    ext i
    simp only [cells,mem_union,mem_biUnion]
    constructor
    · rintro (hr | ⟨x, hx | hx, hi⟩)
      · exact .inr (.inl hr)
      · exact .inr (.inr ⟨x,hx,hi⟩)
      · exact .inl ⟨x,hx,hi⟩
    · rintro (⟨x,hx,hi⟩ | hr | ⟨x,hx,hi⟩)
      · exact .inr ⟨x,.inr hx,hi⟩
      · exact .inl hr
      · exact .inr ⟨x,.inl hx,hi⟩
  have le := best.2 (A ∪ B) (by rwa [card_union_of_disjoint dis])
  unfold cost at le
  rw [eq,card_union_of_disjoint dis,Nat.cast_add,mul_add,← Nat.cast_mul] at le
  have e := card_union_add_card_inter (B.biUnion S) (cells S R A)
  have f := card_sdiff_add_card_inter (B.biUnion S) (cells S R A)
  have v : (u:ℤ)*B.card = ((u*B.card : ℕ) : ℤ) := by simp
  rw [v] at le
  omega

theorem hits (best : Best S u H R A) (room : A.card < H)
    {a : Q} (hit : (S a \ R).card < u) : a ∈ A := by
  by_contra he
  have le := outside best (B := {a}) (by simp [he]) (by simpa using room)
  have sub : ({a} : Finset Q).biUnion S \ cells S R A ⊆ S a \ R := by
    intro i hi
    simp [cells] at hi
    exact mem_sdiff.mpr ⟨hi.1,hi.2.1⟩
  exact (Nat.not_le_of_gt hit) (by simpa using le.trans (card_le_card sub))

/-- All lower cuts agree through the saturation value l*k. This compares
    the minima for every subsample and increasing target cost at once. -/
theorem same (h : Spread S u l H) (best : Best S u H R A)
    (room : A.card + k ≤ H) {X : Finset C} (sub : X ⊆ R)
    (g : Finset Q → ℤ) (mono : Monotone g) (nonneg : ∀ B, 0 ≤ g B)
    {t : ℤ} (cut : t ≤ ((l*k : ℕ) : ℤ)) :
    (∀ B : Finset Q, B ⊆ A → t ≤ cost S u X B + g B) ↔
    (∀ B : Finset Q, B.card ≤ k → t ≤ cost S u X B + g B) := by
  constructor
  · intro hyp B hb
    obtain ⟨J,hj,_,le⟩ := restrict_min S u sub room hb best.2 g mono
    exact (hyp J hj).trans le
  · intro hyp B hb
    by_cases small : B.card ≤ k
    · exact hyp B small
    have le := margin h X ((card_le_card hb).trans best.1)
    have ge : l*k ≤ l*B.card := Nat.mul_le_mul_left _ (by omega)
    have := nonneg B
    omega

#print axioms margin
#print axioms select
#print axioms outside
#print axioms hits
#print axioms same
end SlqPatch
