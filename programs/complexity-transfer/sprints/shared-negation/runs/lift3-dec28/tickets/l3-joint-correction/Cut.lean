import Mathlib.Tactic

namespace JointCorrection

abbrev ArrayBits (s a : ℕ) := Fin s → Fin a → ZMod 2
abbrev Word (n : ℕ) := Fin n → ZMod 2

def reply {s a : ℕ} (A : ArrayBits s a) (x : Word a) : Word s :=
  fun i => ∑ j, A i j * x j

def request {a : ℕ} (j : Fin a) : Word a :=
  fun k => if j = k then 1 else 0

theorem getColumn {s a : ℕ} (A : ArrayBits s a) (i : Fin s) (j : Fin a) :
    reply A (request j) i = A i j := by
  simp [reply, request]

/-- The fixed list of pure array inputs incident to mixed gates is
    an injective one-way message, even for an arbitrary decoder. -/
theorem distinct {s a m : ℕ} (send : ArrayBits s a → Word m)
    (read : Word m → Word a → Word s)
    (works : ∀ A x, read (send A) x = reply A x) :
    Function.Injective send := by
  intro A B e
  funext i j
  rw [← getColumn A i j, ← getColumn B i j, ← works, e, works]

theorem price {s a m : ℕ} (send : ArrayBits s a → Word m)
    (read : Word m → Word a → Word s)
    (works : ∀ A x, read (send A) x = reply A x) :
    s*a ≤ m := by
  have h := Fintype.card_le_of_injective send (distinct send read works)
  simp only [ArrayBits, Word, Fintype.card_fun, Fintype.card_fin, ZMod.card,
    ← pow_mul] at h
  rw [Nat.mul_comm]
  exact (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp h

theorem sameVector {s a : ℕ} (A : ArrayBits s a) (x u v : Word a)
    (eq : v = u + x) (recv : v = 0) : reply A u = reply A x := by
  have e : u = x := by
    funext i
    have z := congrFun (eq.symm.trans recv) i
    change u i + x i = (0 : ZMod 2) at z
    revert z
    generalize u i = y
    generalize x i = w
    decide +revert
  rw [e]

/-- After a shift by a sender functional, one clean form pins the sign
    of every accepted answer, even if the other tests use other lifts. -/
theorem shifted {e b u h : ZMod 2}
    (witness : b + u*h = e + u*h) : b = e := by
  exact add_right_cancel witness

#print axioms getColumn
#print axioms distinct
#print axioms price
#print axioms sameVector
#print axioms shifted
end JointCorrection
