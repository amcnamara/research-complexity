import Std

/- A register program for adaptive query bits. Each call has a fixed mask
   label. The data argument for that mask is determined by the input.
   This extends the one-data accounting of neg-residual-repair/Repair.lean. -/
namespace MaskRepair

def response (hit answer z : Bool) : Bool :=
  (hit && answer) || ((hit || answer) && z)

theorem legal (hit answer : Bool) : response hit answer (!hit) = answer := by
  cases hit <;> cases answer <;> rfl

variable {α ι : Type}

inductive Gate (α ι : Type) where
  | input (i : α)
  | bit (b : Bool)
  | meet (i j : Nat)
  | join (i j : Nat)
  | ask (mask : ι) (i : Nat)

abbrev State := Nat → Bool
abbrev Law (ι : Type) := ι → Bool → Bool

def step (x : α → Bool) (h : Law ι) (s : State) : Gate α ι → Bool
  | .input i => x i
  | .bit b => b
  | .meet i j => s i && s j
  | .join i j => s i || s j
  | .ask mask i => h mask (s i)

def push (b : Bool) (s : State) : State
  | 0 => b
  | i+1 => s i

def run (x : α → Bool) (h : Law ι) : List (Gate α ι) → State → Bool
  | [], s => s 0
  | g :: gs, s => run x h gs (push (step x h s g) s)

def eval (x : α → Bool) (h : Law ι) (p : List (Gate α ι)) :=
  run x h p (fun _ => false)

theorem compareRun (x : α → Bool) (h l : Law ι) (p : List (Gate α ι))
    (dom : ∀ m a b, a ≤ b → h m a ≤ l m b)
    (s t : State) (le : ∀ i, s i ≤ t i) :
    run x h p s ≤ run x l p t := by
  induction p generalizing s t with
  | nil => exact le 0
  | cons g gs ih =>
    apply ih
    intro i
    cases i with
    | succ j => exact le j
    | zero =>
      change step x h s g ≤ step x l t g
      cases g with
      | input j => change x j ≤ x j; cases x j <;> decide
      | bit b => change b ≤ b; cases b <;> decide
      | ask mask j => exact dom mask _ _ (le j)
      | meet i j =>
        have hi := le i
        have hj := le j
        simp only [step]
        revert hi hj
        cases s i <;> cases s j <;> cases t i <;> cases t j <;> decide
      | join i j =>
        have hi := le i
        have hj := le j
        simp only [step]
        revert hi hj
        cases s i <;> cases s j <;> cases t i <;> cases t j <;> decide

def bypass (dense : ι → Bool) : Law ι := fun m z => dense m && z

/-- At a permutation each subgraph misses the threshold. Assume none
    of the sparse masks contains that permutation. -/
theorem atPermutation (x : α → Bool) (dense answer : ι → Bool)
    (p : List (Gate α ι)) (safe : ∀ m, answer m ≤ dense m) :
    eval x (fun m => response false (answer m)) p ≤ eval x (bypass dense) p := by
  apply compareRun _ _ _ _ _ _ _ (fun _ => by decide)
  intro m a b hab
  have hm := safe m
  simp only [response, bypass]
  revert hm hab
  cases answer m <;> cases dense m <;> cases a <;> cases b <;> decide

/-- At a dense negative all subgraphs are negative. Every dense mask
    must keep enough edges to meet the threshold. -/
theorem atNegative (x : α → Bool) (dense hit : ι → Bool)
    (p : List (Gate α ι)) (safe : ∀ m, dense m ≤ hit m) :
    eval x (bypass dense) p ≤ eval x (fun m => response (hit m) false) p := by
  apply compareRun _ _ _ _ _ _ _ (fun _ => by decide)
  intro m a b hab
  have hm := safe m
  simp only [response, bypass]
  revert hm hab
  cases dense m <;> cases hit m <;> cases a <;> cases b <;> decide

#print axioms legal
#print axioms compareRun
#print axioms atPermutation
#print axioms atNegative
end MaskRepair
