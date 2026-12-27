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

#print axioms compress
#print axioms draws
#print axioms lift_bound

end TupleGrid
