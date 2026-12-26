import Std

namespace RunCarry

-- One extra unary cut is allocated when adding a bit.
theorem update (c k : Nat) (b : Bool) :
    (k+1 ≤ c + b.toNat) ↔ (k+1 ≤ c ∨ (b = true ∧ k ≤ c)) := by
  cases b <;> simp <;> omega

-- c starts in unary. w and h are supplied words, i is a wired offset.
-- Add the low bits and retain even cuts, then repeat on shorter words.
def carry : Nat → Nat → Nat → Nat → Nat → Nat
  | 0, c, _, _, _ => c
  | d+1, c, w, h, i =>
      carry d ((c + w%2 + h%2 + i%2)/2) (w/2) (h/2) (i/2)

theorem overflow (d c w h i : Nat)
    (hw : w < 2^d) (hh : h < 2^d) (hi : i < 2^d) :
    1 ≤ carry d c w h i ↔ 2^d ≤ c+w+h+i := by
  induction d generalizing c w h i with
  | zero =>
    simp only [carry, Nat.pow_zero] at *
    omega
  | succ d ih =>
    rw [Nat.pow_succ] at hw hh hi ⊢
    rw [carry, ih _ _ _ _ (by omega) (by omega) (by omega)]
    omega

def cost : Nat → Nat → Nat
  | 0, _ => 0
  | d+1, n => 4*n + 6 + cost d ((n+3)/2)

theorem budget (d n : Nat) : cost d n ≤ 8*n + 18*d := by
  induction d generalizing n with
  | zero => simp [cost]
  | succ d ih =>
    have := ih ((n+3)/2)
    rw [cost]
    omega

-- At fixed raw inputs the next source bit depends on the already
-- replaced outputs, latest first. a includes the unary rank. Passing
-- a+2^j to the replacement denotes the prospective cutoff, independent
-- of the current bit.
abbrev Source := List Bool → Bool
abbrev Rule := Bool → Nat → Bool
def honest : Rule := fun bit _ => !bit
def trial (ell : Nat) : Rule := fun _ threshold => decide (ell < threshold)

def read (ask : Source) (rule : Rule) : Nat → List Bool → Nat → Nat × Bool
  | 0, xs, a => (a, ask xs)
  | j+1, xs, a =>
    let bit := ask xs
    let z := rule bit (a + 2^j)
    read ask rule j (z :: xs) (if bit then a + 2^j else a)

theorem interval (ask : Source) (rule : Rule) (p : Nat) (xs : List Bool) (a : Nat) :
    a ≤ (read ask rule p xs a).1 ∧ (read ask rule p xs a).1 < a + 2^p := by
  induction p generalizing xs a with
  | zero => simp [read]
  | succ p ih =>
    rw [Nat.pow_succ]
    cases e : ask xs with
    | false =>
      have := ih (rule false (a+2^p) :: xs) a
      simp only [read, e, Bool.false_eq_true, ↓reduceIte]
      omega
    | true =>
      have := ih (rule true (a+2^p) :: xs) (a+2^p)
      simp only [read, e, ↓reduceIte]
      omega

def agree (ell : Nat) (x y : Nat × Bool) : Prop :=
  x = y ∨ (x.1 < ell ∧ y.1 < ell) ∨ (ell < x.1 ∧ ell < y.1)

theorem firstError (ask : Source) (ell p : Nat) (xs : List Bool) (a : Nat) :
    agree ell (read ask honest p xs a) (read ask (trial ell) p xs a) := by
  induction p generalizing xs a with
  | zero => exact Or.inl rfl
  | succ p ih =>
    cases e : ask xs <;> by_cases z : ell < a + 2^p
    · simpa [read, e, honest, trial, z] using ih (true :: xs) a
    · refine Or.inr (Or.inl ?_)
      have h := interval ask honest p (true :: xs) a
      have k := interval ask (trial ell) p (false :: xs) a
      simp only [read, e, Bool.false_eq_true, ↓reduceIte]
      simpa [honest, trial, z] using
        And.intro (Nat.lt_of_lt_of_le h.2 (Nat.le_of_not_lt z)) (Nat.lt_of_lt_of_le k.2 (Nat.le_of_not_lt z))
    · refine Or.inr (Or.inr ?_)
      have h := interval ask honest p (false :: xs) (a+2^p)
      have k := interval ask (trial ell) p (true :: xs) (a+2^p)
      simp only [read, e, ↓reduceIte]
      simpa [honest, trial, z] using
        And.intro (Nat.lt_of_lt_of_le z h.1) (Nat.lt_of_lt_of_le z k.1)
    · simpa [read, e, honest, trial, z] using ih (false :: xs) (a+2^p)

-- The altered rank need not lie below the power of two. Test an
-- inequality on the sum, allowing multiple carries above the top.
theorem recover (x y : Nat × Bool) (ell w cap : Nat)
    (addr : w + ell + 1 = cap) (ok : agree ell x y) :
    (cap ≤ y.1 + 1 + w ↔ ell ≤ x.1) ∧ (x.1 = ell → y = x) := by
  rcases ok with h|h|h
  · subst y
    exact ⟨by omega, fun _ => rfl⟩
  · exact ⟨by omega, by intro; omega⟩
  · exact ⟨by omega, by intro; omega⟩

theorem exactRange (M R t r p d : Nat) (small : t < M) (unary : r ≤ R)
    (minimal : ∀ j, M ≤ 2^j → p ≤ j) (room : M+R ≤ 2^d) :
    p ≤ d ∧ r+t < 2^d := by
  exact ⟨minimal d (by omega), by omega⟩

theorem reverseCut (w t r i cap : Nat) (selected : w + (r+t) + 1 = cap) :
    cap ≤ w+t+i ↔ r < i := by omega

#print axioms update
#print axioms overflow
#print axioms budget
#print axioms firstError
#print axioms recover
#print axioms exactRange
#print axioms reverseCut
end RunCarry
