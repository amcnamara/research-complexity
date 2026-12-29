import Mathlib.Data.Nat.Basic

/-! A signed binary wire on n+1 edges, with n subdivision sites.
The only permitted repetition of consecutive labels is across site 1. -/
namespace ShortRuns

def sign (x y : Bool) (n i : ℕ) :=
  if i = 0 then x else if i = 1 then !x else
  if (n - i) % 2 = 0 then y else !y

def holds (a f : ℕ → Bool) (i : ℕ) :=
  (f i ^^ a i) = (f (i+1) ^^ a (i+1))

theorem ends (x y : Bool) {n : ℕ} (hn : 3 ≤ n) :
    sign x y n 0 = x ∧ sign x y n n = y := by
  simp [sign, show n ≠ 0 by omega, show n ≠ 1 by omega]

theorem alternates (x y : Bool) {n i : ℕ} (hi : i < n) (h : i ≠ 1) :
    sign x y n i ≠ sign x y n (i+1) := by
  by_cases z : i = 0
  · subst i
    cases x <;> simp [sign]
  · have t : i + 1 ≠ 1 := by omega
    simp only [sign, if_neg z, if_neg h, if_neg t, if_neg (Nat.succ_ne_zero i)]
    split <;> split <;> first | omega | (cases y <;> decide)

theorem transport {n : ℕ} (a f : ℕ → Bool) :
    (∀ i < n, holds a f i) ↔ ∃ b, ∀ i ≤ n, f i = (b ^^ a i) := by
  constructor
  · intro h
    have hv : ∀ i ≤ n, (f i ^^ a i) = (f 0 ^^ a 0) := by
      intro i
      induction i with
      | zero => simp
      | succ i ih =>
        intro hi
        exact (h i hi).symm.trans (ih (by omega))
    refine ⟨f 0 ^^ a 0, ?_⟩
    intro i hi
    rw [← hv i hi]
    cases f i <;> cases a i <;> rfl
  · rintro ⟨b, hb⟩ i hi
    unfold holds
    rw [hb i (by omega), hb _ hi]
    cases b <;> cases a i <;> cases a (i+1) <;> rfl

theorem stop {x y : Bool} {n : ℕ} (hn : 3 ≤ n) {f : ℕ → Bool}
    (h : ∀ i < n, holds (sign x y n) f i) :
    f 0 ≠ f 1 ∧ f (n-1) ≠ f n ∧
    ∀ i, i+2 ≤ n → f i = true → f (i+1) = true → f (i+2) ≠ true := by
  have step : ∀ i < n, i ≠ 1 → f i ≠ f (i+1) := by
    intro i hi t e
    have p := h i hi
    unfold holds at p
    rw [e] at p
    have q := alternates x y hi t
    revert p q
    cases f (i+1) <;> cases sign x y n i <;> cases sign x y n (i+1) <;> decide
  refine ⟨step 0 (by omega) (by decide), ?_, ?_⟩
  · simpa [show n-1+1=n by omega] using step (n-1) (by omega) (by omega)
  · intro i hi a b c
    by_cases e : i = 1
    · exact step (i+1) (by omega) (by omega) (b.trans c.symm)
    · exact step i (by omega) e (a.trans b.symm)

theorem repair (a : ℕ → Bool) {n j : ℕ} (hj : j < n) :
    ∃ f, (f 0 ^^ a 0) = false ∧ (f n ^^ a n) = true ∧
      ∀ i < n, holds a f i ↔ i ≠ j := by
  let f := fun i => decide (j < i) ^^ a i
  have hv (i) : (f i ^^ a i) = decide (j < i) := by
    dsimp [f]
    cases decide (j < i) <;> cases a i <;> rfl
  refine ⟨f, by simp [hv], by simp [hv, hj], ?_⟩
  intro i _
  simp only [holds, hv]
  by_cases e : i = j
  · simp [e]
  · by_cases lt : j < i
    · simp [lt, show j < i+1 by omega, e]
    · simp [lt, show ¬j < i+1 by omega, e]

#print axioms ends
#print axioms alternates
#print axioms transport
#print axioms stop
#print axioms repair
end ShortRuns
