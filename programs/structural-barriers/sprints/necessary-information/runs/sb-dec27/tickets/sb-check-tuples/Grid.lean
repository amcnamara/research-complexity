import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! From ambient density to density on independently sampled columns.
J is the column type, S the slot type, B the values in a column and
D the auxiliary draws. The grid retains all repeated values. -/

noncomputable section
namespace TupleGrid
open Finset
open scoped Classical

variable {J S B D : Type} [Fintype J] [Fintype S] [Fintype B] [Fintype D]

abbrev Grid (J S B : Type) := J × S → B

def row (x : Grid J S B) (v : J → S) (j : J) := x (j, v j)

def successful (E : Finset (J → B)) (x : Grid J S B) : Finset (J → S) :=
  univ.filter fun v => row x v ∈ E

def unused (a : D → J → S) : Finset (J × S) :=
  univ.filter fun c => ¬ ∃ d, a d c.1 = c.2

def grids (E : Finset (J → B)) (a : D → J → S) : Finset (Grid J S B) :=
  univ.filter fun x => ∀ d, row x (a d) ∈ E

/-- Record the successful vectors and all entries in slots not visited.
No independence of different columns of the success test is assumed. -/
theorem compress (E : Finset (J → B)) (a : D → J → S) :
    (grids E a).card ≤ E.card ^ Fintype.card D * Fintype.card B ^ (unused a).card := by
  have ok (x : ↥(grids E a)) (d : D) : row x.val (a d) ∈ E :=
    (mem_filter.mp x.property).2 d
  let encode (x : ↥(grids E a)) : (D → ↥E) × (↥(unused a) → B) :=
    (fun d => ⟨row x.val (a d), ok x d⟩, fun c => x.val c.val)
  have inj : Function.Injective encode := by
    intro x y eq
    apply Subtype.ext
    funext c
    obtain ⟨j,s⟩ := c
    by_cases hit : ∃ d, a d j = s
    · obtain ⟨d, rfl⟩ := hit
      exact congrFun (congrArg Subtype.val (congrFun (congrArg Prod.fst eq) d)) j
    · have no : (j,s) ∈ unused a := mem_filter.mpr ⟨mem_univ _, hit⟩
      exact congrFun (congrArg Prod.snd eq) ⟨(j,s), no⟩
  simpa only [Fintype.card_prod, Fintype.card_fun, Fintype.card_coe] using
    Fintype.card_le_of_injective encode inj

/-- For a fixed grid the successful draws form a full power. -/
theorem draws (E : Finset (J → B)) (x : Grid J S B) :
    (univ.filter fun a : D → J → S => x ∈ grids E a).card =
    (successful E x).card ^ Fintype.card D := by
  let T := univ.filter fun a : D → J → S => x ∈ grids E a
  have ok (a : ↥T) (d : D) : a.val d ∈ successful E x := by
    have h := (mem_filter.mp (mem_filter.mp a.property).2).2 d
    exact mem_filter.mpr ⟨mem_univ _, h⟩
  have back (f : D → ↥(successful E x)) : (fun d => (f d).val) ∈ T := by
    refine mem_filter.mpr ⟨mem_univ _, mem_filter.mpr ⟨mem_univ _, fun d => ?_⟩⟩
    exact (mem_filter.mp (f d).property).2
  let e : ↥T ≃ (D → ↥(successful E x)) :=
    ⟨fun a d => ⟨a.val d, ok a d⟩, fun f => ⟨_, back f⟩, fun _ => rfl, fun _ => rfl⟩
  simpa only [Fintype.card_coe, Fintype.card_fun, T] using Fintype.card_congr e

