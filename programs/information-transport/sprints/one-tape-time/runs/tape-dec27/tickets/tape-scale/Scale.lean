import Std

/-!
Calibration of a single polynomial degree across a family of schedules.
M a indexes all exact deciders for schedule a. T is worst-case time on tables
of length 2^n. Neither the conditional simulator nor finite control is axiomatized
here. The patching condition is an explicit hypothesis of the one-hit result.
-/
namespace TapeScale

variable {ι : Type} {M : ι → Type}
variable (S : ι → Nat → Nat) (T : (a : ι) → M a → Nat → Nat)

def base (a : ι) (n : Nat) := max 2 (max n (S a n))

def budget (a : ι) (d n : Nat) := 2 ^ n * base S a n ^ d

def commonDegree : Prop :=
  ∃ d : Nat, ∀ a : ι, ∃ (m : M a) (c k : Nat), ∀ n, k ≤ n →
    T a m n ≤ c * budget S a d n

def escapes : Prop :=
  ∀ d : Nat, ∃ a : ι, ∀ (m : M a) (c k : Nat), ∃ n, k ≤ n ∧
    c * budget S a d n < T a m n

def repeated : Prop :=
  ∀ d : Nat, ∃ a : ι, ∀ (m : M a) (k : Nat), ∃ n, k ≤ n ∧
    budget S a d n < T a m n

def once : Prop :=
  ∀ d : Nat, ∃ a : ι, ∀ m : M a, ∃ n, budget S a d n < T a m n

def patchable : Prop :=
  ∀ (a : ι) (m : M a) (k : Nat), ∃ u : M a, ∀ n,
    (n < k → T a u n ≤ 2 * 2 ^ n) ∧
    (k ≤ n → T a u n ≤ T a m n + 2 * 2 ^ n)

theorem negation : ¬ commonDegree S T ↔ escapes S T := by
  classical
  simp [commonDegree, escapes, Classical.not_forall, Nat.not_le]

private theorem times_base (a : ι) (d n : Nat) :
    base S a n * budget S a d n = budget S a (d + 1) n := by
  simp only [budget, Nat.pow_succ, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]

private theorem overhead (a : ι) (d n : Nat) :
    2 ^ n ≤ budget S a d n := by
  have hb : 0 < base S a n := Nat.lt_of_lt_of_le (by decide : 0 < 2) (Nat.le_max_left _ _)
  exact Nat.le_mul_of_pos_right _ (Nat.pow_pos hb)

theorem subsequence : escapes S T ↔ repeated S T := by
  constructor
  · intro he d
    obtain ⟨a, ha⟩ := he d
    exact ⟨a, fun m k => by simpa using ha m 1 k⟩
  · intro hr d
    obtain ⟨a, ha⟩ := hr (d + 1)
    refine ⟨a, ?_⟩
    intro m c k
    obtain ⟨n, hn, h⟩ := ha m (max k c)
    have hc : c ≤ base S a n := Nat.le_trans (Nat.le_trans (Nat.le_max_right _ _) hn)
      (Nat.le_trans (Nat.le_max_left _ _) (Nat.le_max_right _ _))
    rw [← times_base] at h
    exact ⟨n, Nat.le_trans (Nat.le_max_left _ _) hn,
      Nat.lt_of_le_of_lt (Nat.mul_le_mul_right _ hc) h⟩

/-- A schedule may choose a new control to cover its own finite exceptions.
    Only one additional degree is needed across all the schedules. -/
theorem absorb (hp : patchable T) (h : commonDegree S T) :
    ∃ d : Nat, ∀ a : ι, ∃ m : M a, ∀ n, T a m n ≤ budget S a d n := by
  obtain ⟨d, hd⟩ := h
  refine ⟨d + 1, ?_⟩
  intro a
  obtain ⟨m, c, k, hm⟩ := hd a
  obtain ⟨u, hu⟩ := hp a m (max k (c + 2))
  refine ⟨u, ?_⟩
  intro n
  rw [← times_base]
  rcases Nat.lt_or_ge n (max k (c+2)) with small | large
  · exact Nat.le_trans ((hu n).1 small)
      (Nat.mul_le_mul (Nat.le_max_left _ _) (overhead S a d n))
  · have hc : c + 2 ≤ base S a n :=
      Nat.le_trans (Nat.le_trans (Nat.le_max_right _ _) large)
        (Nat.le_trans (Nat.le_max_left _ _) (Nat.le_max_right _ _))
    calc
      T a u n ≤ T a m n + 2 * 2 ^ n := (hu n).2 large
      _ ≤ c * budget S a d n + 2 * budget S a d n :=
        Nat.add_le_add (hm n (Nat.le_trans (Nat.le_max_left _ _) large))
          (Nat.mul_le_mul_left _ (overhead S a d n))
      _ = (c + 2) * budget S a d n := (Nat.add_mul ..).symm
      _ ≤ base S a n * budget S a d n := Nat.mul_le_mul_right _ hc

