import Std

/-! Registers are indexed by recency. Writing a gate prepends its value and
keeps every earlier wire. The program may read any register any number of times.
A stuck NOT writes a constant in the same register, preserving all later uses. -/
namespace OrbitReadout

abbrev Env := Nat → Bool
def Below (x y : Env) := ∀ i, x i = true → y i = true

inductive Gate where
  | meet (i j : Nat)
  | join (i j : Nat)
  | inv (i : Nat)
  | fixed (b : Bool)

def Gate.eval (g : Gate) (e : Env) : Bool :=
  match g with
  | .meet i j => e i && e j
  | .join i j => e i || e j
  | .inv i => !(e i)
  | .fixed b => b

def write (g : Gate) (e : Env) : Env
  | 0 => g.eval e
  | i+1 => e i

def answer : List Gate → Env → Nat → Bool
  | [], e, i => e i
  | g :: gs, e, i => answer gs (write g e) i

def count : List Gate → Nat
  | [] => 0
  | .inv _ :: gs => count gs + 1
  | _ :: gs => count gs

def rank : List Gate → Env → Nat
  | [], _ => 0
  | .inv i :: gs, e => (e i).toNat * 2^(count gs) + rank gs (write (.inv i) e)
  | g :: gs, e => rank gs (write g e)

theorem bound (gs : List Gate) (x : Env) : rank gs x < 2^count gs := by
  induction gs generalizing x with
  | nil => simp [count, rank]
  | cons g gs ih =>
    have h := ih (write g x)
    cases g with
    | inv i =>
      simp only [rank, count, Nat.pow_succ]
      cases x i <;> simp <;> omega
    | _ => exact h

private theorem extend {g : Gate} {x y : Env} (h : Below x y)
    (next : g.eval x = true → g.eval y = true) : Below (write g x) (write g y) := by
  intro i
  cases i with
  | zero => exact next
  | succ j => exact h j

/-- The answer may fall only when the actual NOT-input rank increases. -/
theorem ordered (gs : List Gate) (i : Nat) {x y : Env} (h : Below x y) :
    2 * rank gs x + (answer gs x i).toNat ≤ 2 * rank gs y + (answer gs y i).toNat := by
  induction gs generalizing x y with
  | nil =>
    have input := h i
    simp only [answer, rank]
    cases hx : x i <;> cases hy : y i <;> simp_all
  | cons g gs ih =>
    cases g with
    | meet a b =>
      exact ih (extend (g := .meet a b) h (by
        simp only [Gate.eval, Bool.and_eq_true]
        exact fun e => ⟨h a e.1, h b e.2⟩))
    | join a b =>
      exact ih (extend (g := .join a b) h (by
        simp only [Gate.eval, Bool.or_eq_true]
        exact Or.imp (h a) (h b)))
    | fixed b => exact ih (extend (g := .fixed b) h (fun e => e))
    | inv a =>
      simp only [rank, answer]
      by_cases same : x a = y a
      · have tail := ih (extend (g := .inv a) h (by simp [Gate.eval, same]))
        rw [same]
        omega
      · have step := h a
        have lo : x a = false := by
          cases e : x a
          · rfl
          · exact absurd (e.trans (step e).symm) same
        have hi : y a = true := by cases e : y a <;> simp_all
        have cap := bound gs (write (.inv a) x)
        have bit := Bool.toNat_le (answer gs (write (.inv a) x) i)
        simp only [lo, hi, Bool.toNat_false, Bool.toNat_true, Nat.zero_mul, Nat.one_mul]
        omega

variable {X I : Type}

/-- One alternating sequence per tag, all within a fixed layer.
The sequence goes yes 0, no 0, yes 1, no 1, ... . No constraint
on graph inclusion or on equality of the last rows across tags. -/
structure Rows (X I : Type) (q : Nat) where
  inputs : X → Env
  target : X → Bool
  layer : X → Prop
  tag : X → I
  yes : I → Nat → X
  no : I → Nat → X
  good : ∀ z j, j < 2^q → layer (yes z j) ∧ target (yes z j) = true ∧ tag (yes z j) = z
  bad : ∀ z j, j < 2^q → layer (no z j) ∧ target (no z j) = false ∧ tag (no z j) = z
  down : ∀ z j, j < 2^q → Below (inputs (yes z j)) (inputs (no z j))
  up : ∀ z j, j+1 < 2^q → Below (inputs (no z j)) (inputs (yes z (j+1)))

