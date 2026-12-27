import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.Ring

/-!
Two endpoint tables and one uniquely assigned edge.
Coordinates of the vectors are single-cell changes from a fixed column.
No linearity of the column map or locality of the row map is assumed.
-/
namespace EdgeAlphabet

abbrev Bit := ZMod 2
abbrev Triple (A : Type) := A × A × A
abbrev Response (A : Type) := Triple (A → Bit)

-- The two data bits specify a legal triple. At the chosen edge the
-- other endpoint uses the original bit, so disagreement detects the defect.
theorem redirect (a b c charge : Bit) :
    (a + b + (charge + a + b) = charge) ∧
    ((charge + a + b) + c = (a + b + c) + charge) := by
  revert a b c charge
  decide

private theorem cubic (a b c d e f : Bit) :
    (a + d) * (b + e) * (c + f) =
    ((a * b) * (c + f) + (b * c) * (a + d) + (c * a) * (b + e)) +
    ((d * e) * (c + f) + (e * f) * (a + d) + (f * d) * (b + e)) := by
  revert a b c d e f
  decide

variable {A I : Type} [DecidableEq A]

def unitBit (i j : A) : Bit := if i = j then 1 else 0

-- With only one possible edge at a planted vertex, flipping a cell
-- leaves that edge in disagreement exactly when the cell was not read.
theorem change (a b c d : Bit) (i j : A) (base : a + b = 1)
    (flip : c + d = if i = j then 0 else 1) :
    (a + c) + (b + d) = unitBit i j := by
  rw [show a + c + (b + d) = (a + b) + (c + d) by ring, base, flip]
  unfold unitBit
  split <;> decide

def term (u : Response A) (t w : Triple A) : Bit :=
  (u.1 w.1 * u.2.1 w.2.1) * unitBit t.2.2 w.2.2 +
  (u.2.1 w.2.1 * u.2.2 w.2.2) * unitBit t.1 w.1 +
  (u.2.2 w.2.2 * u.1 w.1) * unitBit t.2.1 w.2.1

variable [Fintype A]

-- Three length-|A| sums per table entry. Use an arbitrary test tensor z.
def pack (U : I → Response A) (z : Triple A → Bit) (i : I) : Response A :=
  (fun x => ∑ w, z w * ((U i).2.1 w.2.1 * (U i).2.2 w.2.2 * unitBit x w.1),
   fun y => ∑ w, z w * ((U i).2.2 w.2.2 * (U i).1 w.1 * unitBit y w.2.1),
   fun k => ∑ w, z w * ((U i).1 w.1 * (U i).2.1 w.2.1 * unitBit k w.2.2))

def read (u : Response A) (t : Triple A) := u.2.2 t.2.2 + u.1 t.1 + u.2.1 t.2.1

private theorem read_pack (U : I → Response A) (z : Triple A → Bit) (i : I)
    (t : Triple A) :
    read (pack U z i) t = ∑ w, z w * term (U i) t w := by
  simp only [read, pack, term, mul_add, Finset.sum_add_distrib]

def Covers (u v : Response A) (t : Triple A) : Prop :=
  (∀ x, u.1 x + v.1 x = unitBit t.1 x) ∧
  (∀ y, u.2.1 y + v.2.1 y = unitBit t.2.1 y) ∧
  (∀ k, u.2.2 k + v.2.2 k = unitBit t.2.2 k)

theorem recover (U V : I → Response A) (z : Triple A → Bit) (i j : I)
    (t : Triple A) (h : Covers (U i) (V j) t) :
    read (pack U z i) t + read (pack V z j) t = z t := by
  rw [read_pack, read_pack, ← Finset.sum_add_distrib]
  have eval (w : Triple A) : term (U i) t w + term (V j) t w =
      if t = w then 1 else 0 := by
    have p := cubic ((U i).1 w.1) ((U i).2.1 w.2.1) ((U i).2.2 w.2.2)
      ((V j).1 w.1) ((V j).2.1 w.2.1) ((V j).2.2 w.2.2)
    rw [h.1, h.2.1, h.2.2] at p
    unfold term
    rw [← p]
    by_cases hx : t.1 = w.1 <;> by_cases hy : t.2.1 = w.2.1 <;>
      by_cases hk : t.2.2 = w.2.2 <;> simp [unitBit, Prod.ext_iff, hx, hy, hk]
  simp_rw [← mul_add, eval]
  simp [mul_ite]

-- Each endpoint has |I| addresses. Even arbitrary separate maps satisfying
-- the planted tests must pay a quadratic alphabet on the target.
theorem quadratic [Fintype I] (U V : I → Response A)
    (allRows : ∀ t, ∃ i j, Covers (U i) (V j) t) :
    Fintype.card A ^ 2 ≤ 6 * Fintype.card I := by
  classical
  let enc := fun z : Triple A → Bit => (pack U z, pack V z)
  have inj : Function.Injective enc := by
    intro z z' eq
    change (pack U z, pack V z) = (pack U z', pack V z') at eq
    obtain ⟨e₁, e₂⟩ := Prod.mk.inj eq
    funext t
    obtain ⟨i,j,h⟩ := allRows t
    calc
      z t = _ := (recover U V z i j t h).symm
      _ = z' t := by rw [e₁,e₂]; exact recover U V z' i j t h
  have count := Fintype.card_le_of_injective enc inj
  simp only [Response, Triple, Fintype.card_prod, Fintype.card_fun, Bit, ZMod.card,
    ← pow_add, ← pow_mul] at count
  have sz := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp count
  by_cases h : Fintype.card A = 0
  · simp [h]
  refine Nat.le_of_mul_le_mul_right ?_ (Nat.pos_of_ne_zero h)
  convert sz using 1 <;> ring

#print axioms redirect
#print axioms change
#print axioms recover
#print axioms quadratic

end EdgeAlphabet
