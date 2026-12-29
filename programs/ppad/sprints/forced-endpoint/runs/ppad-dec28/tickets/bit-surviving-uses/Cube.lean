import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Logic.Function.Iterate
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Survivor
open Finset Function
abbrev Word (I : Type) := I → Bool
abbrev Map (I : Type) := Word I → Word I
variable {I : Type}

def supported (f : Word I → Bool) (s : Finset I) :=
  ∀ x y, (∀ i ∈ s, x i = y i) → f x = f y

def binary (F : Map I) :=
  ∀ i, ∃ s : Finset I, s.card ≤ 2 ∧ supported (fun x => F x i) s

def tail (S P : Map I) (x : Word I) := P (S x) = x
def z (I : Type) : Word I := fun _ => false

/-- The only source is zero. Isolates make no requirement. -/
def noOtherSource (S P : Map I) :=
  ∀ x, tail S P x → x ≠ z I → S (P x) = x

theorem exceptional {S P : Map I} (h : noOtherSource S P) (d : Nat) (x : Word I)
    (t : tail S P x) (bad : S (P^[d+1] x) ≠ P^[d] x) :
    ∃ k ≤ d, S^[k] (z I) = x := by
  induction d generalizing x with
  | zero =>
    have eq : x = z I := by
      by_contra ne
      exact bad (h x t ne)
    exact ⟨0, le_rfl, eq.symm⟩
  | succ d ih =>
    by_cases hz : x = z I
    · exact ⟨0, Nat.zero_le _, hz.symm⟩
    have hx := h x t hz
    have prev : tail S P (P x) := by unfold tail; rw [hx]
    have miss : S (P^[d+1] (P x)) ≠ P^[d] (P x) := bad
    obtain ⟨k,le,e⟩ := ih (P x) prev miss
    exact ⟨k+1, Nat.succ_le_succ le, by rw [iterate_succ_apply', e, hx]⟩

variable [DecidableEq I]

theorem composeSmall {F G : Map I} {n : Nat} (bf : binary F)
    (g : ∀ j, ∃ s : Finset I, s.card ≤ n ∧ supported (fun x => G x j) s) (i : I) :
    ∃ s : Finset I, s.card ≤ 2*n ∧ supported (fun x => F (G x) i) s := by
  obtain ⟨s,b,ok⟩ := bf i
  choose r size rs using g
  refine ⟨s.biUnion r,?_,?_⟩
  · exact card_biUnion_le.trans ((Finset.sum_le_sum (s:=s)
      (fun j _ => size j)).trans (by simpa using Nat.mul_le_mul_right n b))
  intro x y eq
  exact ok (G x) (G y) (fun j hj =>
    rs j x y (fun a ha => eq a (mem_biUnion.mpr ⟨j,hj,ha⟩)))

theorem powers {P : Map I} (bp : binary P) (d : Nat) :
    ∀ i, ∃ s : Finset I, s.card ≤ 2^d ∧ supported (fun x => P^[d] x i) s := by
  induction d with
  | zero =>
    intro i
    exact ⟨{i},by simp,fun x y h => h i (mem_singleton_self _)⟩
  | succ d ih =>
    intro i
    rw [pow_succ', iterate_succ']
    exact composeSmall bp ih i

theorem supportBad {S P : Map I} (bs : binary S) (bp : binary P)
    (d : Nat) (v : Word I) (bad : S (P^[d+1] v) ≠ P^[d] v) :
    ∃ s : Finset I, s.card ≤ 2^(d+2)+2^d ∧
      ∀ x : Word I, (∀ i ∈ s, x i = v i) → S (P^[d+1] x) ≠ P^[d] x := by
  obtain ⟨i,ne⟩ : ∃ i, S (P^[d+1] v) i ≠ P^[d] v i := by
    by_contra no
    exact bad (funext (fun i => by by_contra h; exact no ⟨i,h⟩))
  obtain ⟨a,ha,fa⟩ := composeSmall bs (powers bp (d+1)) i
  obtain ⟨b,hb,fb⟩ := powers bp d i
  refine ⟨a ∪ b, (card_union_le _ _).trans (Nat.add_le_add ?_ hb),?_⟩
  · simpa only [pow_succ' (2:Nat) (d+1)] using ha
  intro x h eq
  have left := fa x v (fun j hj => h j (mem_union_left _ hj))
  have right := fb x v (fun j hj => h j (mem_union_right _ hj))
  exact ne (left.symm.trans ((congrFun eq i).trans right))

variable {C : Type} [DecidableEq C] [Fintype C]

/-- A disjoint block may contain any nonempty set of positions. -/
def flip (v : Word I) (tag : I → Option C) (s : Finset C) : Word I :=
  fun i => if tag i ∈ s.image some then !(v i) else v i

omit [DecidableEq I] [Fintype C] in
theorem flipInj (v : Word I) (tag : I → Option C)
    (rep : ∀ c, ∃ i, tag i = some c) :
    Injective (flip v tag) := by
  intro s t e
  ext c
  obtain ⟨i,hi⟩ := rep c
  have h := congrFun e i
  by_cases a : c ∈ s <;> by_cases b : c ∈ t <;>
    simp [flip,hi,a,b] at h ⊢

/-- After removing the blocks meeting a small failed comparison, all
    remaining subcollections give *distinct* early tails. -/
theorem cube {S P : Map I} (bs : binary S) (bp : binary P)
    (sole : noOtherSource S P) (d : Nat)
    (v : Word I) (bad : S (P^[d+1] v) ≠ P^[d] v)
    (tag : I → Option C) (rep : ∀ c, ∃ i, tag i = some c)
    (all : ∀ s, tail S P (flip v tag s)) :
    2^(Fintype.card C - (2^(d+2)+2^d)) ≤ d+1 := by
  classical
  obtain ⟨a,ha,miss⟩ := supportBad bs bp d v bad
  let hit := univ.filter (fun c : C => some c ∈ a.image tag)
  let rem := univ \ hit
  have small : hit.card ≤ a.card := by
    have sub : hit.image some ⊆ a.image tag := by
      intro x hx
      obtain ⟨c,hc,rfl⟩ := mem_image.mp hx
      exact (mem_filter.mp hc).2
    have h := (card_le_card sub).trans card_image_le
    rwa [card_image_of_injective _ (Option.some_injective C)] at h
  have size : Fintype.card C - (2^(d+2)+2^d) ≤ rem.card := by
    apply le_trans _ (show (univ : Finset C).card - hit.card ≤ rem.card from le_card_sdiff _ _)
    rw [card_univ]
    exact Nat.sub_le_sub_left (small.trans ha) _
  let start := (range (d+1)).image (fun k => S^[k] (z I))
  have incl : rem.powerset.image (flip v tag) ⊆ start := by
    intro x hx
    obtain ⟨s,hs,rfl⟩ := mem_image.mp hx
    have bad' := miss (flip v tag s) (by
      intro i hi
      have absent : tag i ∉ s.image some := by
        intro e
        obtain ⟨c,hc,he⟩ := mem_image.mp e
        have m : c ∈ hit := mem_filter.mpr ⟨mem_univ _,he.symm ▸ mem_image_of_mem tag hi⟩
        exact (mem_sdiff.mp (mem_powerset.mp hs hc)).2 m
      simp [flip,absent])
    obtain ⟨k,hk,eq⟩ := exceptional sole d _ (all s) bad'
    exact mem_image.mpr ⟨k,mem_range.mpr (by omega),eq⟩
  have count := (card_le_card incl).trans (card_image_le (s:=range (d+1)))
  rw [card_image_of_injective _ (flipInj v tag rep),card_powerset,card_range] at count
  exact (Nat.pow_le_pow_right (by decide : 0 < 2) size).trans count

#print axioms exceptional
#print axioms supportBad
#print axioms cube
end Survivor