variable {q : Nat} (r : Rows X I q)

def Fails (gs : List Gate) (i : Nat) (x : X) : Prop :=
  r.layer x ∧ answer gs (r.inputs x) i ≠ r.target x

theorem miss (gs : List Gate) (i : Nat) (few : count gs ≤ q) (z : I) :
    ∃ x, Fails r gs i x ∧ r.tag x = z := by
  apply Classical.byContradiction
  intro perfect
  have exactAt (x : X) (hx : r.layer x) (hz : r.tag x = z) :
      answer gs (r.inputs x) i = r.target x := by
    exact Classical.byContradiction fun ne => perfect ⟨x, ⟨hx, ne⟩, hz⟩
  have yesAt (j : Nat) (hj : j < 2^q) : answer gs (r.inputs (r.yes z j)) i = true := by
    obtain ⟨layer, out, tag⟩ := r.good z j hj
    exact (exactAt _ layer tag).trans out
  have noAt (j : Nat) (hj : j < 2^q) : answer gs (r.inputs (r.no z j)) i = false := by
    obtain ⟨layer, out, tag⟩ := r.bad z j hj
    exact (exactAt _ layer tag).trans out
  have drops (j : Nat) (hj : j < 2^q) :
      j+1 ≤ rank gs (r.inputs (r.no z j)) := by
    have lost := ordered gs i (r.down z j hj)
    rw [yesAt _ hj, noAt _ hj, Bool.toNat_true, Bool.toNat_false] at lost
    induction j with
    | zero => omega
    | succ j ih =>
      have prior : j < 2^q := by omega
      have old := ordered gs i (r.down z j prior)
      rw [yesAt _ prior, noAt _ prior, Bool.toNat_true, Bool.toNat_false] at old
      have raised := ordered gs i (r.up z j hj)
      rw [noAt _ prior, yesAt _ hj, Bool.toNat_true, Bool.toNat_false] at raised
      have prev := ih prior old
      omega
  have pos : 0 < 2^q := Nat.pow_pos (by decide)
  have need := drops (2^q-1) (by omega)
  have cap := bound gs (r.inputs (r.no z (2^q-1)))
  have := Nat.pow_le_pow_right (by decide : 0 < 2) few
  omega

/-- There is an injection from the tags to errors of the given reader. -/
theorem errors (gs : List Gate) (i : Nat) (few : count gs ≤ q) :
    ∃ f : I → X, (∀ z, Fails r gs i (f z)) ∧ (∀ a b, f a = f b → a = b) := by
  let f := fun z => Classical.choose (miss r gs i few z)
  have spec (z : I) : Fails r gs i (f z) ∧ r.tag (f z) = z :=
    Classical.choose_spec (miss r gs i few z)
  refine ⟨f, fun z => (spec z).1, ?_⟩
  intro a b eq
  exact (spec a).2.symm.trans ((congrArg r.tag eq).trans (spec b).2)

private theorem prefixCount (pre post : List Gate) (a : Nat) (b : Bool) :
    count (pre ++ Gate.inv a :: post) = count (pre ++ Gate.fixed b :: post) + 1 := by
  induction pre with
  | nil => rfl
  | cons g gs ih =>
    cases g <;> simp [count, ih]

/-- Replace one NOT output at all uses, keeping even the register indices
in the rest of the circuit unchanged. The error guarantee holds for either bit. -/
theorem stuck (pre post : List Gate) (a i : Nat) (b : Bool)
    (budget : count (pre ++ Gate.inv a :: post) = q+1) :
    ∃ f : I → X, (∀ z, Fails r (pre ++ Gate.fixed b :: post) i (f z)) ∧
      (∀ j k, f j = f k → j = k) := by
  apply errors
  have := prefixCount pre post a b
  omega

#print axioms bound
#print axioms ordered
#print axioms miss
#print axioms errors
#print axioms stuck
end OrbitReadout
