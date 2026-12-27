import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
The adaptive table test (8), using coordinates (a xor c, b, c).
Multiply backward probabilities by 27 and the inverse by 72.
The table may be any integer-valued function. Only the size
bound needs the assumption that it takes signs.
-/
namespace Plans

set_option maxHeartbeats 4000000

private theorem ff : xor false false = false := rfl
private theorem ft : xor false true = true := rfl
private theorem tf : xor true false = true := rfl
private theorem tt : xor true true = false := rfl

abbrev Bits := Bool × Bool × Bool

def diff (x y : Bits) : Bits :=
  (xor x.1 y.1, xor x.2.1 y.2.1, xor x.2.2 y.2.2)

def mass (x : Bits) : ℤ :=
  if x.1 || x.2.1 then (if x.2.2 then 4 else 2)
  else (if x.2.2 then 1 else 8)

def tau (x : Bits) : ℤ := (if x.1 then 1 else 0) - (if x.2.1 then 1 else 0)
def basis (x : Bits) : ℤ := (if x.2.2 then 80 else 64) * tau x

def total (f : Bits → ℤ) : ℤ :=
  f (false,false,false) + f (false,false,true) + f (false,true,false) +
  f (false,true,true) + f (true,false,false) + f (true,false,true) +
  f (true,true,false) + f (true,true,true)

/-- Inverting the table test, scaled by 72. -/
def invTable (f : Bits → ℤ) (x : Bits) : ℤ := total fun z => f z * basis (diff z x)

theorem centered (f : Bits → ℤ) : total (invTable f) = 0 := by
  simp only [total, invTable, basis, tau, diff, ff, ft, tf, tt, Bool.false_eq_true, if_false,
    if_true, Bool.not_true, Bool.not_false]
  ring

theorem backward (f : Bits → ℤ) (y : Bits) :
    total (fun x => mass (diff x y) *
      (72 * f x * tau (diff x y) - invTable f x)) = 0 := by
  rcases y with ⟨a,b,c⟩
  cases a <;> cases b <;> cases c <;>
    simp only [total, invTable, basis, tau, mass, diff, ff, ft, tf, tt, Bool.false_eq_true,
      if_false, if_true, Bool.not_true, Bool.not_false, Bool.true_or, Bool.false_or] <;> ring

theorem size (f : Bits → ℤ) (hf : ∀ z, -1 ≤ f z ∧ f z ≤ 1) (x : Bits) :
    -288 ≤ invTable f x ∧ invTable f x ≤ 288 := by
  have a := hf (false,false,false)
  have b := hf (false,false,true)
  have c := hf (false,true,false)
  have d := hf (false,true,true)
  have e := hf (true,false,false)
  have g := hf (true,false,true)
  have h := hf (true,true,false)
  have i := hf (true,true,true)
  rcases x with ⟨p,q,r⟩
  cases p <;> cases q <;> cases r <;>
    simp only [total, invTable, basis, tau, diff, ff, ft, tf, tt, Bool.false_eq_true, if_false,
      if_true, Bool.not_true, Bool.not_false] <;> constructor <;> linarith

/-- The last step of the advice test. Here u bounds the no-advice term,
    v is the square root of twice the normalized advice entropy, and
    err absorbs the finite-size losses. -/
theorem advice (A e u v ε err : ℝ)
    (gain : 3 * ε ≤ A + err)
    (compare : A ≤ 2 * e + u + 9 * v)
    (budget : u ≤ ε / 2 + err) :
    (5/2) * ε ≤ 2 * e + 9 * v + 2 * err := by
  linarith only [gain, compare, budget]

#print axioms centered
#print axioms backward
#print axioms size
#print axioms advice
end Plans
