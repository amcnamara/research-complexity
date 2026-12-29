import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card

/- A prefix fibre consists of the nonempty diagonal pairs with a given
   transcript before the last message from the output owner. -/
namespace Hour05Order
open Finset
open scoped Classical

variable {I A P : Type} [Fintype A]

theorem split (D : Finset I) (colour : I → Bool) (tail : I → Bool → A)
    (room : 2 ≤ Fintype.card A)
    (sep : ∀ i ∈ D, ∀ j ∈ D, i ≠ j → tail i (colour i) ≠ tail j (colour i)) :
    D.card ≤ 2 * (Fintype.card A - 1) := by
  let group (b : Bool) := D.filter (fun x => colour x = b)
  have inj (b : Bool) : Set.InjOn (fun i => tail i b) (group b) := by
    intro i hi j hj eq
    obtain ⟨di,hb⟩ := mem_filter.mp hi
    exact Classical.byContradiction fun ne =>
      sep i di j (mem_filter.mp hj).1 ne (by rw [hb]; exact eq)
  have plain (b : Bool) : (group b).card ≤ Fintype.card A := by
    rw [← card_image_of_injOn (inj b)]
    exact card_le_univ _
  have loss (b : Bool) (live : 0 < (group (!b)).card) : (group b).card + 1 ≤ Fintype.card A := by
    obtain ⟨j,hj⟩ := card_pos.mp live
    let E := (group b).image (fun i => tail i b)
    have missing : tail j b ∉ E := by
      intro h
      obtain ⟨i,hi,eq⟩ := mem_image.mp h
      obtain ⟨di,hb⟩ := mem_filter.mp hi
      obtain ⟨dj,hc⟩ := mem_filter.mp hj
      have ne : i ≠ j := by
        intro eq'
        subst j
        rw [hb] at hc
        cases b <;> contradiction
      exact sep i di j dj ne (by rw [hb]; exact eq)
    have bound := card_le_univ (insert (tail j b) E)
    rw [card_insert_of_not_mem missing] at bound
    have count : E.card = (group b).card := card_image_of_injOn (inj b)
    omega
  have total : (group true).card + (group false).card = D.card := by
    simpa [group] using filter_card_add_filter_neg_card_eq_card (s := D) (p := fun x => colour x = true)
  have t := plain true
  have f := plain false
  have mt := loss true
  have mf := loss false
  simp only [Bool.not_true, Bool.not_false] at mt mf
  omega

theorem capacity [Fintype P] (D : Finset I) (pre : I → P)
    (colour : I → Bool) (tail : I → Bool → A) (room : 2 ≤ Fintype.card A)
    (sep : ∀ i ∈ D, ∀ j ∈ D, pre i = pre j → i ≠ j →
      tail i (colour i) ≠ tail j (colour i)) :
    D.card ≤ Fintype.card P * (2 * (Fintype.card A - 1)) := by
  have maps : D.toSet.MapsTo pre (univ : Finset P).toSet := fun _ _ => mem_univ _
  rw [card_eq_sum_card_fiberwise maps]
  have h (p : P) (_ : p ∈ univ) :
      (D.filter (fun x => pre x = p)).card ≤ 2 * (Fintype.card A - 1) := by
    apply split _ colour tail room
    intro i hi j hj
    obtain ⟨di, pi⟩ := mem_filter.mp hi
    obtain ⟨dj, pj⟩ := mem_filter.mp hj
    exact sep i di j dj (pi.trans pj.symm)
  simpa using Finset.sum_le_sum h

/-- At most one reverse message gives at most two triangular tests per
    sender tree. Only the response of that tree must factor at baseline. -/
theorem tests (D : Finset ℕ) (rev : ℕ → Bool) (diff : ℕ → Bool → Bool)
    (hit : ∀ i ∈ D, diff i (rev i) = true)
    (miss : ∀ i ∈ D, ∀ j ∈ D, i < j → diff j (rev i) = false) :
    D.card ≤ 2 := by
  have inj : Set.InjOn rev D := by
    intro i hi j hj e
    rcases lt_trichotomy i j with h|h|h
    · have bad := miss i hi j hj h
      rw [e, hit j hj] at bad
      contradiction
    · exact h
    · have bad := miss j hj i hi h
      rw [← e, hit i hi] at bad
      contradiction
  rw [← card_image_of_injOn inj]
  exact card_le_univ _

theorem budget {n G a b es er z : ℕ}
    (wires : es + er + 2*n ≤ G + 1)
    (sender : n + 2*z ≤ 2*(a + es))
    (receiver : n ≤ 2*a + 3*b + 2*z + 4*er) :
    11*n ≤ 4*(G+1) + 6*a + 3*b := by omega

#print axioms capacity
#print axioms tests
#print axioms budget
end Hour05Order
