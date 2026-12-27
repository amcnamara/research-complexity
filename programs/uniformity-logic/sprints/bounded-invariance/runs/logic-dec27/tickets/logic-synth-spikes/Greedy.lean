import Std

/- Positions start at one, zero is the empty prefix.
   At position n the cap is the maximum SOURCE parameter fitting there. -/
namespace Greedy

variable (cap : Nat → Nat)

def used : Nat → Nat
  | 0 => 0
  | n+1 =>
    let a := used n
    if a < cap (n+1) then a+1 else a

def count (t : Nat) : Nat → Nat
  | 0 => 0
  | n+1 => count t n + if t ≤ cap (n+1) then 1 else 0

theorem enough (t n : Nat) : min t (count cap t n) ≤ used cap n := by
  induction n with
  | zero => simp [count, used]
  | succ n ih =>
    simp only [count, used]
    split <;> split <;> omega

theorem covered (t n : Nat) (h : t ≤ count cap t n) : t ≤ used cap n := by
  have hs := enough cap t n
  omega

theorem monotone {m n : Nat} (h : m ≤ n) : used cap m ≤ used cap n := by
  induction n with
  | zero => have := Nat.eq_zero_of_le_zero h; subst m; exact Nat.le_refl _
  | succ n ih =>
    by_cases lt : m ≤ n
    · have hs := ih lt
      rw [used]
      split <;> omega
    · have : m = n+1 := by omega
      rw [this]
      exact Nat.le_refl _

def sent (t i : Nat) : Prop := used cap i < t ∧ used cap (i+1) = t

theorem earlier {s t i j : Nat} (hi : sent cap s i) (hj : sent cap t j)
    (lt : s < t) : i < j := by
  unfold sent at *
  by_cases h : j ≤ i
  · have h' : used cap (j + 1) ≤ used cap (i + 1) := monotone cap (Nat.succ_le_succ h)
    omega
  · omega

theorem transport (t n : Nat) (pos : 0 < t) :
    t ≤ used cap n ↔ ∃ i, i < n ∧ sent cap t i ∧ t ≤ cap (i+1) := by
  constructor
  · induction n with
    | zero => simp [used]; omega
    | succ n ih =>
      intro h
      by_cases prev : t ≤ used cap n
      · obtain ⟨i, hi, hit⟩ := ih prev
        exact ⟨i, by omega, hit⟩
      · refine ⟨n, by omega, ?_⟩
        unfold sent
        rw [used] at h ⊢
        split at h <;> split <;> omega
  · rintro ⟨i, hi, ⟨_, eq⟩, _⟩
    rw [← eq]
    exact monotone cap hi

#print axioms covered
#print axioms earlier
#print axioms transport
end Greedy
