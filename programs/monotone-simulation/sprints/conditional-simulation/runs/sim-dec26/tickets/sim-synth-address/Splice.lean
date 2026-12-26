import Std

/- One fixed data point. A fork carries the bit entering the next NOT.
   Its child is indexed by the wire *replacing* that NOT, including when
   that wire is wrong. This tree records evaluations, never a size cost. -/
namespace Splice

inductive Trace : Nat → Type
  | leaf (answer : Bool) : Trace 0
  | fork {n : Nat} (p : Bool) (next : Bool → Trace n) : Trace (n+1)

def rank : {n : Nat} → Trace n → Nat
  | 0, .leaf _ => 0
  | n+1, .fork p next => (if p then 2^n else 0) + rank (next (!p))

def bit : {n : Nat} → Trace n → Bool
  | 0, .leaf a => a
  | _+1, .fork p next => bit (next (!p))

theorem bounded {n} (x : Trace n) : rank x < 2^n := by
  induction x with
  | leaf => decide +revert
  | @fork n p next ih =>
    have := ih (!p)
    rw [rank, Nat.pow_succ]
    split <;> omega

def maj (p z u : Bool) : Bool := (p && z) || ((p || z) && u)

def scan : {n : Nat} → Trace n → Nat → Nat → Bool → Bool
  | 0, .leaf a, base, l, e =>
    decide (l < base) || (decide (l ≤ base) && (e || a))
  | n+1, .fork p next, base, l, e =>
    let z := decide (l < base + 2^n)
    maj p z (scan (next z) (base + (if p then 2^n else 0)) l e)

-- At the top base = r. In a recursive call it includes the earlier p weights.
theorem shifted {n} (x : Trace n) (base l : Nat) (e : Bool) :
    scan x base l e = true ↔ 2*l + (!e).toNat ≤ 2*(base + rank x) + (bit x).toNat := by
  induction x generalizing base with
  | leaf a =>
    cases a <;> cases e <;> simp [scan, bit, rank] <;> omega
  | @fork n p next ih =>
    have small : (!e).toNat ≤ 1 := by cases e <;> decide
    cases p with
    | false =>
      have h := bounded (next true)
      have hbit : (bit (next true)).toNat ≤ 1 := by cases bit (next true) <;> decide
      by_cases test : l < base + 2^n
      · simpa [scan, maj, test, rank, bit] using ih true base
      · simp [scan, maj, test, rank, bit]
        omega
    | true =>
      by_cases test : l < base + 2^n
      · simp [scan, maj, test, rank, bit]
        omega
      · simpa [scan, maj, test, rank, bit, Nat.add_assoc] using ih false (base + 2^n)

-- Lower positions contribute c units before the next W bit.
theorem carry (c k : Nat) (w : Bool) :
    k ≤ (c + w.toNat) / 2 ↔ 2*k ≤ c ∨ (w = true ∧ 2*k ≤ c+1) := by
  cases w <;> simp <;> omega

-- a counts higher units of W and the exposed p's, b is the overflow target.
theorem demand (a b k : Nat) (p w : Bool) :
    2*b ≤ 2*a + k + p.toNat + w.toNat ↔
    b ≤ a + k/2 ∨
    ((if k % 2 = 1 then w || p else w && p) = true ∧ b ≤ a + k/2 + 1) := by
  cases w <;> cases p <;> split <;> simp <;> omega

-- Combining a monotone threshold table with a unary input. The two adjacent
-- offsets at layer zero implement the strict and weak tests.
theorem combine (l h c L b : Nat) (hc : c ≤ L) :
    (∃ k, k ≤ L ∧ k ≤ c ∧ l ≤ h + k + b) ↔ l ≤ h + c + b := by
  constructor
  · rintro ⟨k, _, bound, test⟩
    omega
  · intro test
    exact ⟨c, hc, Nat.le_refl _, test⟩

-- No assumption on either branch at an incorrect rank.
theorem select (l h r K : Nat) (hr : r < K) (eq : h + r = l) (P : Nat → Bool) :
    (∃ i, i < K ∧ i ≤ r ∧ l ≤ h + i ∧ P i = true) ↔ P r = true := by
  constructor
  · rintro ⟨i, _, low, high, yes⟩
    have : i = r := by omega
    exact this ▸ yes
  · intro yes
    exact ⟨r, hr, Nat.le_refl _, Nat.le_of_eq eq.symm, yes⟩

#print axioms shifted
#print axioms carry
#print axioms demand
#print axioms combine
#print axioms select
end Splice
