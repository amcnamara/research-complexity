import Std

namespace Price

/-- The size above the floor for p passing selectors includes any charges,
    failed selectors and duplicated addresses. -/
theorem budget (C d k m p n x extra : Nat)
    (length : k = d + m) (enough : k ≤ d + p)
    (cost : 2*C * 2^p + extra ≤ n+1)
    (size : n+1 = 2*C * 2^m + x)
    (narrow : x < 2*C * 2^m) : p = m ∧ extra ≤ x := by
  have eq : p = m := by
    by_cases larger : m+1 ≤ p
    · have h := Nat.mul_le_mul_left (2*C)
        (Nat.pow_le_pow_right (n := 2) (by decide) larger)
      rw [Nat.pow_succ, ← Nat.mul_assoc] at h
      omega
    · omega
  subst p
  omega

/-- A function giving a word along each matching edge makes the chosen
    targets injective, even if the same source has several possible targets. -/
theorem transfer {W V : Type} (target : W → V) (bits : V → W)
    (preserve : ∀ w, bits (target w) = w) :
    ∀ u v, target u = target v → u = v := by
  intro u v e
  calc
    u = bits (target u) := (preserve _).symm
    _ = bits (target v) := congrArg bits e
    _ = v := preserve _

/-- The two neighboring demands rule out a failed selector in every gap,
    including the external gaps where one of the demands is vacuous. -/
theorem noGap (m a j extra : Nat) (pos : 0 < a) (wide : a+a ≤ m)
    (cut : j ≤ m) (small : extra < 2^a)
    (forward : 0 < j → 2^j ≤ extra)
    (reverse : j < m → 2^(m-j) ≤ extra) : False := by
  by_cases far : a ≤ j
  · have h := Nat.pow_le_pow_right (n := 2) (by decide) far
    have := forward (by omega)
    omega
  · have h := Nat.pow_le_pow_right (n := 2) (by decide) (show a ≤ m-j by omega)
    have := reverse (by omega)
    omega

def total (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => total f n + f n

theorem dominates (f g : Nat → Nat) (n : Nat)
    (le : ∀ i, i < n → f i ≤ g i) : total f n ≤ total g n := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    simp only [total]
    exact Nat.add_le_add (ih fun i hi => le i (by omega)) (le n (by omega))

theorem intact (waste : Nat → Nat) (a extra : Nat)
    (paid : total waste (2^a) ≤ extra) (small : extra < 2^a) :
    ∃ i, i < 2^a ∧ waste i = 0 := by
  have unit : ∀ n, total (fun _ => 1) n = n := by
    intro n
    induction n with
    | zero => rfl
    | succ n ih => simp only [total, ih]
  apply Classical.byContradiction
  intro none
  have h := dominates (fun _ => 1) waste (2^a) (by
    intro i hi
    have ne : waste i ≠ 0 := fun z => none ⟨i,hi,z⟩
    change 1 ≤ waste i
    omega)
  rw [unit] at h
  omega

def charge (b : Nat → Bool) (i : Nat) : Nat := if b i then 2^i else 0

theorem price (b : Nat → Bool) (a : Nat) : total (charge b) a < 2^a := by
  induction a with
  | zero => simp [total]
  | succ a ih =>
    rw [total, Nat.pow_succ]
    unfold charge at *
    split <;> omega

/-- Used with number of P points at successive X_0 levels. -/
theorem affordable (b : Nat → Bool) (P : Nat → Nat) (a x : Nat)
    (prefixes : ∀ i, i < a → b i = true → 2^i ≤ P i) (paid : total P a ≤ x) :
    total (charge b) a ≤ x := by
  apply Nat.le_trans _ paid
  apply dominates
  intro i lt
  unfold charge
  split
  · exact prefixes i lt ‹_›
  · exact Nat.zero_le _

#print axioms budget
#print axioms transfer
#print axioms noGap
#print axioms intact
#print axioms price
#print axioms affordable
end Price
