import Std

namespace TorusPaths

abbrev Point := Int × Int

def step (forward : Bool) (p : Point) : Point :=
  if forward then (2*p.1+p.2, p.1+p.2) else (p.1-p.2, 2*p.2-p.1)

def walk (b : Bool) (p : Point) : Nat → Point
  | 0 => p
  | i+1 => step b (walk b p i)

theorem reverseStep (p : Point) : step false (step true p) = p ∧
    step true (step false p) = p := by
  simp only [step, if_true, Bool.false_eq_true, if_false]
  constructor <;> apply Prod.ext <;> dsimp <;> omega

private theorem recurrence (b : Bool) (p : Point) :
    (step b (step b p)).1 + p.1 = 3*(step b p).1 ∧
    (step b (step b p)).2 + p.2 = 3*(step b p).2 := by
  cases b <;> simp [step] <;> omega

def traceSeq : Nat → Int
  | 0 => 2
  | 1 => 3
  | n+2 => 3*traceSeq (n+1) - traceSeq n

/-- Both coordinates of the translation identity before modular reduction. -/
theorem translation (p : Point) (n : Nat) :
    (walk true p n).1 + (walk false p n).1 = traceSeq n * p.1 ∧
    (walk true p n).2 + (walk false p n).2 = traceSeq n * p.2 := by
  match n with
  | 0 => simp [walk, traceSeq] <;> omega
  | 1 => simp [walk, traceSeq, step] <;> omega
  | i+2 =>
    have u := translation p i
    have v := translation p (i+1)
    have a := recurrence true (walk true p i)
    have b := recurrence false (walk false p i)
    rw [traceSeq, Int.sub_mul, Int.sub_mul, Int.mul_assoc, Int.mul_assoc 3]
    simp only [walk] at v ⊢
    omega

/-- At each private pair choose forward or twin on each shore, exactly once. -/
def Feasible : Nat → Bool → Bool → Prop
  | 0, x, y => x = y
  | k+1, x, y => ∃ z twin : Bool,
      x.toNat + twin.toNat = 1 ∧ z.toNat + twin.toNat = 1 ∧ Feasible k z y

theorem wire (k : Nat) (x y : Bool) : Feasible k x y ↔ x = y := by
  induction k generalizing x with
  | zero => rfl
  | succ k ih =>
    rw [Feasible]
    constructor
    · rintro ⟨z, twin, h, j, rest⟩
      have e : x = z := by cases x <;> cases z <;> simp_all
      exact e.trans ((ih z).mp rest)
    · rintro rfl
      refine ⟨x, !x, ?_, ?_, (ih x).mpr rfl⟩ <;> cases x <;> decide

#print axioms reverseStep
#print axioms translation
#print axioms wire

end TorusPaths
