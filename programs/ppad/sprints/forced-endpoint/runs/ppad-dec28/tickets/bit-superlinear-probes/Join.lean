import Mathlib.Logic.Function.Iterate

namespace MixedClock
open Function
variable {I : Type}

def Cyclic (p : I → I) := ∀ i j, ∃ n : ℕ, p^[n] i = j

def ExceptAt (p : I → I) (a : I) (y : I → Bool) :=
  ∀ i, i ≠ a → y i = true → y (p i) = true

/-- Propagate along a cycle up to the first possible break. -/
theorem toBreak {p : I → I} (cy : Cyclic p) {a : I} {y : I → Bool}
    (hy : ExceptAt p a y) {i : I} (one : y i = true) : y a = true := by
  by_contra h
  obtain ⟨n, eq⟩ := cy i a
  have ok : y (p^[n] i) = true := by
    clear eq
    induction n with
    | zero => exact one
    | succ n ih =>
      rw [iterate_succ_apply']
      exact hy _ (fun e => h (e ▸ ih)) ih
  exact h (eq ▸ ok)

/-- A one just beyond the break forces the entire cycle. -/
theorem fromBreak {p : I → I} (cy : Cyclic p) {a : I} {y : I → Bool}
    (hy : ExceptAt p a y) (one : y (p a) = true) (j : I) : y j = true := by
  obtain ⟨n,rfl⟩ := cy (p a) j
  induction n with
  | zero => exact one
  | succ n ih =>
    rw [iterate_succ_apply']
    by_cases e : p^[n] (p a) = a
    · rw [e]
      exact one
    · exact hy _ e ih

/-- After substituting the predecessor copies, the two successor
    records at a,b read across the cycles. A zero in the second cycle
    forces both complete head vectors to zero. -/
theorem joined {p : I → I} (cy : Cyclic p) {a b : I} {y z : I → Bool}
    (hy : ExceptAt p a y) (hz : ExceptAt p b z)
    (ab : y a = true → z (p b) = true) (ba : z b = true → y (p a) = true)
    (c : I) (off : z c = false) (j : I) : y j = false ∧ z j = false := by
  have block : ∀ i, y i = true → False := by
    intro i hi
    have bad := fromBreak cy hz (ab (toBreak cy hy hi)) c
    rw [off] at bad
    contradiction
  constructor
  · cases e : y j with
    | true => exact (block j e).elim
    | false => rfl
  · cases e : z j with
    | true => exact (block _ (ba (toBreak cy hz e))).elim
    | false => rfl

#print axioms toBreak
#print axioms fromBreak
#print axioms joined
end MixedClock
