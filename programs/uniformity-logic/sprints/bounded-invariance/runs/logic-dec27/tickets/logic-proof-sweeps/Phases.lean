import Std

namespace SweepPhases

-- a and b are times. The interval contains exactly the steps a+1,...,b.
def Good {E X : Type} (cross : Nat → E → Prop) (live : Nat → X → Prop)
    (small : (X → Prop) → Prop) (a b : Nat) : Prop :=
  ∀ e, small (fun x => ∃ t, a < t ∧ t ≤ b ∧ cross t e ∧ live t x)

theorem shrink {E X : Type} (cross : Nat → E → Prop) (live : Nat → X → Prop)
    {small : (X → Prop) → Prop}
    (down : ∀ U V, (∀ x, U x → V x) → small V → small U)
    {a b p : Nat} (ap : a ≤ p) (ok : Good cross live small a b) :
    Good cross live small p b := by
  intro e
  refine down _ _ ?_ (ok e)
  rintro x ⟨t, pt, tb, ct, lt⟩
  exact ⟨t, by omega, tb, ct, lt⟩

-- A stalled greedy process leaves its endpoint unchanged.
theorem dominates {step : Nat → Nat → Prop} {g h : Nat → Nat}
    (down : ∀ a p b, a ≤ p → p < b → step a b → step p b)
    (start : h 0 ≤ g 0) (progress : ∀ i, g i ≤ g (i+1))
    (maximal : ∀ i b, g i < b → step (g i) b → b ≤ g (i+1))
    (n : Nat) (other : ∀ i, i < n → step (h i) (h (i+1))) : h n ≤ g n := by
  induction n with
  | zero => exact start
  | succ n ih =>
    have prev := ih (fun i hi => other i (by omega))
    by_cases reach : h (n+1) ≤ g n
    · exact Nat.le_trans reach (progress n)
    · exact maximal n _ (by omega) (down _ _ _ prev (by omega) (other n (by omega)))

-- A step relation on truth data may also read a fixed assignment.
-- Separate input/output ports, joined by any of the three kinds of wires.
variable {S : Type}
inductive Port
  | localStep
  | spatial
  | temporal

def Wires (n : Nat) (R : Nat → S → S → Prop) (kind : Nat → Port)
    (input output : Nat → S) (join : Port → Nat → S) : Prop :=
  (∀ i, i < n → R i (input i) (output i)) ∧
  (∀ i, i+1 < n → output i = join (kind i) i ∧ input (i+1) = join (kind i) i)

theorem thread {n : Nat} (pos : 0 < n) (R : Nat → S → S → Prop)
    (kind : Nat → Port) (s e : S) :
    (∃ input output join, input 0 = s ∧ output (n-1) = e ∧
      Wires n R kind input output join) ↔
    ∃ a : Nat → S, a 0 = s ∧ a n = e ∧ ∀ i, i < n → R i (a i) (a (i+1)) := by
  constructor
  · rintro ⟨input, output, join, init, last, run, eq⟩
    let a : Nat → S := fun t => if t = 0 then s else output (t-1)
    refine ⟨a, by simp [a], by simp [a, Nat.ne_of_gt pos, last], ?_⟩
    intro i hi
    have b : a i = input i := by
      cases i with
      | zero => simpa [a] using init.symm
      | succ i =>
        obtain ⟨l, r⟩ := eq i hi
        simpa [a] using l.trans r.symm
    have f : a (i+1) = output i := by simp [a]
    rw [b, f]
    exact run i hi
  · rintro ⟨a, init, last, run⟩
    refine ⟨a, fun i => a (i+1), fun _ i => a (i+1), init, ?_, run, ?_⟩
    · dsimp
      rwa [show n-1+1 = n by omega]
    · exact fun _ _ => ⟨rfl, rfl⟩

#print axioms shrink
#print axioms dominates
#print axioms thread
end SweepPhases
