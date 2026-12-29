import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.BigOperators.Ring.Finset

/- The edge set is indexed by source word and flipped position.
The predicates and decoder are arbitrary finite functions. -/
namespace EndpointMenu
open Finset

variable {X I J : Type} [Fintype X] [Fintype I] [Fintype J]

def changed (next : X × I → X) (f : X → Bool) (e : X × I) : ℕ :=
  if f e.1 = f (next e) then 0 else 1

def cost (next : X × I → X) (p : X → J → Bool) : ℕ :=
  ∑ j, ∑ e, changed next (fun x => p x j) e

omit [Fintype X] [Fintype I] in
theorem oneEdge (next : X × I → X) (p : X → J → Bool) (e : X × I)
    (h : p e.1 ≠ p (next e)) :
    1 ≤ ∑ j, changed next (fun x => p x j) e := by
  classical
  obtain ⟨j, hj⟩ := Function.ne_iff.mp h
  have hle := Finset.single_le_sum
    (f := fun j => changed next (fun x => p x j) e)
    (fun _ _ => Nat.zero_le _) (Finset.mem_univ j)
  exact le_trans (by simp [changed, hj]) hle

/-- The whole vector changes on at most the sum of the individual boundaries. -/
theorem collisionCount (next : X × I → X) (p : X → J → Bool)
    [DecidableEq (J → Bool)] :
    Fintype.card X * Fintype.card I ≤
      (univ.filter (fun e : X × I => p e.1 = p (next e))).card + cost next p := by
  classical
  have bound := Finset.sum_le_sum (s := univ) (f := fun _ : X × I => (1 : ℕ))
    (g := fun e => (if p e.1 = p (next e) then 1 else 0) +
      ∑ j, changed next (fun x => p x j) e) (by
        intro e _
        by_cases h : p e.1 = p (next e)
        · simp [h]
        · simpa [h] using oneEdge next p e h)
  rw [sum_add_distrib, sum_boole, sum_comm (s := (univ : Finset (X × I)))] at bound
  simpa only [cost, sum_const, card_univ, Fintype.card_prod, nsmul_eq_mul, mul_one, Nat.cast_id] using bound

theorem collision (next : X × I → X) (p : X → J → Bool) (label : X → Bool)
    (flip : ∀ e, label e.1 ≠ label (next e))
    (small : cost next p < Fintype.card X * Fintype.card I) :
    ∃ e : X × I, label e.1 ≠ label (next e) ∧ p e.1 = p (next e) := by
  classical
  have bound := collisionCount next p
  have pos : 0 < (univ.filter (fun e : X × I => p e.1 = p (next e))).card := by omega
  obtain ⟨e, he⟩ := Finset.card_pos.mp pos
  exact ⟨e, flip e, (Finset.mem_filter.mp he).2⟩

/-- One endpoint must be in error on every uncut edge.
The oriented edge reversal is supplied explicitly. -/
theorem payment (rev : Equiv.Perm (X × I)) (p : X → J → Bool) (label : X → Bool)
    (flip : ∀ e, label e.1 ≠ label (rev e).1) (decode : (J → Bool) → Bool) :
    Fintype.card X * Fintype.card I ≤ cost (fun e => (rev e).1) p +
      2 * ((∑ x, if decode (p x) = label x then 0 else 1) * Fintype.card I) := by
  classical
  let err (x : X) : ℕ := if decode (p x) = label x then 0 else 1
  let next (e : X × I) := (rev e).1
  have h (e : X × I) :
      1 ≤ (∑ j, changed next (fun x => p x j) e) + err e.1 + err (rev e).1 := by
    by_cases hsame : p e.1 = p (next e)
    · have sep := flip e
      have bad : ¬(decode (p e.1) = label e.1 ∧ decode (p (rev e).1) = label (rev e).1) := by
        rintro ⟨hx, hy⟩
        exact sep (hx.symm.trans ((congrArg decode hsame).trans hy))
      simp only [err]
      split <;> split <;> first | omega | tauto
    · have hcut := oneEdge next p e hsame
      omega
  have bound := Finset.sum_le_sum (s := univ) (fun e _ => h e)
  have hh : (∑ e : X × I, err e.1) = (∑ x, err x) * Fintype.card I := by
    rw [Fintype.sum_prod_type, Finset.sum_mul]
    simp [mul_comm]
  rw [sum_add_distrib, sum_add_distrib, sum_comm (s := (univ : Finset (X × I))),
    Equiv.sum_comp rev (fun e => err e.1), hh] at bound
  simp only [sum_const, card_univ, Fintype.card_prod, nsmul_eq_mul, mul_one, Nat.cast_id] at bound
  rw [add_assoc, ← two_mul] at bound
  exact bound

#print axioms oneEdge
#print axioms collisionCount
#print axioms collision
#print axioms payment
end EndpointMenu
