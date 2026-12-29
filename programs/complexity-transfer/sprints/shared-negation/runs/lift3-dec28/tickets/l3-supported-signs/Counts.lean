
import Mathlib.Data.Nat.Basic

namespace Counts

/-- A Cartesian projection contained in the diagonal fixes its bit. -/
theorem diagonal (A : Bool → Bool → Prop)
    (productLaw : ∀ a b c d, A a b → A c d → A a d)
    (tie : ∀ a b, A a b → a = b) (a b c d : Bool)
    (ha : A a b) (hc : A c d) : a = c :=
  (tie a d (productLaw a b c d ha hc)).trans (tie c d hc).symm

/-- The list cannot regain a bit which has been ruled out. -/
theorem conflict (A B : Bool → Prop) (sub : ∀ i, B i → A i)
    (x y : Bool) (set : ∀ i, A i → i = x) (diff : x ≠ y) : ¬ B y :=
  fun hy => diff (set y (sub y hy)).symm

variable {I : Type}

/-- The successful next trial may differ from all the old ones. -/
theorem step (before after : I → ℕ) (covers : I → Prop)
    (base next r threshold : ℕ)
    (inc : ∀ i, base + before i ≤ next + after i)
    (lost : ∀ i, before i ≤ threshold → ¬ covers i)
    (new : ∃ i, covers i ∧ after i ≤ r) :
    base + threshold + 1 ≤ next + r := by
  obtain ⟨i,hi,small⟩ := new
  have large : threshold < before i :=
    Nat.lt_of_not_ge (fun h => lost i h hi)
  have change := inc i
  omega

theorem chain (S : ℕ → ℕ) (dep : ℕ → I → ℕ) (covers : ℕ → I → Prop)
    (r threshold n : ℕ)
    (inc : ∀ t < n, ∀ i, S t + dep t i ≤ S (t+1) + dep (t+1) i)
    (lost : ∀ t < n, ∀ i, dep t i ≤ threshold → ¬ covers (t+1) i)
    (new : ∀ t < n, ∃ i, covers (t+1) i ∧ dep (t+1) i ≤ r) :
    S 0 + n * (threshold+1) ≤ S n + n * r := by
  induction n with
  | zero => simp
  | succ n ih =>
    have prev := ih (fun t ht => inc t (Nat.lt_succ_of_lt ht))
      (fun t ht => lost t (Nat.lt_succ_of_lt ht))
      (fun t ht => new t (Nat.lt_succ_of_lt ht))
    have ht := Nat.lt_succ_self n
    have now := step (dep n) (dep (n+1)) (covers (n+1)) (S n) (S (n+1))
      r threshold (inc n ht) (lost n ht) (new n ht)
    rw [Nat.succ_mul,Nat.succ_mul]
    omega

#print axioms diagonal
#print axioms conflict
#print axioms step
#print axioms chain
end Counts

namespace Counts

/-- At each step either the integer transcript rises, or the score pays
    the stated amount. The circuits need not be disjoint. -/
theorem alternative (s t p q unit : ℕ) (inc : s ≤ t) (ordered : p ≤ q)
    (pay : p = q → s + unit ≤ t) :
    s + p*unit + unit ≤ t + q*unit := by
  by_cases eq : p = q
  · subst q
    have more := pay rfl
    omega
  · have up : p+1 ≤ q := Nat.lt_of_le_of_ne ordered eq
    have enough := Nat.mul_le_mul_right unit up
    rw [Nat.succ_mul] at enough
    omega

theorem totalPrice (score tr : ℕ → ℕ) (n unit : ℕ)
    (inc : ∀ i < n, score i ≤ score (i+1))
    (ordered : ∀ i < n, tr i ≤ tr (i+1))
    (pay : ∀ i < n, tr i = tr (i+1) → score i + unit ≤ score (i+1)) :
    score 0 + tr 0 * unit + n * unit ≤ score n + tr n * unit := by
  induction n with
  | zero => simp
  | succ n ih =>
    have prev := ih (fun t ht => inc t (Nat.lt_succ_of_lt ht))
      (fun t ht => ordered t (Nat.lt_succ_of_lt ht))
      (fun t ht => pay t (Nat.lt_succ_of_lt ht))
    have ht := Nat.lt_succ_self n
    have curr := alternative (score n) (score (n+1)) (tr n) (tr (n+1)) unit
      (inc n ht) (ordered n ht) (pay n ht)
    rw [Nat.succ_mul]
    omega

#print axioms alternative
#print axioms totalPrice
end Counts
