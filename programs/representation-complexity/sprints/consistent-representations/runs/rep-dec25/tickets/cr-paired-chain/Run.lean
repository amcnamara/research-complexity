import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! The mixed coefficient on a run of differing binary choices.
For each fixed final orientation, retain the signed partition sum.
The two orientations are exchanged by global complementation. -/
namespace MixedRun

def flip (b : Bool) (x : ℝ) : ℝ := if b then -x else x

def transfer (a : ℝ) : List Bool → ℝ × ℝ
  | [] => (1, 1)
  | b :: rest =>
    let p := transfer a rest
    (a * p.1 + p.2, flip b (p.1 + a * p.2))

def parity : List Bool → Bool
  | [] => false
  | b :: rest => xor b (parity rest)

theorem orientations (a : ℝ) (ha : 1 < a) (l : List Bool) :
    0 < (transfer a l).1 ∧
    (transfer a l).2 = flip (parity l) (transfer a l).1 := by
  induction l with
  | nil => simp [transfer, flip, parity]
  | cons b l ih =>
    rcases ih with ⟨hp, he⟩
    have h := mul_pos (sub_pos.mpr ha) hp
    cases b <;> cases c : parity l <;>
      simp only [transfer, he, parity, c, flip] <;> simp <;>
      (try constructor) <;> nlinarith

theorem vanishing (a : ℝ) (ha : 1 < a) (l : List Bool) :
    (transfer a l).1 + (transfer a l).2 = 0 ↔ parity l = true := by
  rcases orientations a ha l with ⟨hp, he⟩
  rw [he]
  cases h : parity l <;> simp [flip]
  linarith

/-- At a reset a nonempty even set can have zero signed sum. -/
theorem reset : transfer 1 [true, true] = (0, 0) := by
  norm_num [transfer, flip]

#print axioms orientations
#print axioms vanishing
#print axioms reset
end MixedRun
