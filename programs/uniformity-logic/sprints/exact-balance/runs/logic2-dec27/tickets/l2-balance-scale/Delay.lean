import Mathlib.Data.Nat.Basic

/-! One block for a selected legal old edge, on its auxiliary tape.
The head is at the first cell of the right list except in 'back' and
'clear', where it is at the first cell of the reversed left list. -/
namespace BlankDelay

inductive Letter where
  | zero | one | mark

inductive Phase where
  | fire (width : ℕ) | fill (leftToSkip : ℕ) | back | carry | clear | done

open Letter Phase

abbrev Tape := List Letter
abbrev Config := Phase × Tape × Tape

/-- One transition. No lookup into an integer counter occurs here.
The natural numbers on fire and fill are labels of control states. -/
def tick : Config → Option Config
  | (fire k, l, zero :: r) => some (fill k, mark :: l, r)
  | (fill (n+1), l, zero :: r) => some (fill n, zero :: l, r)
  | (fill 0, l, zero :: r) => some (back, l, mark :: r)
  | (back, zero :: l, r) => some (back, l, zero :: r)
  | (back, mark :: l, r) => some (carry, mark :: l, r)
  | (carry, l, one :: r) => some (carry, zero :: l, r)
  | (carry, l, zero :: r) => some (back, l, one :: r)
  | (carry, l, mark :: r) => some (clear, l, zero :: r)
  | (clear, zero :: l, r) => some (clear, l, zero :: r)
  | (clear, mark :: l, r) => some (done, l, zero :: r)
  | _ => none

def run : ℕ → Config → Option Config
  | 0, x => some x
  | n+1, x => (tick x).bind (run n)

def Path (n : ℕ) (x y : Config) : Prop := run n x = some y

private theorem join {n m : ℕ} {x y z : Config}
    (a : Path n x y) (b : Path m y z) : Path (n+m) x z := by
  induction n generalizing x with
  | zero =>
    have h : x = y := Option.some.inj a
    rw [Nat.zero_add, h]
    exact b
  | succ n ih =>
    rw [Nat.succ_add]
    unfold Path at a ⊢
    rw [run] at a ⊢
    cases ht : tick x with
    | none => simp [ht] at a
    | some t =>
      rw [ht] at a
      exact ih a

def pad : ℕ → Tape → Tape
  | 0, r => r
  | n+1, r => zero :: pad n r

private lemma push (n : ℕ) (r : Tape) : pad n (zero :: r) = pad (n+1) r := by
  induction n with
  | zero => rfl
  | succ n ih => exact congrArg (List.cons zero) ih

private lemma filling (n : ℕ) (l r : Tape) :
    Path n (fill n, l, pad n r) (fill 0, pad n l, r) := by
  induction n generalizing l with
  | zero => rfl
  | succ n ih =>
    have h := ih (zero :: l)
    rw [push] at h
    exact h

private lemma returning (n : ℕ) (r : Tape) :
    Path (n+1) (back, pad n [mark], r) (carry, [mark], pad n r) := by
  induction n generalizing r with
  | zero => rfl
  | succ n ih =>
    have h := ih (zero :: r)
    rw [push] at h
    exact h

private lemma cleaning (n : ℕ) (r : Tape) :
    Path (n+1) (clear, pad n [mark], r) (done, [], zero :: pad n r) := by
  induction n generalizing r with
  | zero => rfl
  | succ n ih =>
    have h := ih (zero :: r)
    rw [push] at h
    exact h

def cost : ℕ → ℕ
  | 0 => 0
  | k+1 => cost k + 1 + (k+1) + cost k + 1

/-- First carry reaching the suffix, with all lower digits reset. -/
theorem traverse (k : ℕ) (r : Tape) :
    Path (cost k) (carry, [mark], pad k r) (carry, pad k [mark], r) := by
  induction k generalizing r with
  | zero => rfl
  | succ k ih =>
    have h := ih (zero :: r)
    rw [push] at h
    have put : Path 1 (carry, pad k [mark], zero :: r)
        (back, pad k [mark], one :: r) := by rfl
    have pass : Path 1 (carry, pad k [mark], one :: r)
        (carry, pad (k+1) [mark], r) := by rfl
    exact join (join (join (join h put) (returning k _)) (ih (one :: r))) pass

theorem costFormula (k : ℕ) : cost k + k + 4 = 4 * 2^k := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [cost, Nat.pow_succ]
    omega

def ticks (k : ℕ) := 4 * 2^k + 2*k + 1

def start (k : ℕ) : Config := (fire k, [], pad (k+2) [])
def finish (k : ℕ) : Config := (done, [], pad (k+2) [])

theorem reset (k : ℕ) : Path (ticks k) (start k) (finish k) := by
  have first : Path 1 (start k) (fill k, [mark], pad k [zero]) := by
    rw [show [zero] = zero :: ([] : Tape) from rfl, push]
    rfl
  have endMark : Path 1 (fill 0, pad k [mark], [zero])
      (back, pad k [mark], [mark]) := by rfl
  have endCount : Path 1 (carry, pad k [mark], [mark])
      (clear, pad k [mark], [zero]) := by rfl
  have h := join (join (join (join (join (join first (filling k [mark] [zero]))
      endMark) (returning k _)) (traverse k _)) endCount) (cleaning k _)
  rw [show ticks k = 1+k+1+(k+1)+cost k+1+(k+1) by
        unfold ticks; have := costFormula k; omega]
  rw [push] at h
  exact h

private lemma doneUnique {x : Config} {a b : ℕ} {l r l' r' : Tape}
    (h : Path a x (done, l, r)) (g : Path b x (done, l', r')) : a = b := by
  induction a generalizing x b with
  | zero =>
    have e : x = (done, l, r) := Option.some.inj h
    subst x
    cases b with
    | zero => rfl
    | succ n => simp [Path, run, tick] at g
  | succ n ih =>
    cases b with
    | zero =>
      have e : x = (done, l', r') := Option.some.inj g
      subst x
      simp [Path, run, tick] at h
    | succ m =>
      unfold Path at h g
      rw [run] at h g
      cases ht : tick x with
      | none => simp [ht] at h
      | some t =>
        rw [ht] at h g
        exact congrArg Nat.succ (ih h g)

theorem firstExit {k n : ℕ} {l r : Tape} (h : Path n (start k) (done, l, r)) :
    n = ticks k ∧ (done, l, r) = finish k := by
  have eq := doneUnique h (reset k)
  subst n
  exact ⟨rfl, Option.some.inj (Eq.trans h.symm (reset k))⟩

#print axioms traverse
#print axioms reset
#print axioms firstExit
end BlankDelay
