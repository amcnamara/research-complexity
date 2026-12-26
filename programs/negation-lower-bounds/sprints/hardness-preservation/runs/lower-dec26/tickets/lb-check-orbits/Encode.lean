import Std

namespace OrbitEncode

/-! A semantic tree at one fixed raw input. The function following a node
takes the replacement OUTPUT of that NOT. Only one fixed branch is wired
per address. There is no need to construct the tree as a circuit. -/
inductive Trace : Nat → Type
  | out (f : Bool) : Trace 0
  | next {n} (b : Bool) (rest : Bool → Trace n) : Trace (n+1)

inductive Address : Nat → Type
  | parity (e : Bool) : Address 0
  | next {n} (a : Bool) (rest : Address n) : Address (n+1)

def Trace.score : {n : Nat} → Trace n → Nat
  | _, .out f => f.toNat
  | n+1, .next b rest => b.toNat * 2^(n+1) + (rest (!b)).score

def Address.value : {n : Nat} → Address n → Nat
  | _, .parity e => e.toNat
  | n+1, .next a rest => a.toNat * 2^(n+1) + rest.value

/-- Each guess wires one constant. Only AND and OR are used with input bits. -/
def frozen : {n : Nat} → Trace n → Address n → Bool
  | _, .out f, .parity e => if e then f else true
  | _, .next b tail, .next a bits =>
    let lower := frozen (tail (!a)) bits
    if a then b && lower else b || lower

variable {n : Nat}

theorem scoreBound (t : Trace n) : t.score < 2^(n+1) := by
  induction t with
  | out f => have := Bool.toNat_le f; simp only [Trace.score]; omega
  | @next n b rest ih =>
    have h := ih (!b)
    rw [Trace.score, Nat.pow_succ 2 (n+1)]
    cases b <;> simp only [Bool.toNat_true, Bool.toNat_false, Nat.one_mul, Nat.zero_mul] <;> omega

theorem addressBound (a : Address n) : a.value < 2^(n+1) := by
  induction a with
  | parity e => have := Bool.toNat_le e; simp only [Address.value]; omega
  | @next n a rest ih =>
    rw [Address.value, Nat.pow_succ 2 (n+1)]
    cases a <;> simp only [Bool.toNat_true, Bool.toNat_false, Nat.one_mul, Nat.zero_mul] <;> omega

theorem compareFrozen (t : Trace n) (addr : Address n) :
    frozen t addr = true ↔ addr.value ≤ t.score := by
  induction t with
  | out f =>
    cases addr with
    | parity e => cases e <;> cases f <;> decide
  | @next n b rest ih =>
    cases addr with
    | next a bits =>
      have h := scoreBound (rest (!b))
      have k := addressBound bits
      cases a <;> cases b <;>
        simp [frozen, Address.value, Trace.score, ih] at h k ⊢ <;> omega

/-- Each live flag is represented by its interval start. There is one
decision bit for the whole level. Pack the successive NOT inputs high first. -/
def decode (cut : Nat → Bool) : Nat → List Nat → Nat × Bool
  | 0, live => (0, live.any fun a => cut (2*a+1))
  | n+1, live =>
    let b := live.any fun a => cut (2*(a+2^n))
    let flags := live.flatMap fun a =>
      (if !b then [a] else []) ++ (if b then [a+2^n] else [])
    let z := decode cut n flags
    (b.toNat * 2^n + z.1, z.2)

theorem active (cut : Nat → Bool) (T : Nat) (f : Bool)
    (tests : ∀ a, cut a = true ↔ a ≤ 2*T + f.toNat)
    (p lo : Nat) (left : lo ≤ T) (right : T < lo+2^p) :
    decode cut p [lo] = (T-lo, f) := by
  induction p generalizing lo with
  | zero =>
    have e : lo = T := by simp at right; omega
    have final : cut (2*lo+1) = f := by
      have h := tests (2*lo+1)
      cases y : cut (2*lo+1) <;> cases f <;> simp_all <;> omega
    simp [decode, final]
    omega
  | succ p ih =>
    rw [Nat.pow_succ] at right
    have mid := tests (2*(lo+2^p))
    have h := Bool.toNat_le f
    cases bit : cut (2*(lo+2^p)) with
    | false =>
      have le : T < lo+2^p := by rw [bit] at mid; simp at mid; omega
      simp [decode, bit, ih lo left le]
    | true =>
      have ge : lo+2^p ≤ T := by rw [bit] at mid; simp at mid; omega
      have lt : T < lo+2^p+2^p := by omega
      simp [decode, bit, ih (lo+2^p) ge lt]
      omega

theorem transcript (cut : Nat → Bool) (T : Nat) (f : Bool)
    (tests : ∀ a, cut a = true ↔ a ≤ 2*T + f.toNat)
    (p : Nat) (capacity : T < 2^p) :
    decode cut p [0] = (T, f) := by
  simpa using active cut T f tests p 0 (Nat.zero_le T) (by omega)

#print axioms compareFrozen
#print axioms active
#print axioms transcript
end OrbitEncode
