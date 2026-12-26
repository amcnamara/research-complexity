import Std

/- Freeze a data input. The wire entering the next NOT is a function of the
   history of replacement outputs, most recent first. At length q, ask
   returns the source output. No constraint is imposed on wrong histories. -/
namespace Unwind

abbrev Rule := Nat → Nat → Bool → Bool

def actual : Rule := fun _ _ p => !p
def splice (l : Nat) : Rule := fun a u _ => decide (l < a + u)

def run (ask : List Bool → Bool) (rule : Rule) :
    Nat → List Bool → Nat → Nat × Bool
  | 0, xs, a => (a, ask xs)
  | n+1, xs, a =>
    let p := ask xs
    run ask rule n (rule a (2^n) p :: xs) (if p then a + 2^n else a)

theorem bounds (ask rule n xs a) :
    a ≤ (run ask rule n xs a).1 ∧ (run ask rule n xs a).1 < a + 2^n := by
  induction n generalizing xs a with
  | zero => simp [run]
  | succ n ih =>
    have h := ih (rule a (2^n) (ask xs) :: xs) (if ask xs then a + 2^n else a)
    simp only [run, Nat.pow_succ]
    cases hp : ask xs <;> simp [hp] at h ⊢ <;> omega

-- The altered *total* has the correct strict sign even with a corrupt tail.
-- If the totals can tie the cut, the entire evaluations agree.
def safe (l : Nat) (t s : Nat × Bool) : Prop :=
  t = s ∨ (t.1 < l ∧ s.1 < l) ∨ (l < t.1 ∧ l < s.1)

theorem sameSide (ask l n xs a) :
    safe l (run ask actual n xs a) (run ask (splice l) n xs a) := by
  induction n generalizing xs a with
  | zero => exact Or.inl rfl
  | succ n ih =>
    cases p : ask xs <;> by_cases h : l < a + 2^n
    · simpa [run, p, actual, splice, h] using ih (true :: xs) a
    · right
      left
      have h₁ := bounds ask actual n (true :: xs) a
      have h₂ := bounds ask (splice l) n (false :: xs) a
      simp only [run, p, Bool.false_eq_true, if_false]
      have e : splice l a (2^n) false = false := by simp [splice, h]
      rw [e, show actual a (2^n) false = true from rfl]
      omega
    · right
      right
      have h₁ := bounds ask actual n (false :: xs) (a + 2^n)
      have h₂ := bounds ask (splice l) n (true :: xs) (a + 2^n)
      simp only [run, p, if_true]
      have e : splice l a (2^n) true = true := by simp [splice, h]
      rw [e, show actual a (2^n) true = false from rfl]
      omega
    · simpa [run, p, actual, splice, h] using ih (false :: xs) (a + 2^n)

-- A separate terminal implementation. A bit pair at a wrong slot can
-- be arbitrary. A ballot may be any function of the slot and leaf bit.
def terminal (K r l : Nat) (e : Bool) (vote : Nat → Bool → Bool) (s : Nat × Bool) : Prop :=
  ∃ i, i < K ∧ i ≤ r ∧
    (l + r < s.1 + i ∨ (l + r ≤ s.1 + i ∧ (e = true ∨ vote i s.2 = true)))

