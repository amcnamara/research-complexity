import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Expect
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
A finite tail estimate for the replay argument. H contains the complete
exposure history, including whether counting has stopped. A uniform
letter X chooses the next extension. The event may depend on both.
-/
namespace ReplayCheck
open Finset
open scoped BigOperators

theorem tangent (x y : ℚ) (hx : 0 ≤ x) (hy : 0 ≤ y) (k : ℕ) :
    x^(k+1) + y * ((k + 1 : ℚ) * x^k) ≤ (x+y)^(k+1) := by
  induction k with
  | zero => simp
  | succ k ih =>
    have grow := pow_le_pow_left₀ hx (show x ≤ x+y by linarith) (k+1)
    calc
      _ = (x^(k+1) + y * ((k + 1 : ℚ) * x^k)) * x + x^(k+1) * y := by
        push_cast
        ring
      _ ≤ (x+y)^(k+1) * x + (x+y)^(k+1) * y :=
        add_le_add (mul_le_mul_of_nonneg_right ih hx) (mul_le_mul_of_nonneg_right grow hy)
      _ = _ := by rw [← mul_add, ← pow_succ]

def falling (k n : ℕ) : ℚ := n.descFactorial k

theorem increment (k n : ℕ) :
    falling (k+1) (n+1) = falling (k+1) n + (k+1 : ℚ) * falling k n := by
  unfold falling
  rw [Nat.succ_descFactorial_succ, Nat.descFactorial_succ]
  by_cases h : k ≤ n
  · push_cast [Nat.cast_sub h]
    ring
  · rw [Nat.descFactorial_of_lt (by omega : n < k)]
    simp

section Adaptive
variable {H X : Type*} [Fintype X] [Nonempty X]
variable (next : H → X → H) (hit : H → X → Bool)

def payoff : ℕ → H → (ℕ → ℚ) → ℚ
  | 0, _, f => f 0
  | n+1, h, f => 𝔼 x, payoff n (next h x) (fun t => f (t + if hit h x then 1 else 0))

def rate (h : H) : ℚ := 𝔼 x, if hit h x then (1 : ℚ) else 0

omit [Nonempty X] in
theorem linear (n : ℕ) (h : H) (f g : ℕ → ℚ) (c : ℚ) :
    payoff next hit n h (fun t => f t + c * g t) =
      payoff next hit n h f + c * payoff next hit n h g := by
  induction n generalizing h f g with
  | zero => rfl
  | succ n ih =>
    rw [payoff, payoff, payoff, mul_expect, ← expect_add_distrib]
    apply expect_congr rfl
    intro x _
    exact ih _ (fun t => f (t + if hit h x then 1 else 0))
      (fun t => g (t + if hit h x then 1 else 0))

theorem constant (n : ℕ) (h : H) (c : ℚ) :
    payoff next hit n h (fun _ => c) = c := by
  induction n generalizing h with
  | zero => rfl
  | succ n ih => simp only [payoff, ih, Fintype.expect_const]

omit [Nonempty X] in
theorem mono (n : ℕ) (h : H) {f g : ℕ → ℚ} (le : ∀ t, f t ≤ g t) :
    payoff next hit n h f ≤ payoff next hit n h g := by
  induction n generalizing h f g with
  | zero => exact le _
  | succ n ih =>
    rw [payoff, payoff]
    apply expect_le_expect
    intro x _
    exact ih _ (fun _ => le _)

variable (V : H → ℚ) (pos : ∀ h, 0 ≤ V h)
    (cost : ∀ h x, V (next h x) + rate hit h ≤ V h)

include pos cost in
/-- Every child has at most the parent budget minus the current event
probability. The falling factorial moment is at most the budget power. -/
theorem moment (n : ℕ) (h : H) (k : ℕ) :
    payoff next hit n h (falling k) ≤ V h ^ k := by
  induction n generalizing h k with
  | zero =>
    cases k with
    | zero => simp [payoff, falling]
    | succ k =>
      simp only [payoff, falling, Nat.zero_descFactorial_succ, Nat.cast_zero]
      exact pow_nonneg (pos h) _
  | succ n ih =>
    cases k with
    | zero =>
      have eq : falling 0 = (fun _ => 1) := by funext t; simp [falling]
      rw [eq, constant, pow_zero]
    | succ k =>
      let p := rate hit h
      let a := V h - p
      have hp : 0 ≤ p := expect_nonneg (fun _ _ => by split <;> simp)
      have left (x : X) : V (next h x) ≤ a := le_sub_iff_add_le.mpr (cost h x)
      obtain ⟨x₀⟩ := ‹Nonempty X›
      have ha := (pos _).trans (left x₀)
      have child (x : X) (j : ℕ) :
          payoff next hit n (next h x) (falling j) ≤ a^j :=
        (ih _ _).trans (pow_le_pow_left₀ (pos _) (left x) _)
      rw [payoff]
      calc
        _ ≤ 𝔼 x, (a^(k+1) + (if hit h x then (1 : ℚ) else 0) * ((k+1 : ℚ)*a^k)) := by
          apply expect_le_expect
          intro x _
          cases flag : hit h x with
          | false => simpa [flag] using child x (k+1)
          | true =>
            simp only [flag, ↓reduceIte, one_mul, increment]
            rw [linear]
            exact add_le_add (child _ _) (mul_le_mul_of_nonneg_left (child _ _) (by positivity))
        _ = a^(k+1) + p * ((k+1 : ℚ) * a^k) := by
          rw [expect_add_distrib, Fintype.expect_const, ← expect_mul]
          rfl
        _ ≤ (a+p)^(k+1) := tangent a p ha hp _
        _ = _ := by simp [a]

