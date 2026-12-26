import Std

namespace OrbitLaw

-- d is a top flag with a cheap conjunction with the answer.
-- h is a necessary condition for yes. The source rank r is at most m.
def choose (d h : Bool) (m r : Nat) : Nat :=
  if d then m else if h then r else 0

def test (i m r : Nat) (d h f : Bool) : Prop :=
  if i ≤ 2*m then d = true ∨ (h = true ∧ i ≤ 2*r + f.toNat)
  else (d = true ∧ f = true) ∨ (h = true ∧ i ≤ 2*r + f.toNat)

theorem splice {i m r : Nat} {d h f : Bool} (hr : r ≤ m)
    (hi : 1 ≤ i) (hi' : i ≤ 2*m+1) (ok : f = true → h = true) :
    test i m r d h f ↔ i ≤ 2*choose d h m r + f.toNat := by
  unfold test choose
  cases d <;> cases h <;> cases f <;> simp_all <;> first | omega | split <;> omega

-- The two data modes couple successive rows. For the lower half,
-- adding the first witness takes a to a+1. In the upper half a
-- single independent witness disappears when a missing edge is added.
theorem increasing {M : Nat} (z : Nat → Nat)
    (lower : ∀ a, a < M → z a ≤ z (a+1))
    (upper : ∀ a, 1 ≤ a → a ≤ M → z (a+M-1) ≤ z (a+M)) :
    ∀ i j, i ≤ j → j ≤ 2*M → z i ≤ z j := by
  have step : ∀ i, i < 2*M → z i ≤ z (i+1) := by
    intro i hi
    by_cases h : i < M
    · exact lower i h
    · have := upper (i+1-M) (by omega) (by omega)
      rw [show i+1-M+M-1 = i by omega, show i+1-M+M = i+1 by omega] at this
      exact this
  intro i j ij hj
  induction j with
  | zero =>
    have : i = 0 := by omega
    subst i
    omega
  | succ j ih =>
    by_cases h : i ≤ j
    · exact Nat.le_trans (ih h (by omega)) (step j (by omega))
    · have : i = j+1 := by omega
      subst i
      omega

-- If the endpoints differ, a single rank threshold partitions the grid.
theorem threshold {n : Nat} (z : Nat → Nat)
    (mono : ∀ i j, i ≤ j → j ≤ n → z i ≤ z j) (strict : z 0 < z n) :
    ∃ j, 1 ≤ j ∧ j ≤ n ∧ ∀ i, i ≤ n → (z 0 + 1 ≤ z i ↔ j ≤ i) := by
  have first : ∀ k, k ≤ n → z 0 < z k →
      ∃ j, 1 ≤ j ∧ j ≤ k ∧ z 0 < z j ∧ ∀ i, i < j → z i ≤ z 0 := by
    intro k
    induction k with
    | zero => omega
    | succ k ih =>
      intro hk good
      by_cases h : z 0 < z k
      · obtain ⟨j, a, b, c, d⟩ := ih (by omega) h
        exact ⟨j, a, by omega, c, d⟩
      · refine ⟨k+1, by omega, by omega, good, ?_⟩
        intro i hi
        have := mono i k (by omega) (by omega)
        omega
  obtain ⟨j, a, b, c, d⟩ := first n (by omega) strict
  refine ⟨j, a, b, ?_⟩
  intro i hi
  by_cases h : j ≤ i
  · have := mono j i h hi
    omega
  · have := d i (by omega)
    omega

theorem noGap (z : Nat → Nat) (n : Nat)
    (collision : ∀ i, i < n → z i = z (i+1)) : z 0 = z n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    exact (ih (fun i hi => collision i (by omega))).trans (collision n (by omega))

theorem lowerMode {M j c : Nat} (hj : 1 ≤ j) (hm : j ≤ M) (hc : c ≤ M) :
    (j-1+c ≤ 2*M) ∧ (j ≤ j-1+c ↔ 0 < c) := by omega

theorem upperMode {M j b : Nat} (hj : M < j) (hm : j ≤ 2*M) (hb : b ≤ M) :
    (1 ≤ j-M ∧ j-M ≤ M) ∧ (j ≤ (j-M)+M-b ↔ b = 0) := by omega

theorem collapsed {bot top yes no : Nat} (eq : bot = top)
    (a : bot ≤ yes) (b : no ≤ top) :
    (2*bot+1 ≤ 2*yes+1) ∧ (2*no < 2*bot+1) := by omega

#print axioms splice
#print axioms increasing
#print axioms threshold
#print axioms noGap
#print axioms lowerMode
#print axioms upperMode
#print axioms collapsed
end OrbitLaw
