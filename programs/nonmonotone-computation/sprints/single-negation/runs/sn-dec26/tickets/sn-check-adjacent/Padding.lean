import Std

/- Arithmetic and quantifiers, separate from the proof about circuits.
   F is a cost at an adjacent budget, L the one-NOT envelope at length m.
   The circuit argument must prove Step for the same L and every m. -/
namespace AdjacentCheck

def pad (u n : Nat) := 4 * n ^ u
def degree (u b : Nat) := max u ((2*u+1)*b) + 1

def Step (u start : Nat) (F L : Nat → Nat) :=
  ∀ n, start ≤ n → ∀ m, pad u n ≤ m → F n ≤ n ^ u + L m

def Often (F : Nat → Nat) := ∀ b t : Nat, ∃ n, t ≤ n ∧ n ^ b < F n

def Eventually (F : Nat → Nat) := ∀ b : Nat, ∃ t : Nat, ∀ n, t ≤ n → n ^ b < F n

theorem grows {u : Nat} (hu : 1 ≤ u) (n : Nat) : n ≤ pad u n := by
  unfold pad
  by_cases h : 0 < n
  · have b : n ≤ n ^ u := by simpa using Nat.pow_le_pow_right h hu
    omega
  · omega

private theorem intervalAux (u m n w : Nat)
    (lo : pad u n ≤ m) (hi : m < pad u (n + w)) :
    ∃ r, n ≤ r ∧ pad u r ≤ m ∧ m < pad u (r+1) := by
  induction w generalizing n with
  | zero => simp only [Nat.add_zero] at hi; omega
  | succ w ih =>
    by_cases h : m < pad u (n+1)
    · exact ⟨n, Nat.le_refl _, lo, h⟩
    rw [show n + (w + 1) = (n+1) + w by omega] at hi
    obtain ⟨r, ge, l, h'⟩ := ih (n+1) (by omega) hi
    exact ⟨r, by omega, l, h'⟩

theorem interval {u m n : Nat} (hu : 1 ≤ u) (lo : pad u n ≤ m) :
    ∃ r, n ≤ r ∧ pad u r ≤ m ∧ m < pad u (r+1) := by
  have h := grows hu (n+(m+1))
  exact intervalAux u m n (m+1) lo (by omega)

-- One exponent absorbs both the padding gap and the additive cost.
theorem absorb {n u m : Nat} (hn : 4 ≤ n) (hm : m ≤ pad u (n+1)) (b : Nat) :
    n^u + m^b ≤ n ^ degree u b := by
  have n2 : n + 1 ≤ n ^ 2 := by
    rw [Nat.pow_succ, Nat.pow_one]
    have t := Nat.mul_le_mul_left n (show 2 ≤ n by omega)
    omega
  have mBound : m ≤ n ^ (2*u+1) := by
    rw [Nat.pow_succ, Nat.pow_mul, Nat.mul_comm]
    exact Nat.le_trans hm (Nat.mul_le_mul hn (Nat.pow_le_pow_left n2 u))
  have pos : 0 < n := by omega
  let e := max u ((2*u+1)*b)
  have h₁ : n^u ≤ n^e := Nat.pow_le_pow_right pos (Nat.le_max_left _ _)
  have h₂ : m^b ≤ n^e := by
    apply Nat.le_trans (Nat.pow_le_pow_left mBound b)
    rw [← Nat.pow_mul]
    exact Nat.pow_le_pow_right pos (Nat.le_max_right _ _)
  change n^u + m^b ≤ n^(e+1)
  rw [Nat.pow_succ]
  have h := Nat.mul_le_mul_left (n^e) (show 2 ≤ n by omega)
  omega

variable {u start : Nat} {F L : Nat → Nat}

theorem upper (hu : 1 ≤ u) (step : Step u start F L)
    {b t : Nat} (bound : ∀ m, t ≤ m → L m ≤ m^b) :
    ∀ n, max 4 (max start t) ≤ n → F n ≤ n ^ degree u b := by
  intro n hn
  have h := step n (by omega) (pad u n) (Nat.le_refl _)
  have g := grows hu n
  have l := bound (pad u n) (by omega)
  have p : pad u n ≤ pad u (n+1) :=
    Nat.mul_le_mul_left 4 (Nat.pow_le_pow_left (by omega) _)
  have a := absorb (by omega : 4 ≤ n) p b
  omega

theorem often_transfer (hu : 1 ≤ u) (step : Step u start F L)
    (hard : Often F) : Often L := by
  intro b t
  obtain ⟨n, hn, lower⟩ := hard (degree u b) (max 4 (max start t))
  have s := step n (by omega) (pad u n) (Nat.le_refl _)
  have p : pad u n ≤ pad u (n+1) :=
    Nat.mul_le_mul_left 4 (Nat.pow_le_pow_left (by omega) _)
  have a := absorb (by omega : 4 ≤ n) p b
  have g := grows hu n
  exact ⟨pad u n, by omega, by omega⟩

theorem eventual_transfer (hu : 1 ≤ u) (step : Step u start F L)
    (hard : Eventually F) : Eventually L := by
  intro b
  obtain ⟨t, high⟩ := hard (degree u b)
  refine ⟨pad u (max 4 (max start t)), ?_⟩
  intro m hm
  obtain ⟨n, hn, lo, hi⟩ := interval hu hm
  have s := step n (by omega) m lo
  have h := high n (by omega)
  have a := absorb (by omega : 4 ≤ n) (Nat.le_of_lt hi) b
  omega

#print axioms interval
#print axioms absorb
#print axioms upper
#print axioms often_transfer
#print axioms eventual_transfer

end AdjacentCheck