include pos cost in
/-- For k > 0, the event of at least 2k hits has probability at most
(V/k)^k. No independence of the hits is assumed. -/
theorem upperTail (n : ℕ) (h : H) (k : ℕ) :
    (k : ℚ)^k * payoff next hit n h (fun t => if 2*k ≤ t then 1 else 0) ≤ V h ^ k := by
  have lin := linear next hit n h (fun _ => 0) (fun t => if 2*k ≤ t then 1 else 0)
    ((k : ℚ)^k)
  rw [constant, zero_add] at lin
  rw [← lin]
  refine le_trans (mono next hit n h ?_) (moment next hit V pos cost n h k)
  intro t
  simp only [zero_add]
  split
  · rename_i ht
    rw [mul_one, falling]
    have hpow : k^k ≤ t.descFactorial k :=
      (Nat.pow_le_pow_left (by omega : k ≤ t + 1 - k) k).trans (Nat.pow_sub_le_descFactorial t k)
    exact_mod_cast hpow
  · rw [mul_zero, falling]
    positivity

#print axioms ReplayCheck.tangent
#print axioms ReplayCheck.increment
#print axioms ReplayCheck.moment
#print axioms ReplayCheck.upperTail
end Adaptive

/-- For one coordinate during a phase, H contains its high steps and E
the steps when high, active and still unmarked. A batch may be shorter
than m. Only the batch containing the last exposure matters. -/
theorem exposure (H E : Finset ℕ) (start : ℕ → ℕ) (m : ℕ) (pos : 0 < m)
    (high : E ⊆ H) (length : ∀ i ∈ E, i < start i + m)
    (unmarked : ∀ i ∈ E, #(H.filter fun j => j < start i) < m) :
    E.card < 2*m := by
  by_cases live : E.Nonempty
  · let i := E.max' live
    have inside := E.max'_mem live
    have inc : E ⊆ (H.filter fun j => j < start i) ∪ Ico (start i) (start i + m) := by
      intro j hj
      by_cases earlier : j < start i
      · exact mem_union_left _ (mem_filter.mpr ⟨high hj, earlier⟩)
      · exact mem_union_right _ (mem_Ico.mpr ⟨le_of_not_gt earlier,
          lt_of_le_of_lt (le_max' E j hj) (length i inside)⟩)
    have c := (card_le_card inc).trans (card_union_le _ _)
    rw [Nat.card_Ico] at c
    have first := unmarked i inside
    omega
  · rw [not_nonempty_iff_eq_empty.mp live, card_empty]
    omega

#print axioms ReplayCheck.exposure

/-- Positions in A are the observed disagreements. They acquire their
numbers without knowing any future disagreement. -/
def ordinal (A : Finset ℕ) (i : ℕ) : ℕ := #(A.filter fun j => j < i)

theorem earlier (A : Finset ℕ) {i j : ℕ} (hi : i ∈ A) (lt : i < j) :
    ordinal A i < ordinal A j := by
  apply card_lt_card
  constructor
  · intro k hk
    obtain ⟨hkA, hki⟩ := mem_filter.mp hk
    exact mem_filter.mpr ⟨hkA, hki.trans lt⟩
  · intro backwards
    have h := backwards (mem_filter.mpr ⟨hi, lt⟩)
    exact lt_irrefl i (mem_filter.mp h).2

/-- A covering policy guarantees that the unobserved disagreements D
are among A. Their recorded ordinals recover D exactly, even if A will
only be learned incrementally. -/
theorem doubles (A D : Finset ℕ) (covered : D ⊆ A) (i : ℕ) :
    i ∈ D ↔ i ∈ A ∧ ordinal A i ∈ D.image (ordinal A) := by
  refine ⟨fun hi => ⟨covered hi, mem_image_of_mem _ hi⟩, ?_⟩
  rintro ⟨hi, marked⟩
  obtain ⟨j, hj, eq⟩ := mem_image.mp marked
  rcases lt_trichotomy i j with lt | rfl | gt
  · exact ((earlier A hi lt).ne eq.symm).elim
  · exact hj
  · exact ((earlier A (covered hj) gt).ne eq).elim

#print axioms ReplayCheck.linear
#print axioms ReplayCheck.constant
#print axioms ReplayCheck.mono
#print axioms ReplayCheck.earlier
#print axioms ReplayCheck.doubles
end ReplayCheck
