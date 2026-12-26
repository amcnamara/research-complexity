import Std

/- Fix a raw input. The source determines the wire entering the next NOT
   as a function of the preceding replacement outputs, latest first.
   After q such steps, ask returns the source output. This is a semantics
   of one graph evaluation, not an expansion into distinct subcircuits. -/
namespace RunRead

abbrev Source := List Bool → Bool

def pair (ask : Source) : Nat → List Bool → Nat
  | 0, xs => (ask xs).toNat
  | n+1, xs =>
    (if ask xs then 2^(n+1) else 0) + pair ask n ((!ask xs) :: xs)

theorem small (ask : Source) (n : Nat) (xs : List Bool) :
    pair ask n xs < 2^(n+1) := by
  induction n generalizing xs with
  | zero => cases h : ask xs <;> simp [pair, h]
  | succ n ih =>
    have bound := ih ((!ask xs) :: xs)
    rw [pair, Nat.pow_succ 2 (n+1)]
    split <;> omega

-- z is one *supplied* complemented address bit. All address arithmetic
-- here just denotes the next bit of a fixed table entry.
def probe (ask : Source) : Nat → List Bool → Nat → Bool
  | 0, xs, b => (ask xs) || decide (b = 0)
  | n+1, xs, b =>
    let p := ask xs
    let z := decide (b < 2^(n+1))
    let y := probe ask n (z :: xs) (if z then b else b - 2^(n+1))
    (p && z) || ((p || z) && y)

theorem probeSpec (ask : Source) (q : Nat) (xs : List Bool) (b : Nat)
    (inRange : b < 2^(q+1)) : probe ask q xs b = true ↔ b ≤ pair ask q xs := by
  induction q generalizing xs b with
  | zero =>
    change b < 2 at inRange
    cases h : ask xs <;> simp [probe, pair, h] <;> omega
  | succ n ih =>
    rw [Nat.pow_succ 2 (n+1)] at inRange
    cases h : ask xs <;> by_cases z : b < 2^(n+1)
    · simpa [probe, pair, h, z] using ih (true :: xs) b z
    · have := small ask n (true :: xs)
      simp [probe, pair, h, z]
      omega
    · simp [probe, pair, h, z]
      omega
    · have r := ih (false :: xs) (b - 2^(n+1)) (by omega)
      simp [probe, pair, h, z, r]
      omega

def hit (ask : Source) (q b : Nat) :=
  decide (b < 2^(q+1)) && probe ask q [] b

theorem hitSpec (ask : Source) (q b : Nat) :
    hit ask q b = true ↔ b ≤ pair ask q [] := by
  by_cases h : b < 2^(q+1)
  · simp [hit, h, probeSpec ask q [] b h]
  · have := small ask q []
    simp [hit, h]
    omega

-- The predicate denoted by a column of the lookup table. The active
-- prefix lo is unique, so every column can be a disjunction of flags.
theorem select (live : Nat → Prop) (column : Nat → Bool) (lo : Nat)
    (hot : ∀ a, live a ↔ a = lo) :
    (∃ a, live a ∧ column a = true) ↔ column lo = true := by
  simp [hot]

-- Record the next NOT input at its binary weight. The two child flags
-- are obtained by AND with bit and !bit respectively.
def play (cut : Nat → Bool) : Nat → Nat → Nat × Bool
  | 0, a => (0, cut (2*a+1))
  | h+1, a =>
    let bit := cut (2*(a + 2^h))
    let w := if bit then 2^h else 0
    let tail := play cut h (a + w)
    (w + tail.1, tail.2)

theorem playSpec (cut : Nat → Bool) (t : Nat) (f : Bool)
    (ok : ∀ s, cut s = true ↔ s ≤ 2*t + f.toNat) (h a : Nat)
    (lo : a ≤ t) (hi : t < a + 2^h) :
    (play cut h a).1 + a = t ∧ (play cut h a).2 = f := by
  induction h generalizing a with
  | zero =>
    simp only [Nat.pow_zero] at hi
    have eq : a = t := by omega
    subst a
    have b := ok (2*t+1)
    simp only [play, Nat.zero_add, true_and]
    cases f <;> cases c : cut (2*t+1) <;> simp [c] at b ⊢ <;> omega
  | succ h ih =>
    rw [Nat.pow_succ] at hi
    have b := ok (2*(a + 2^h))
    have smallBit : f.toNat ≤ 1 := by cases f <;> decide
    cases c : cut (2*(a + 2^h)) with
    | false =>
      simp [c] at b
      simpa [play, c] using ih a lo (by omega)
    | true =>
      simp [c] at b
      have answer := ih (a + 2^h) (by omega) (by omega)
      simp [play, c]
      exact ⟨by omega, answer.2⟩

theorem transcript (cut : Nat → Bool) (t p : Nat) (f : Bool)
    (ok : ∀ s, cut s = true ↔ s ≤ 2*t + f.toNat) (ht : t < 2^p) :
    play cut p 0 = (t, f) := by
  have ans := playSpec cut t f ok p 0 (Nat.zero_le _) (by omega)
  exact Prod.ext (by simpa using ans.1) ans.2

def entries : Nat → Nat
  | 0 => 1
  | p+1 => entries p + 2^(p+1)

theorem nodes (p : Nat) : entries p + 1 = 2 * 2^p := by
  induction p with
  | zero => rfl
  | succ p ih => rw [entries, Nat.pow_succ]; omega

theorem lookupCost (p M q : Nat) (room : 2^p ≤ 2*M) :
    (q+2) * entries p + 2 * 2^p ≤ (q+3) * (4*M) := by
  have rows : entries p ≤ 4*M := by have := nodes p; omega
  have upper := Nat.mul_le_mul_left (q+2) rows
  rw [show q+3 = q+2+1 from rfl, Nat.succ_mul (q+2) (4*M)]
  omega

#print axioms hitSpec
#print axioms select
#print axioms transcript
#print axioms lookupCost
end RunRead