theorem compareAll (ask l q r K) (hr : r < K) (e : Bool) (vote : Nat → Bool → Bool) :
    let t := run ask actual q [] r
    terminal K r l e vote (run ask (splice l) q [] r) ↔
      2*l + (!e).toNat ≤ 2*t.1 + (vote r t.2).toNat := by
  let t := run ask actual q [] r
  let s := run ask (splice l) q [] r
  change terminal K r l e vote s ↔ 2*l + (!e).toNat ≤ 2*t.1 + (vote r t.2).toNat
  have sign : safe l t s := sameSide ask l q [] r
  have hbit (b : Bool) : b.toNat ≤ 1 := by cases b <;> decide
  have h₁ := hbit (!e)
  have h₂ := hbit (vote r t.2)
  have tie : e = true ∨ vote r t.2 = true ↔ (!e).toNat ≤ (vote r t.2).toNat := by
    cases e <;> cases vote r t.2 <;> decide
  constructor
  · rintro ⟨i, _, hi, cut⟩
    by_cases eq : i = r
    · subst i
      rcases sign with eq | h | h
      · rw [← eq, tie] at cut
        omega
      · omega
      · omega
    · rcases sign with eq' | h | h
      · rw [← eq'] at cut
        omega
      · omega
      · omega
  · intro ok
    refine ⟨r, hr, Nat.le_refl r, ?_⟩
    rcases sign with eq | h | h
    · rw [← eq, tie]
      omega
    · omega
    · omega

-- Query with the next address bit 0, all remaining bits 1. Store both the
-- value entering the next NOT and the address updated by the NOT output.
def read (cut : Nat → Bool) : Nat → Nat → Nat × Nat
  | 0, a => (0, a)
  | b+1, a =>
    let v := cut (a + 2^b - 1)
    let tail := read cut b (if !v then a + 2^b else a)
    ((if v then 2^b else 0) + tail.1, tail.2)

theorem readBits (cut : Nat → Bool) (M s b a : Nat)
    (contract : ∀ w, w < M → (cut w = true ↔ M ≤ s + w + 1))
    (room : a + 2^b ≤ M) (lo : s + a < M) (hi : M ≤ s + a + 2^b) :
    (read cut b a).1 + M = s + a + 2^b ∧ (read cut b a).2 + s + 1 = M := by
  induction b generalizing a with
  | zero =>
    simp only [read, Nat.pow_zero]
    omega
  | succ b ih =>
    rw [Nat.pow_succ] at room hi ⊢
    have unit : 0 < 2^b := Nat.pow_pos (by decide)
    have c := contract (a + 2^b - 1) (by omega)
    cases test : cut (a + 2^b - 1) with
    | false =>
      have no : ¬ M ≤ s + (a + 2^b - 1) + 1 := by
        intro ge
        exact Bool.false_ne_true (test.symm.trans (c.mpr ge))
      have h := ih (a + 2^b) (by omega) (by omega) (by omega)
      simp [read, test]
      omega
    | true =>
      have yes := c.mp test
      have h := ih a (by omega) (by omega) (by omega)
      simp [read, test]
      omega

theorem transcript (cut : Nat → Bool) (d s : Nat) (hs : s < 2^d)
    (contract : ∀ w, w < 2^d → (cut w = true ↔ 2^d ≤ s + w + 1)) :
    read cut d 0 = (s, 2^d - 1 - s) := by
  have h := readBits cut (2^d) s d 0 contract (by omega) (by omega) (by omega)
  apply Prod.ext <;> simp only <;> omega

-- At each layer the low row has indices through N, the high row through N+1.
-- Even computing a trial at every padding position fits this envelope.
def cost : Nat → Nat → Nat
  | 0, _ => 0
  | b+1, N => 2*((N+1)/2) + 3*(N+2) + 5*(N+1) + cost b ((N+1)/2)

theorem budget (b N : Nat) : cost b N ≤ 18*N + 21*b := by
  induction b generalizing N with
  | zero => simp [cost]
  | succ b ih =>
    have h := ih ((N+1)/2)
    rw [cost]
    omega

theorem price (S d q K : Nat) (hK : 1 ≤ K) (hq : q ≤ d) :
    S - q + cost d (K-1) + 4*q + 8*K + 7 ≤ S + 40*(K+d) ∧
    S - q + cost d (K-1) + 9*K ≤ S + 40*(K+d) := by
  have h := budget d (K-1)
  omega

-- Use any integer upper bound cap with cap * D ≥ B*m.
theorem slots (B m D cap : Nat) (hB : 0 < B) (hm : 0 < m)
    (bound : B*m ≤ cap*D) : B*((m-1)/D)+1 ≤ cap := by
  have hu : ((m-1)/D)*D < m := by
    have h := Nat.div_mul_le_self (m-1) D
    omega
  have h := Nat.mul_lt_mul_of_pos_left hu hB
  rw [← Nat.mul_assoc] at h
  have lt : B*((m-1)/D)*D < cap*D := Nat.lt_of_lt_of_le h bound
  exact Nat.succ_le_of_lt (Nat.lt_of_mul_lt_mul_right lt)

#print axioms sameSide
#print axioms compareAll
#print axioms transcript
#print axioms price
#print axioms slots
end Unwind
