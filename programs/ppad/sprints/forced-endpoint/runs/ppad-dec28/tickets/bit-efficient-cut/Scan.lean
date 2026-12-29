import Std

/- A compressed state stores the suffix at or above the head. Lower bits
   and their flags are zero. The suffix flags are uniquely specified.
   The Boolean parameter of rise distinguishes U (false) and W (true). -/
namespace Scan

inductive State where
  | rise : Nat → Bool → List Bool → State
  | back : Nat → List Bool → State
  | emit : Nat → State
open State

abbrev Params := Nat → Bool

def nz (w : List Bool) : Bool := w.any id

def valid (n q : Nat) (a : Params) : State → Prop
  | rise i b w => i + w.length = n ∧ w ≠ [] ∧ (b = true → a i = true)
  | back i w => i + w.length = n ∧ nz w = true
  | emit j => j < q

def top (i : Nat) : List Bool → State
  | [] => emit 0
  | w => rise i false w

def next (q : Nat) (a : Params) : State → Option State
  | rise i b w =>
    if (!b && a i) then some (rise i true w)
    else match w with
      | [] => none
      | true :: t => some (top (i+1) t)
      | false :: t => some (back i (true :: t))
  | back 0 w => some (rise 0 false w)
  | back (i+1) w => some (back i (false :: w))
  | emit j => if j+1 < q then some (emit (j+1)) else none

def prev (n : Nat) (a : Params) : State → Option State
  | rise i true w => some (rise i false w)
  | rise 0 false w => if nz w then some (back 0 w) else none
  | rise (i+1) false w => some (rise i (a i) (true :: w))
  | back i (true :: t) => some (rise i (a i) (false :: t))
  | back i (false :: t) => some (back (i+1) t)
  | back _ [] => none
  | emit 0 => some (rise (n-1) (a (n-1)) [true])
  | emit (j+1) => some (emit j)

def start : State → Prop
  | rise 0 false w => nz w = false
  | _ => False

def forward (n q : Nat) (a : Params) (s : State) : Prop :=
  match next q a s with
  | none => s = emit (q-1)
  | some t => valid n q a t ∧ prev n a t = some s

def backward (n q : Nat) (a : Params) (s : State) : Prop :=
  match prev n a s with
  | none => start s
  | some t => valid n q a t ∧ next q a t = some s

theorem check_forward {n q : Nat} {a : Params} (hq : 0 < q)
    (s : State) (v : valid n q a s) : forward n q a s := by
  cases s with
  | emit j =>
    simp [valid] at v
    by_cases e : j+1 < q <;> simp [forward,next,e,valid,prev] <;> omega
  | back i w =>
    cases w <;> cases i <;> simp [forward,next,valid,prev,nz] at v ⊢ <;> (try simp_all) <;> (try omega)
    rename_i x t
    cases x <;> simp_all
  | rise i b w =>
    cases w with
    | nil => simp [valid] at v
    | cons x t =>
      cases t <;> cases x <;> cases b <;> cases e : a i <;>
        simp [forward,next,valid,prev,top,e,nz] at v ⊢ <;> (try simp_all) <;> (try omega)
      all_goals rw [show n - 1 = i by omega]; simp [e]

theorem check_backward {n q : Nat} {a : Params} (hn : 0 < n)
    (s : State) (v : valid n q a s) : backward n q a s := by
  cases s with
  | emit j =>
    cases j with
    | zero =>
      cases e : a (n-1) <;> simp [backward,prev,valid,next,top,e] <;> omega
    | succ j =>
      simp [valid] at v
      simp [backward,prev,valid,next,v]
      omega
  | back i w =>
    cases w with
    | nil => simp [valid,nz] at v
    | cons x t =>
      cases x <;> cases e : a i <;> simp [backward,prev,valid,next,nz,e] at v ⊢ <;> simp_all <;> omega
  | rise i b w =>
    cases b with
    | true =>
      simp [valid] at v
      simp [backward,prev,valid,next,v]
    | false =>
      cases i with
      | zero =>
        cases e : nz w <;> simp [backward,prev,valid,next,start,e] at v ⊢ <;> simp_all <;> omega
      | succ i =>
        cases w with
        | nil => simp [valid] at v
        | cons x t =>
          cases e : a i <;> simp [backward,prev,valid,next,top,e] at * <;> omega

theorem all_zero (w : List Bool) (h : nz w = false) :
    w = List.replicate w.length false := by
  induction w with
  | nil => rfl
  | cons x t ih =>
    cases x
    · rw [List.length_cons, List.replicate_succ]
      exact congrArg (List.cons false) (ih (by simpa [nz] using h))
    · simp [nz] at h

theorem unique_start {n q : Nat} {a : Params} (s : State) (v : valid n q a s)
    (h : start s) : s = rise 0 false (List.replicate n false) := by
  cases s with
  | rise i b w =>
    cases i <;> cases b <;> simp [start] at h
    have hw : w.length = n := by simpa [valid] using v.1
    rw [← hw, ← all_zero w h]
  | _ => simp [start] at h

#print axioms unique_start
#print axioms check_forward
#print axioms check_backward

end Scan
