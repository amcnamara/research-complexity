import Std

namespace MinorityCutoff

/- The rebuilt model has at most budget q k vertices. We use a looser
   power-of-two envelope to simplify the stopping test. -/
def budget (q k : Nat) := (1 + 4*(2*k*q)) * ((2*k+1) * 2^(2*k*q))
def cap (c k : Nat) := 2^(c*k)

theorem envelope (q k : Nat) : budget q k ≤ cap (10*q+2) k := by
  have a : 1 + 4*(2*k*q) ≤ 2^(4*(2*k*q)) := by
    have := Nat.lt_two_pow_self (n := 4*(2*k*q))
    omega
  have b : 2*k+1 ≤ 2^(2*k) := Nat.lt_two_pow_self
  have ex : (10*q+2)*k = 4*(2*k*q)+(2*k+2*k*q) := by
    rw [Nat.add_mul, Nat.mul_assoc 10 q k, Nat.mul_comm q k, Nat.mul_assoc 2 k q]
    omega
  unfold budget cap
  rw [ex, Nat.pow_add, Nat.pow_add]
  exact Nat.mul_le_mul a (Nat.mul_le_mul_right _ b)

theorem grows (c : Nat) {i j : Nat} (le : i ≤ j) : cap c i ≤ cap c j :=
  Nat.pow_le_pow_right (by decide) (Nat.mul_le_mul_left _ le)

private theorem finiteMax (f : Nat → Nat) (t : Nat) : ∃ m, ∀ n ≤ t, f n ≤ m := by
  induction t with
  | zero => exact ⟨f 0, by intro n hn; simp [show n = 0 by omega]⟩
  | succ t ih =>
    obtain ⟨m, h⟩ := ih
    refine ⟨max m (f (t+1)), ?_⟩
    intro n hn
    by_cases e : n = t+1
    · rw [e]
      exact Nat.le_max_right _ _
    · exact Nat.le_trans (h n (by omega)) (Nat.le_max_left _ _)

/- Eventual domination is a mathematical hypothesis. The finite search
   for K only tests the conclusion and needs no t as input. -/
theorem stops (f : Nat → Nat) (c : Nat) (positive : 0 < c)
    (slow : ∃ t, ∀ n > t, cap c (f n) ≤ n) :
    ∃ K, 0 < K ∧ ∀ n, 0 < n → n ≤ cap c K → f n ≤ K := by
  obtain ⟨t, late⟩ := slow
  obtain ⟨m, early⟩ := finiteMax f t
  let K := m+1
  refine ⟨K, by omega, ?_⟩
  intro n _ hn
  rcases Nat.le_total n t with h|h
  · have := early n h
    omega
  · by_cases eq : t = n
    · have := early n (by omega)
      omega
    apply Nat.le_of_not_gt
    intro bad
    have small := Nat.le_trans (late n (by omega)) hn
    have e := Nat.mul_lt_mul_of_pos_left bad positive
    have next : 2^(c*K+1) ≤ 2^(c*f n) := Nat.pow_le_pow_right (by decide) e
    have good := Nat.pow_pos (n := c*K) (by decide : (0:Nat) < 2)
    unfold cap at small
    rw [Nat.pow_succ] at next
    omega

/-- A single size B+1 implements all the low-threshold tail queries.
    W is feasibility for a fixed number of starts of EACH sign.
    R is the repeated-type certificate, with a trivial case for zero. -/
theorem reduce (f : Nat → Nat) (W R : Nat → Nat → Prop) (K B N : Nat)
    (stop : ∀ n, 0 < n → n ≤ B → f n ≤ K)
    (weaken : ∀ n i j, i ≤ j → W n j → W n i)
    (rebuild : ∀ h ≤ K, ∀ n > B, W n h → ∃ v, 0 < v ∧ v ≤ B ∧ R v h)
    (extend : ∀ v h, R v h → ∀ n ≥ v, W n h) :
    (∃ n, 0 < n ∧ n ≤ N ∧ W n (f n)) ↔
      (∃ n, 0 < n ∧ n ≤ min N B ∧ W n (f n)) ∨
      (∃ n, B < n ∧ n ≤ N ∧ f n < K ∧ W (B+1) (f n)) := by
  constructor
  · rintro ⟨n, pos, bound, win⟩
    by_cases early : n ≤ B
    · exact Or.inl ⟨n, pos, by omega, win⟩
    by_cases high : K ≤ f n
    · obtain ⟨v, vp, vb, ok⟩ := rebuild K (by omega) n (by omega)
        (weaken n K _ high win)
      exact Or.inl ⟨v, vp, by omega, weaken v _ K (stop v vp vb) (extend v K ok v (by omega))⟩
    · obtain ⟨v, _, vb, ok⟩ := rebuild (f n) (by omega) n (by omega) win
      exact Or.inr ⟨n, by omega, bound, by omega, extend v _ ok _ (by omega)⟩
  · rintro (⟨n, pos, bound, win⟩ | ⟨n, late, bound, low, win⟩)
    · exact ⟨n, pos, by omega, win⟩
    · obtain ⟨v, _, vb, ok⟩ := rebuild (f n) (by omega) (B+1) (by omega) win
      exact ⟨n, by omega, bound, extend v _ ok _ (by omega)⟩

#print axioms envelope
#print axioms grows
#print axioms stops
#print axioms reduce
end MinorityCutoff
