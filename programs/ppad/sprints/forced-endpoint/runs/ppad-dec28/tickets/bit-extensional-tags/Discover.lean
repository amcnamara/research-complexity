import Mathlib.Data.Bool.Basic
import Mathlib.Tactic.ByContra

/-! Identifying a word by asking how a pick varies across coordinate
restrictions. The data used by found are the actual responses, with no
hidden word in any query parameter. -/
namespace Observe

abbrev Word (n : ℕ) := Fin n → Bool
variable {n : ℕ} {R : Type} [DecidableEq R]

def restrictTo (i : Fin n) (b r : Bool) (test : Word n → Bool) (x : Word n) : Bool :=
  if x i = b then test x else r

abbrev View (n : ℕ) (R : Type) := (Word n → Bool) → R

def extreme (f : View n R) (i : Fin n) (b r t : Bool) :=
  f (restrictTo i b r (fun _ => t))

def readWord (f : View n R) (i : Fin n) (b r : Bool) : Word n :=
  fun j => decide (f (restrictTo i b r (fun x => x j)) = extreme f i b r true)

def found (f : View n R) (y : Word n) :=
  ∃ i b r, extreme f i b r false ≠ extreme f i b r true ∧ readWord f i b r = y

-- Fix the other side's inclusion r. The two extreme responses are
-- specified only on masks on which the other word's membership is r.
theorem reveal {f : View n R} {y z : Word n} (ne : y ≠ z) (r : Bool)
    (g : Bool → R) (ext : ∀ p, p z = r → f p = g (p y))
    (change : g false ≠ g true) : found f y := by
  obtain ⟨i, hi⟩ : ∃ i, y i ≠ z i := by
    by_contra! h
    exact ne (funext h)
  have eval (test : Word n → Bool) :
      f (restrictTo i (y i) r test) = g (test y) := by
    rw [ext _ (by simp [restrictTo, Ne.symm hi])]
    simp [restrictTo]
  have base (t : Bool) : extreme f i (y i) r t = g t := eval (fun _ => t)
  refine ⟨i, y i, r, ?_, ?_⟩
  · rwa [base, base]
  · funext j
    unfold readWord
    rw [base, eval]
    cases h : y j <;> simp [change]

-- A word that sees neither companion has its isolated answer.
theorem alone {f : View n R} {y z : Word n} (ne : y ≠ z)
    (g : Bool → Bool → R) (ext : ∀ p, f p = g (p y) (p z))
    (hy : ¬ found f y) (hz : ¬ found f z) :
    f (fun _ => true) = f (fun _ => false) := by
  have a : g false true = g true true := by
    by_contra h
    exact hy (reveal ne true (fun u => g u true) (fun p e => by rw [ext, e]) h)
  have b : g false false = g false true := by
    by_contra h
    exact hz (reveal ne.symm false (g false) (fun p e => by rw [ext, e]) h)
  rw [ext, ext, b, a]

-- The answer for a block with one copy of x and two of y is independent
-- of which of the two machines presents it. A successful choice in the
-- block either lies at x or in the copies of y.
theorem separated {fx fy : View n Bool} {x y z : Word n}
    (xz : x ≠ z) (yz : y ≠ z)
    (gx gy : Bool → Bool)
    (ex : ∀ p, p z = false → fx p = gx (p y))
    (ey : ∀ p, p z = false → fy p = gy (p x))
    (hx : ¬ found fx y) (hy : ¬ found fy x)
    (one : gx true ≠ gy true) :
    fx (fun _ => false) ≠ fy (fun _ => false) := by
  have a : gx false = gx true := by
    by_contra h
    exact hx (reveal yz false gx ex h)
  have b : gy false = gy true := by
    by_contra h
    exact hy (reveal xz false gy ey h)
  rw [ex _ rfl, ey _ rfl, a, b]
  exact one

#print axioms reveal
#print axioms alone
#print axioms separated
end Observe