/-- Exceptional patterns may be chosen arbitrarily. In the application
they are exactly the draws with too many repetitions in their slots. -/
theorem lift_bound [Nonempty B] (E : Finset (J → B)) (k u : ℕ)
    (bad : Finset (D → J → S)) (budget : ∀ a, a ∉ bad → (unused a).card ≤ u) :
    (univ.filter fun x : Grid J S B => k ≤ (successful E x).card).card *
      (k ^ Fintype.card D - bad.card) ≤
    Fintype.card (J → S) ^ Fintype.card D *
      (E.card ^ Fintype.card D * Fintype.card B ^ u) := by
  let G := univ.filter fun x : Grid J S B => k ≤ (successful E x).card
  let A := (univ : Finset (D → J → S)) \ bad
  let c := k ^ Fintype.card D - bad.card
  let m := E.card ^ Fintype.card D * Fintype.card B ^ u
  have many (x : Grid J S B) (ok : x ∈ G) : c ≤ ∑ a ∈ A, if x ∈ grids E a then 1 else 0 := by
    rw [← card_filter]
    let T := univ.filter fun a : D → J → S => x ∈ grids E a
    have h : k ^ Fintype.card D ≤ T.card := by
      unfold T
      rw [draws]
      exact Nat.pow_le_pow_left (mem_filter.mp ok).2 _
    refine le_trans (Nat.sub_le_sub_right h bad.card) ((le_card_sdiff bad T).trans ?_)
    refine card_le_card fun a ha => ?_
    obtain ⟨ha, hb⟩ := mem_sdiff.mp ha
    exact mem_filter.mpr ⟨mem_sdiff.mpr ⟨mem_univ _, hb⟩, (mem_filter.mp ha).2⟩
  have few (a : D → J → S) (ok : a ∈ A) :
      (∑ x ∈ G, if x ∈ grids E a then 1 else 0) ≤ m := by
    rw [← card_filter]
    have h := card_le_card (show G.filter (fun x => x ∈ grids E a) ⊆ grids E a from
      fun _ hx => (mem_filter.mp hx).2)
    refine h.trans ((compress E a).trans ?_)
    exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_right Fintype.card_pos
      (budget a (mem_sdiff.mp ok).2))
  have count := sum_le_sum many
  rw [sum_const, nsmul_eq_mul, sum_comm] at count
  have cap := sum_le_sum few
  rw [sum_const, nsmul_eq_mul] at cap
  have hA : A.card ≤ Fintype.card (J → S) ^ Fintype.card D := by
    rw [← Fintype.card_fun]
    exact card_le_univ A
  exact count.trans (cap.trans (Nat.mul_le_mul_right m hA))


section Patterns

variable [LinearOrder D]

def repeats (a : D → J → S) : Finset (D × J) :=
  univ.filter fun c => ∃ d, d < c.1 ∧ a d c.2 = a c.1 c.2

