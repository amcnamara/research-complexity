import Std

/-! One sweep, least significant digit first. Read the same digit equation
    backwards for a borrow. The lists record the two sides of a local test. -/
namespace DigitCheck

def value (B : Nat) : List Nat → Nat
  | [] => 0
  | x :: xs => x + B * value B xs

def valid (B : Nat) (xs : List Nat) := ∀ x ∈ xs, x < B

inductive Sweep (B : Nat) : List Nat → List Nat → Bool → Bool → Prop
  | done (c : Bool) : Sweep B [] [] c c
  | digit {x y : Nat} {xs ys : List Nat} {c k out : Bool}
      (hx : x < B) (hy : y < B)
      (localEq : x + c.toNat = y + B * k.toNat)
      (rest : Sweep B xs ys k out) :
      Sweep B (x :: xs) (y :: ys) c out

variable {B : Nat} {xs ys zs : List Nat} {c out other : Bool}

theorem audit (s : Sweep B xs ys c out) :
    valid B xs ∧ valid B ys ∧ xs.length = ys.length ∧
    value B xs + c.toNat = value B ys + B^xs.length * out.toNat := by
  induction s with
  | done c => simp [value, valid]
  | @digit x y xs ys c k out hx hy localEq _ ih =>
    obtain ⟨vx, vy, len, eq⟩ := ih
    refine ⟨?_, ?_, by simp [len], ?_⟩
    · simpa [valid] using And.intro hx vx
    · simpa [valid] using And.intro hy vy
    have lifted := congrArg (B * ·) eq
    simp only [Nat.mul_add, ← Nat.mul_assoc] at lifted
    rw [value, value, List.length_cons, Nat.pow_succ']
    omega

theorem bounded (v : valid B xs) : value B xs < B ^ xs.length := by
  induction xs with
  | nil => simp [value]
  | cons x xs ih =>
    simp only [valid, List.forall_mem_cons] at v
    have lifted := Nat.mul_le_mul_left B (ih v.2)
    rw [Nat.mul_succ] at lifted
    rw [value, List.length_cons, Nat.pow_succ']
    omega

theorem fixedWidth (h : 0 < B) (vx : valid B xs) (vy : valid B ys)
    (len : xs.length = ys.length) (eq : value B xs = value B ys) : xs = ys := by
  induction xs generalizing ys with
  | nil => simpa using len.symm
  | cons x xs ih =>
    cases ys with
    | nil => simp at len
    | cons y ys =>
      simp only [valid, List.forall_mem_cons] at vx vy
      rw [value, value] at eq
      have first := congrArg (· % B) eq
      simp only [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt vx.1,
        Nat.mod_eq_of_lt vy.1] at first
      subst y
      have tail := Nat.eq_of_mul_eq_mul_left h (Nat.add_left_cancel eq)
      exact congrArg (x :: ·) (ih vx.2 vy.2 (by simpa using len) tail)

theorem carry (s : Sweep B xs ys true out) :
    (out = true ↔ value B xs + 1 = B^xs.length) ∧
    value B ys = (value B xs + 1) % (B^xs.length) := by
  obtain ⟨vx, vy, len, eq⟩ := audit s
  have old := bounded vx
  have new := bounded vy
  rw [← len] at new
  cases out <;> simp at eq ⊢
  · have same : value B xs + 1 = value B ys := by omega
    rw [same, Nat.mod_eq_of_lt new]
    omega
  · have wrap : value B xs + 1 = B ^ xs.length := by omega
    rw [wrap, Nat.mod_self]
    omega

theorem nextUnique (h : 0 < B) (s : Sweep B xs ys true out)
    (t : Sweep B xs zs true other) : ys = zs ∧ out = other := by
  have sa := audit s
  have ta := audit t
  refine ⟨fixedWidth h sa.2.1 ta.2.1 (sa.2.2.1.symm.trans ta.2.2.1)
    ((carry s).2.trans (carry t).2.symm), ?_⟩
  have eq := (carry s).1.trans (carry t).1.symm
  cases out <;> cases other <;> simp_all

theorem countdown (s : Sweep B ys xs true out) (pos : 0 < value B xs) :
    out = false ∧ value B ys + 1 = value B xs ∧
    (value B ys = 0 ↔ value B xs = 1) := by
  obtain ⟨v, _, _, eq⟩ := audit s
  have := bounded v
  cases out <;> simp at eq ⊢ <;> omega

theorem zeroTest (h : 0 < B) :
    value B ys = 0 ↔ ∀ y ∈ ys, y = 0 := by
  induction ys with
  | nil => simp [value]
  | cons y ys ih =>
    simp [value, Nat.mul_eq_zero, Nat.ne_of_gt h, ih]

/-- One decrement per sweep. No extra sweep after reaching zero. -/
inductive ToZero (B : Nat) : List Nat → Nat → Prop
  | finish {ds : List Nat} (zero : ∀ x ∈ ds, x = 0) : ToZero B ds 0
  | step {ds es : List Nat} {borrow : Bool} {n : Nat}
      (live : 0 < value B ds) (s : Sweep B es ds true borrow)
      (tail : ToZero B es n) : ToZero B ds (n+1)

theorem duration (h : 0 < B) {n : Nat} (run : ToZero B xs n) :
    n = value B xs := by
  induction run with
  | finish zero => exact ((zeroTest h).mpr zero).symm
  | step live s _ ih => rw [ih, (countdown s live).2.1]

#print axioms audit
#print axioms bounded
#print axioms fixedWidth
#print axioms carry
#print axioms nextUnique
#print axioms countdown
#print axioms zeroTest
#print axioms duration
end DigitCheck
