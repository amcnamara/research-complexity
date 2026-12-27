import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/- The single-cell carriers and their coded side leaves in local real
   coordinates. Reflect both coordinates for the incoming half. -/
namespace PlanarClock

def spine (d x y : ℝ) : Prop := x = y ∧ 0 ≤ x ∧ x ≤ d
def east (d x y : ℝ) : Prop := x + 2*y = 3*d ∧ 0 ≤ y ∧ y ≤ d
def north (d x y : ℝ) : Prop := 2*x + y = 3*d ∧ 0 ≤ x ∧ x ≤ d

def fan (d x y : ℝ) : Prop := spine d x y ∨ east d x y ∨ north d x y

theorem meet {d x y : ℝ}
    (h : (spine d x y ∧ east d x y) ∨ (east d x y ∧ north d x y) ∨
         (north d x y ∧ spine d x y)) : x = d ∧ y = d := by
  unfold spine east north at h
  rcases h with ⟨⟨_, _, _⟩, _, _, _⟩ | ⟨⟨_, _, _⟩, _, _, _⟩ | ⟨⟨_, _, _⟩, _, _, _⟩ <;>
    constructor <;> linarith

theorem box {d x y : ℝ} (h : fan d x y) :
    0 ≤ x ∧ x ≤ 3*d ∧ 0 ≤ y ∧ y ≤ 3*d := by
  rcases h with ⟨_, _, _⟩ | ⟨_, _, _⟩ | ⟨_, _, _⟩ <;>
    refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

def interior (d x y : ℝ) : Prop :=
  (x = y ∧ 10 ≤ x ∧ x ≤ d-10) ∨
  (x + 2*y = 3*d ∧ 10 ≤ y ∧ y ≤ d-10) ∨
  (2*x + y = 3*d ∧ 10 ≤ x ∧ x ≤ d-10)

def skeleton (d x y : ℝ) : Prop :=
  fan d x y ∨ fan d (-x) (-y) ∨ x+y = 0

theorem stub {d x y h : ℝ} (p : interior d x y)
    (lo : -1 ≤ h) (hi : h ≤ 1) (nz : h ≠ 0) :
    (0 < x+h ∧ x+h < 3*d ∧ 0 < y ∧ y < 3*d) ∧ ¬skeleton d (x+h) y := by
  have pos : 0 < x+h ∧ x+h < 3*d ∧ 0 < y ∧ y < 3*d := by
    rcases p with ⟨_, _, _⟩ | ⟨_, _, _⟩ | ⟨_, _, _⟩ <;>
      refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith
  refine ⟨pos, ?_⟩
  rcases pos with ⟨_, _, _, _⟩
  rintro (a | b | e)
  · rcases p with ⟨_, _, _⟩ | ⟨_, _, _⟩ | ⟨_, _, _⟩ <;>
      rcases a with ⟨_, _, _⟩ | ⟨_, _, _⟩ | ⟨_, _, _⟩ <;>
      apply nz <;> linarith
  · linarith [(box b).1]
  · linarith

/- Two unit horizontal segments on the ten-unit lattice cannot meet
   unless their anchors coincide. This also applies across reflections. -/
theorem sameAnchor {i j m n : ℤ} {a b : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1)
    (hb : 0 ≤ b) (hb' : b ≤ 1)
    (hx : 10*(i : ℝ) + a = 10*(j : ℝ) + b)
    (hy : 10*(m : ℝ) = 10*(n : ℝ)) : i = j ∧ m = n := by
  constructor
  · rcases lt_trichotomy i j with l | e | g
    · have h : (i : ℝ) + 1 ≤ j := by exact_mod_cast Int.add_one_le_of_lt l
      linarith
    · exact e
    · have h : (j : ℝ) + 1 ≤ i := by exact_mod_cast Int.add_one_le_of_lt g
      linarith
  · have h : (m : ℝ) = n := by linarith
    exact_mod_cast h

/- For the two physical permutations, in cyclic order E,N,W,S. -/
def consecutive (e n w s : Bool) : Prop :=
  (e = n ∧ w = s ∧ e ≠ w) ∨ (n = w ∧ s = e ∧ n ≠ s)

theorem pairs (e n w s : Bool) :
    consecutive e n w s ↔ (e ≠ w ∧ n ≠ s) := by
  cases e <;> cases n <;> cases w <;> cases s <;> simp [consecutive]

theorem parity (p r : Bool) : consecutive p r (!p) (!r) := by
  rw [pairs]
  cases p <;> cases r <;> decide

#print axioms meet
#print axioms box
#print axioms stub
#print axioms sameAnchor
#print axioms pairs
#print axioms parity

end PlanarClock
