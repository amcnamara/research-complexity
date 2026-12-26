import Std.Tactic

/- Two dependent NOT inputs a, b (!a). A query supplies candidate NOT outputs z,w.
   The tail c can react arbitrarily away from the legal query. -/
namespace TwoCuts

def maj (a b c : Bool) := (a && b) || ((a || b) && c)
abbrev Query := Bool → Bool → Bool

inductive Cut where
  | first | middle | last
  deriving DecidableEq

def cut : Cut → Query
  | .first => fun a d => a || d
  | .middle => fun a _ => a
  | .last => fun a d => a && d

def proxy : Cut → Query
  | .first => fun z w => z && w
  | .middle => fun z _ => z
  | .last => fun z w => z || w

def wrap (a : Bool) (b : Bool → Bool) (c : Query) : Query :=
  fun z w => maj a z (maj (b z) w (c z w))

theorem legal (a : Bool) (b : Bool → Bool) (c : Query) :
    wrap a b c (!a) (!(b (!a))) = c (!a) (!(b (!a))) := by
  have h (x y : Bool) : maj x (!x) y = y := by cases x <;> rfl
  simp only [wrap, h]

def agrees (d t m : Bool) : Prop := d ≠ t → m = t

/-- One call, including both possible signs of error at either signal. -/
theorem sufficient (a : Bool) (b : Bool → Bool) (c : Query) (t l m h : Bool)
    (ok : c (!a) (!(b (!a))) = t)
    (lo : agrees (cut .first a (b (!a))) t l)
    (mid : agrees (cut .middle a (b (!a))) t m)
    (hi : agrees (cut .last a (b (!a))) t h) :
    let w := (m && l) || (a && h)
    wrap a b c m w = t := by
  have inner (d u v : Bool) (f : Bool → Bool)
      (real : f (!d) = u) (test : agrees d u v) : maj d v (f v) = u := by
    cases d <;> cases u <;> cases v <;> simp_all [agrees, maj]
  let w := (m && l) || (a && h)
  change maj a m (maj (b m) w (c m w)) = t
  apply inner a t m (fun z =>
    let v := (z && l) || (a && h)
    maj (b z) v (c z v)) _ mid
  apply inner _ _ _ (c (!a)) ok
  cases a
  · simpa [cut] using lo
  · simpa [cut] using hi

theorem sides (i : Cut) (a : Bool) (b : Bool → Bool) (c : Query) (z w : Bool) :
    (cut i a (b (!a)) = false → wrap a b c z w ≤ proxy i z w) ∧
    (cut i a (b (!a)) = true → proxy i z w ≤ wrap a b c z w) := by
  cases i <;> cases a <;> cases z <;> cases w <;>
    simp [wrap, maj, cut, proxy]
  all_goals cases e : b true <;> simp_all
  all_goals cases e' : b false <;> simp_all

theorem positive (i : Cut) (z w u v : Bool) (hz : z ≤ u) (hw : w ≤ v) :
    proxy i z w ≤ proxy i u v := by
  revert hz hw
  cases i <;> cases z <;> cases w <;> cases u <;> cases v <;> decide

/-- Straight-line registers, newest first. Different calls may even have different
    response functions. Evaluating all calls by the same proxy is a positive DAG. -/
inductive Gate (α : Type) where
  | data (i : α)
  | bit (b : Bool)
  | meet (j k : Nat)
  | join (j k : Nat)
  | call (label j k : Nat)

variable {α : Type}
abbrev Reg := Nat → Bool
abbrev Replies := Nat → Query

def step (x : α → Bool) (r : Replies) (s : Reg) : Gate α → Bool
  | .data i => x i
  | .bit b => b
  | .meet j k => s j && s k
  | .join j k => s j || s k
  | .call l j k => r l (s j) (s k)

def push (v : Bool) (s : Reg) : Reg
  | 0 => v
  | j+1 => s j

def run (x : α → Bool) (r : Replies) : List (Gate α) → Reg → Bool
  | [], s => s 0
  | gate :: tail, s => run x r tail (push (step x r s gate) s)

def eval (p : List (Gate α)) (x : α → Bool) (r : Replies) :=
  run x r p (fun _ => false)

theorem compareRuns (p : List (Gate α)) (x y : α → Bool) (r r' : Replies)
    (inputs : ∀ j, x j ≤ y j)
    (calls : ∀ l z w u v, z ≤ u → w ≤ v → r l z w ≤ r' l u v)
    (s t : Reg) (regs : ∀ j, s j ≤ t j) :
    run x r p s ≤ run y r' p t := by
  induction p generalizing s t with
  | nil => exact regs 0
  | cons gate tail ih =>
    simp only [run]
    apply ih
    intro j
    cases j with
    | succ j => exact regs j
    | zero =>
      change step x r s gate ≤ step y r' t gate
      cases gate with
      | data i => exact inputs i
      | bit b => exact Bool.le_refl b
      | call l j k => exact calls l _ _ _ _ (regs j) (regs k)
      | meet j k =>
        have hj := regs j
        have hk := regs k
        simp only [step]
        revert hj hk
        cases s j <;> cases s k <;> cases t j <;> cases t k <;> decide
      | join j k =>
        have hj := regs j
        have hk := regs k
        simp only [step]
        revert hj hk
        cases s j <;> cases s k <;> cases t j <;> cases t k <;> decide

private theorem btrans {a b c : Bool} : a ≤ b → b ≤ c → a ≤ c := by
  cases a <;> cases b <;> cases c <;> decide

/-- Low and high data can have unrelated adaptive responses. All calls on
    the low execution lie below the cut and all on the high are above it. -/
theorem extract (p : List (Gate α)) (i : Cut) (x y : α → Bool)
    (xy : ∀ j, x j ≤ y j) (r r' : Replies) (t : Bool)
    (low : ∀ l z w, r l z w ≤ proxy i z w)
    (high : ∀ l z w, proxy i z w ≤ r' l z w)
    (hit : t = true → eval p x r = true)
    (miss : t = false → eval p y r' = false) :
    eval p x (fun _ => proxy i) = t := by
  have lower : eval p x r ≤ eval p x (fun _ => proxy i) :=
    compareRuns p x x r _ (fun _ => by simp)
      (fun l z w u v hz hw => btrans (low l z w) (positive i z w u v hz hw))
      _ _ (fun _ => by decide)
  have upper : eval p x (fun _ => proxy i) ≤ eval p y r' :=
    compareRuns p x y _ r' xy
      (fun l z w u v hz hw => btrans (positive i z w u v hz hw) (high l u v))
      _ _ (fun _ => by decide)
  cases t with
  | true =>
    rw [hit rfl] at lower
    revert lower
    cases eval p x (fun _ => proxy i) <;> decide
  | false =>
    rw [miss rfl] at upper
    revert upper
    cases eval p x (fun _ => proxy i) <;> decide

end TwoCuts

#print axioms TwoCuts.legal
#print axioms TwoCuts.sufficient
#print axioms TwoCuts.sides
#print axioms TwoCuts.positive
#print axioms TwoCuts.compareRuns
#print axioms TwoCuts.extract