omit [Fintype S] in
theorem first (a : D → J → S) (d : D) (j : J) : ∃ k, (k,j) ∉ repeats a ∧ a k j = a d j := by
  let T := univ.filter fun k => a k j = a d j
  have hT : T.Nonempty := ⟨d, mem_filter.mpr ⟨mem_univ _, rfl⟩⟩
  let k := T.min' hT
  have eq := (mem_filter.mp (min'_mem T hT)).2
  refine ⟨k, ?_, eq⟩
  intro r
  obtain ⟨l, lt, e⟩ := (mem_filter.mp r).2
  exact (not_le.mpr lt) (min'_le T _ (mem_filter.mpr ⟨mem_univ _, e.trans eq⟩))

/-- Map first uses bijectively to the visited slot cells. -/
theorem occupied (a : D → J → S) :
    (unused a).card + Fintype.card D * Fintype.card J =
      Fintype.card J * Fintype.card S + (repeats a).card := by
  let f : D × J → J × S := fun c => (c.2, a c.1 c.2)
  have h : (repeats a)ᶜ.image f = (unused a)ᶜ := by
    ext c
    obtain ⟨j,s⟩ := c
    simp only [mem_image, mem_compl, unused, mem_filter, mem_univ, true_and, not_not]
    constructor
    · rintro ⟨⟨d,l⟩, _, e⟩
      obtain ⟨rfl,rfl⟩ := Prod.mk.inj e
      exact ⟨d,rfl⟩
    · rintro ⟨d,rfl⟩
      obtain ⟨k,hk,e⟩ := first a d j
      exact ⟨(k,j), hk, Prod.ext rfl e⟩
  have inj : Set.InjOn f ↑(repeats a)ᶜ := by
    rintro ⟨d,j⟩ hd ⟨e,k⟩ he eq
    obtain ⟨rfl, same⟩ := Prod.mk.inj eq
    rcases lt_trichotomy d e with lt|rfl|gt
    · exact False.elim ((mem_compl.mp he)
        (mem_filter.mpr ⟨mem_univ _, d, lt, same⟩))
    · rfl
    · exact False.elim ((mem_compl.mp hd)
        (mem_filter.mpr ⟨mem_univ _, e, gt, same.symm⟩))
  have cards := card_image_of_injOn inj
  rw [h] at cards
  have u := card_add_card_compl (unused a)
  have r := card_add_card_compl (repeats a)
  rw [Fintype.card_prod] at u r
  omega

/-- Specify repeated positions by references to first uses, and
transmit every other symbol literally. -/
theorem fixed_repeats (U : Finset (D × J)) :
    (univ.filter fun a : D → J → S => U ⊆ repeats a).card ≤
      Fintype.card D ^ U.card * Fintype.card S ^ Uᶜ.card := by
  let T := univ.filter fun a : D → J → S => U ⊆ repeats a
  have witness (a : ↥T) (p : ↥U) :
      ∃ k, (k,p.val.2) ∉ U ∧ a.val k p.val.2 = a.val p.val.1 p.val.2 := by
    obtain ⟨k,hk,e⟩ := first a.val p.val.1 p.val.2
    exact ⟨k,fun h => hk ((mem_filter.mp a.property).2 h),e⟩
  choose ref ok same using witness
  let encode (a : ↥T) : (↥U → D) × (↥(Uᶜ) → S) :=
    (ref a, fun p => a.val p.val.1 p.val.2)
  have inj : Function.Injective encode := by
    intro x y eq
    have plain (d : D) (j : J) (h : (d,j) ∉ U) : x.val d j = y.val d j :=
      congrFun (congrArg Prod.snd eq) ⟨(d,j), mem_compl.mpr h⟩
    apply Subtype.ext
    funext d j
    by_cases h : (d,j) ∈ U
    · let p : ↥U := ⟨(d,j), h⟩
      have e : ref x p = ref y p := congrFun (congrArg Prod.fst eq) p
      have z := plain _ j (ok x p)
      have hy := same y p
      rw [← e] at hy
      exact (same x p).symm.trans (z.trans hy)
    · exact plain d j h
  simpa only [Fintype.card_prod, Fintype.card_fun, Fintype.card_coe, T] using
    Fintype.card_le_of_injective encode inj

theorem collision_count (r : ℕ) :
    (univ.filter fun a : D → J → S => r ≤ (repeats a).card).card ≤
      (Fintype.card D * Fintype.card J).choose r *
        (Fintype.card D ^ r * Fintype.card S ^ (Fintype.card D * Fintype.card J - r)) := by
  let index := powersetCard r (univ : Finset (D × J))
  let T (U : Finset (D × J)) := univ.filter fun a : D → J → S => U ⊆ repeats a
  have sub : (univ.filter fun a : D → J → S => r ≤ (repeats a).card) ⊆
      index.biUnion T := by
    intro a ha
    obtain ⟨U,hU,e⟩ := exists_subset_card_eq (mem_filter.mp ha).2
    exact mem_biUnion.mpr ⟨U,mem_powersetCard.mpr ⟨subset_univ U,e⟩,
      mem_filter.mpr ⟨mem_univ _,hU⟩⟩
  have cap (U : Finset (D × J)) (h : U ∈ index) :
      (T U).card ≤ Fintype.card D ^ r *
        Fintype.card S ^ (Fintype.card D * Fintype.card J - r) := by
    simpa only [T,card_compl,Fintype.card_prod,(mem_powersetCard.mp h).2] using
      fixed_repeats (S := S) U
  have w := sum_le_sum cap
  rw [sum_const, nsmul_eq_mul] at w
  unfold index at w
  rw [card_powersetCard,card_univ,Fintype.card_prod] at w
  exact (card_le_card sub).trans (card_biUnion_le.trans w)

end Patterns

#print axioms compress
#print axioms draws
#print axioms lift_bound

#print axioms occupied
#print axioms fixed_repeats
#print axioms collision_count

end TupleGrid