theorem one_hit (hp : patchable T) : ¬ commonDegree S T ↔ once S T := by
  constructor
  · intro h d
    obtain ⟨a, ha⟩ := (subsequence S T).mp ((negation S T).mp h) d
    refine ⟨a, ?_⟩
    intro m
    obtain ⟨n, _, hn⟩ := ha m 0
    exact ⟨n, hn⟩
  · intro h upper
    obtain ⟨d, hd⟩ := absorb S T hp upper
    obtain ⟨a, ha⟩ := h d
    obtain ⟨m, hm⟩ := hd a
    obtain ⟨n, hn⟩ := ha m
    exact Nat.not_lt_of_ge (hm n) hn

#print axioms negation
#print axioms subsequence
#print axioms absorb
#print axioms one_hit
end TapeScale

namespace TapeScale

private theorem square_le (n : Nat) (hn : 4 ≤ n) : n * n ≤ 2 ^ n := by
  induction n with
  | zero => omega
  | succ i ih =>
    by_cases hi : i = 3
    · subst i
      decide
    have large : 4 ≤ i := by omega
    have hmul := Nat.mul_le_mul_right i large
    specialize ih large
    rw [Nat.succ_mul, Nat.mul_succ, Nat.pow_succ]
    omega

theorem states_fit (K n : Nat) (hn : 4 ≤ n) (hk : 2 * K ≤ n) :
    K * (n + 2) ≤ 2 ^ n := by
  have h : K * 2 ≤ n := by omega
  calc
    K * (n + 2) ≤ K * (2 * n) := Nat.mul_le_mul_left _ (by omega)
    _ = (K * 2) * n := (Nat.mul_assoc ..).symm
    _ ≤ n * n := Nat.mul_le_mul_right _ h
    _ ≤ 2 ^ n := square_le n hn

/-- Q n s indexes machines exact on that slice only. The first premise is
    the proposed finite lower bound. The excluded common upper bound allows
    even a different small machine for every pair, with uniform K, C, d. -/
theorem moving_pairs {Q : Nat → Nat → Type}
    (states cost : ∀ n s, Q n s → Nat)
    (lower : ∀ j : Nat, 1 ≤ j → ∃ n s, j ≤ n ∧ n ≤ s ∧ s ≤ 2 ^ n ∧
      ∀ m : Q n s, states n s m ≤ 2 ^ n → 2 ^ n * s ^ j < cost n s m) :
    ¬ ∃ K C d k : Nat, ∀ n s, k ≤ n → n ≤ s → s ≤ 2 ^ n →
      ∃ m : Q n s, states n s m ≤ K * (n + 2) ∧ cost n s m ≤ C * (2 ^ n * s ^ d) := by
  rintro ⟨K, C, d, k, upper⟩
  let j := 4 + 2*K + C + d + k
  obtain ⟨n, s, hn, hs, hN, hard⟩ := lower j (by unfold j; omega)
  unfold j at hn
  obtain ⟨m, size, time⟩ := upper n s (by omega) hs hN
  have small := Nat.le_trans size (states_fit K n (by omega) (by omega))
  have hcost : C * (2 ^ n * s ^ d) ≤ 2 ^ n * s ^ j := by
    calc
      _ ≤ s * (2 ^ n * s ^ d) := Nat.mul_le_mul_right _ (by omega)
      _ = 2 ^ n * s ^ (d+1) := by
        simp only [Nat.pow_succ, Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]
      _ ≤ _ := Nat.mul_le_mul_left _
        (Nat.pow_le_pow_right (by omega) (by unfold j; omega))
  exact Nat.not_lt_of_ge (Nat.le_trans time hcost) (hard m small)

#print axioms states_fit
#print axioms moving_pairs
end TapeScale
