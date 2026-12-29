import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace PrintCheck

/-- A point at height 4*i+2 or 4*i+3 is addressed by the word
in the next b bits, even at the last occupied slot. -/
theorem address (i b M : ℕ) (z : Bool) :
    let y := 4*i + 2 + z.toNat
    (y < 4*M ↔ i < M) ∧ y%4 = 2 + z.toNat ∧ (y/4) % 2^b = i % 2^b := by
  dsimp
  have hz : z.toNat ≤ 1 := by cases z <;> decide
  exact ⟨by omega, by omega, congrArg (fun v => v % 2^b) (by omega)⟩

/-- Half-width and height both equal 72*M. The coordinate widths
must represent the maximum vertex, as well as every cell origin. -/
theorem dimensions (a : ℕ) :
    let M := 2^a
    2^(a+6) ≤ 72*M ∧ 72*M < 2^(a+7) ∧
    2^(a+7) ≤ 2*(72*M) ∧ 2*(72*M) < 2^(a+8) ∧
    4*M ≤ 72*M ∧ 6 ≤ 72*M := by
  dsimp
  rw [pow_add, pow_add, pow_add]
  have h : 0 < 2^a := by positivity
  norm_num
  omega

def listBits (i g d : ℕ) := i+g+2 + g*(4+2*d) + 2*d

/-- Counts in the two-input truth-table format. The value d is the
width of an index into the i+g+2 wires. Include both output indices. -/
def lengthBits (v i g d : ℕ) (given : Bool) :=
  4*v+3 + listBits i g d + if given then i+1 else 0

theorem listBound (v g d : ℕ) (given : Bool) :
    let i := 2*v+1
    4*v+3 ≤ lengthBits v i g d given ∧
    lengthBits v i g d given ≤ (8+2*d)*(i+g+2) := by
  intro i
  unfold lengthBits listBits i
  constructor
  · omega
  · split <;> nlinarith

/-- n coin inputs, f source gates, 3*t repetitions. Every constant,
header, input, address and output field in the stated format is charged. -/
theorem fullPrint (n f t d : ℕ) (ht : 3 ≤ t) (given : Bool) :
    let v := 3*t*n+t+7
    let u := v+1
    let i := u+v
    let g := 3*t*f + 3*(3*t-1) + 3*u + 3*v + 8
    let I := i+g+2
    I ≤ 24*t*(n+f+2) ∧
    4*t+31 ≤ lengthBits v i g d given ∧
    lengthBits v i g d given ≤ (8+2*d)*(24*t*(n+f+2)) := by
  intro v u i g I
  have hw : I ≤ 24*t*(n+f+2) := by
    have he : 3*(3*t-1) = 9*t-3 := by omega
    unfold I i g u v
    rw [he]
    nlinarith [show 9*t-3 ≤ 9*t by omega, Nat.zero_le (t*f)]
  have hl : 4*v+3 ≤ lengthBits v i g d given ∧
      lengthBits v i g d given ≤ (8+2*d)*I := by
    unfold I
    rw [show i = 2*v+1 by unfold i u; omega]
    exact listBound v g d given
  exact ⟨hw, Nat.le_trans (by unfold v; omega) hl.1,
    Nat.le_trans hl.2 (Nat.mul_le_mul_left _ hw)⟩

#print axioms address
#print axioms dimensions
#print axioms listBound
#print axioms fullPrint

end PrintCheck
