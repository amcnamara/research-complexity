import Std.Tactic

/- Exact bit-level interface. The response is fixed separately at each data input.
   A program pushes registers, indexed from zero with the newest register first.
   Out-of-range reads denote false. Under the identity response, ask is a wire. -/
namespace Repair

def maj (a b c : Bool) : Bool := (a && b) || ((a || b) && c)

def Agrees (g t m : Bool) : Prop := g ≠ t → m = t

theorem correct (g t m : Bool) (reply : Bool → Bool)
    (legal : reply (!g) = t) (sep : Agrees g t m) :
    maj g m (reply m) = t := by
  cases g <;> cases t <;> cases m <;> simp_all [Agrees, maj]

theorem monotone_reply (g t m : Bool) (reply : Bool → Bool)
    (legal : reply (!g) = t) (sep : Agrees g t m)
    (pos : reply false ≤ reply true) : reply m = t := by
  cases g <;> cases t <;> cases m <;> simp_all [Agrees]
  all_goals cases hf : reply false <;> cases ht : reply true <;> simp_all
  all_goals exact (by decide : ¬ (true ≤ false)) pos

def adverse (g t z : Bool) := maj g z t

theorem honest (g t : Bool) : adverse g t (!g) = t := by
  cases g <;> cases t <;> rfl

theorem transparent (g t : Bool) (diff : g ≠ t) : adverse g t = id := by
  funext z
  cases g <;> cases t <;> cases z <;> simp_all [adverse, maj]

inductive Gate (α : Type) where
  | data (i : α)
  | bit (b : Bool)
  | meet (i j : Nat)
  | join (i j : Nat)
  | ask (i : Nat)

variable {α : Type}
abbrev Reg := Nat → Bool

def step (x : α → Bool) (r : Bool → Bool) (s : Reg) : Gate α → Bool
  | .data i => x i
  | .bit b => b
  | .meet i j => s i && s j
  | .join i j => s i || s j
  | .ask i => r (s i)

def push (b : Bool) (s : Reg) : Reg
  | 0 => b
  | n+1 => s n

def run (x : α → Bool) (r : Bool → Bool) : List (Gate α) → Reg → Bool
  | [], s => s 0
  | gate :: tail, s => run x r tail (push (step x r s gate) s)

def eval (p : List (Gate α)) (x : α → Bool) (r : Bool → Bool) :=
  run x r p (fun _ => false)

theorem step_mono (x y : α → Bool) (s t : Reg) (gate : Gate α)
    (inp : ∀ i, x i ≤ y i) (reg : ∀ i, s i ≤ t i) :
    step x id s gate ≤ step y id t gate := by
  cases gate with
  | data i => exact inp i
  | bit b => change b ≤ b; cases b <;> decide
  | ask i => exact reg i
  | meet i j =>
    have hi := reg i
    have hj := reg j
    simp only [step]
    revert hi hj
    cases s i <;> cases s j <;> cases t i <;> cases t j <;> decide
  | join i j =>
    have hi := reg i
    have hj := reg j
    simp only [step]
    revert hi hj
    cases s i <;> cases s j <;> cases t i <;> cases t j <;> decide

theorem run_mono (x y : α → Bool) (p : List (Gate α)) (s t : Reg)
    (inp : ∀ i, x i ≤ y i) (reg : ∀ i, s i ≤ t i) :
    run x id p s ≤ run y id p t := by
  induction p generalizing s t with
  | nil => exact reg 0
  | cons gate tail ih =>
    simp only [run]
    apply ih
    intro i
    cases i with
    | zero => exact step_mono x y s t gate inp reg
    | succ j => exact reg j

theorem bypass (p : List (Gate α)) (x : α → Bool) (g t : Bool)
    (ok : eval p x (adverse g t) = t) : Agrees g t (eval p x id) := by
  intro diff
  rw [transparent g t diff] at ok
  exact ok

/-- Two comparable assignments preserving the target and forcing opposite signals
    recover the answer with all calls simultaneously replaced by wires. -/
theorem paired (p : List (Gate α)) (x y : α → Bool) (t : Bool)
    (xy : ∀ i, x i ≤ y i)
    (lo : eval p x (adverse false t) = t)
    (hi : eval p y (adverse true t) = t) :
    eval p x id = t ∧ eval p y id = t := by
  have order : eval p x id ≤ eval p y id :=
    run_mono x y p _ _ xy (fun _ => by decide)
  cases t with
  | false =>
    have h := bypass p y true false hi (by decide)
    cases a : eval p x id <;> simp_all
    exact (by decide : ¬ (true ≤ false)) order
  | true =>
    have h := bypass p x false true lo (by decide)
    cases b : eval p y id <;> simp_all
    exact (by decide : ¬ (true ≤ false)) order

end Repair

#print axioms Repair.correct
#print axioms Repair.monotone_reply
#print axioms Repair.honest
#print axioms Repair.bypass
#print axioms Repair.run_mono
#print axioms Repair.paired
