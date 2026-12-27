import Std

/-!
Meaning of a letter for one selected singleton. Names are Bool. For a
quantified occurrence, its index, binder and matrix form the slot key.
The only keys read are those in the finite input formula. Slot values are
propositions here. Each is one bit in the finite graph calculation.
-/
namespace TwoNames

inductive Form where
  | eq (i j : Bool)
  | adj (i j : Bool)
  | mark (i : Bool)
  | neg (p : Form)
  | conj (p q : Form)
  | ex (index : Nat) (i : Bool) (matrix : Form)

open Form
variable {V : Type}

abbrev Env (V : Type) := Bool → V
abbrev Bits (V : Type) := V → Nat → Bool → Form → Prop

def assign (i : Bool) (x y : V) : Env V := fun j => if j = i then y else x

def free : Form → Bool → Bool
  | .eq i j, k | .adj i j, k => (i == k) || (j == k)
  | .mark i, k => i == k
  | .neg p, k => free p k
  | .conj p q, k => free p k || free q k
  | .ex _ i p, k => (i != k) && free p k

variable (E : V → V → Prop) (F : V → Prop)

def sem : Form → Env V → Prop
  | .eq i j, a => a i = a j
  | .adj i j, a => E (a i) (a j)
  | .mark i, a => F (a i)
  | .neg p, a => ¬sem p a
  | .conj p q, a => sem p a ∧ sem q a
  | .ex _ i p, a => ∃ y, sem p (fun j => if j = i then y else a j)

theorem locality (p : Form) (a b : Env V)
    (h : ∀ j, free p j = true → a j = b j) : sem E F p a ↔ sem E F p b := by
  induction p generalizing a b with
  | eq i j =>
    simp only [sem, h i (by simp [free]), h j (by simp [free])]
  | adj i j =>
    simp only [sem, h i (by simp [free]), h j (by simp [free])]
  | mark i => simp only [sem, h i (by simp [free])]
  | neg p ih => exact not_congr (ih a b h)
  | conj p q hp hq =>
    exact and_congr (hp _ _ fun j hj => h j (by simp [free, hj]))
      (hq _ _ fun j hj => h j (by simp [free, hj]))
  | ex n i p ih =>
    apply exists_congr
    intro y
    apply ih
    intro j hj
    by_cases e : j = i
    · simp [e]
    · simp only [if_neg e]
      exact h j (by simp [free, Ne.symm e, hj])

-- Read closed occurrences at the source, open ones at their free name.
def owner (p : Form) (i : Bool) (src : V) (a : Env V) : V :=
  if free p (!i) then a (!i) else src

theorem bindStep (n : Nat) (i : Bool) (p : Form) (src : V) (a : Env V) :
    (∃ y, sem E F p (assign i (owner p i src a) y)) ↔ sem E F (.ex n i p) a := by
  apply exists_congr
  intro y
  apply locality
  intro j hj
  cases i <;> cases j <;> simp [assign, owner, hj]

variable (L : Bits V)

-- No recursion below an existential when consulting a letter.
def read : Form → V → Env V → Prop
  | .eq i j, _, a => a i = a j
  | .adj i j, _, a => E (a i) (a j)
  | .mark i, _, a => F (a i)
  | .neg p, x, a => ¬read p x a
  | .conj p q, x, a => read p x a ∧ read q x a
  | .ex n i p, x, a => L (owner p i x a) n i p

-- Equivalence combines existential coverage for true bits with exclusion
-- of every witness for false bits. The target may also equal the source.
def checked : Form → Prop
  | .eq _ _ | .adj _ _ | .mark _ => True
  | .neg p => checked p
  | .conj p q => checked p ∧ checked q
  | .ex n i p => checked p ∧
      ∀ x, L x n i p ↔ ∃ y, read E F L p x (assign i x y)

theorem sound (p : Form) (ok : checked E F L p) (x : V) (a : Env V) :
    read E F L p x a ↔ sem E F p a := by
  induction p generalizing x a with
  | eq | adj | mark => exact Iff.rfl
  | neg p ih => exact not_congr (ih ok x a)
  | conj p q hp hq =>
    rw [checked] at ok
    exact and_congr (hp ok.1 x a) (hq ok.2 x a)
  | ex n i p ih =>
    rw [checked] at ok
    rw [read, ok.2, ← bindStep E F n i p x a]
    exact exists_congr fun _ => ih ok.1 _ _

def actual : Bits V := fun x _ i p => ∃ y, sem E F p (assign i x y)

theorem complete (p : Form) : checked E F (actual E F) p := by
  induction p with
  | eq | adj | mark => trivial
  | neg p ih => exact ih
  | conj p q hp hq => exact ⟨hp,hq⟩
  | ex n i p ih =>
    rw [checked]
    exact ⟨ih, fun _ => exists_congr fun _ => (sound E F _ p ih _ _).symm⟩

-- Reduce a matrix to two letters, equality and one undirected edge bit.
-- Here false denotes the source and true denotes the target.
def table (same edge : Prop) (flags : Bool → Prop) (slots : Bits Bool) :
    Form → Env Bool → Prop
  | .eq i j, a => a i = a j ∨ same
  | .adj i j, a => a i ≠ a j ∧ edge
  | .mark i, a => flags (a i)
  | .neg p, a => ¬table same edge flags slots p a
  | .conj p q, a => table same edge flags slots p a ∧ table same edge flags slots q a
  | .ex n i p, a => slots (owner p i false a) n i p

theorem pairRead (loop : ∀ x, ¬E x x) (sym : ∀ x y, E x y ↔ E y x)
    (v : Bool → V) (p : Form) (a : Env Bool) :
    table (v false = v true) (E (v false) (v true)) (F ∘ v) (L ∘ v) p a ↔
      read E F L p (v false) (v ∘ a) := by
  induction p with
  | eq i j =>
    simp only [table, read, Function.comp_apply]
    cases a i <;> cases a j <;> simp [eq_comm]
  | adj i j =>
    simp only [table, read, Function.comp_apply]
    cases a i <;> cases a j <;> simp [loop, sym (v true) (v false)]
  | mark => exact Iff.rfl
  | neg p ih => exact not_congr ih
  | conj p q hp hq => exact and_congr hp hq
  | ex n i p =>
    simp only [table, read, Function.comp_apply, owner]
    split <;> exact Iff.rfl

-- Any dummy environment suffices at the outer sentence.
theorem closed (p : Form) (sentence : ∀ j, free p j = false)
    (ok : checked E F L p) (x : V) (a : Env V) :
    read E F L p x (fun _ => x) ↔ sem E F p a := by
  apply (sound E F L p ok x _).trans
  exact locality E F p _ _ (fun j h => by simp [sentence] at h)

#print axioms pairRead
#print axioms sound
#print axioms complete
#print axioms closed
end TwoNames
