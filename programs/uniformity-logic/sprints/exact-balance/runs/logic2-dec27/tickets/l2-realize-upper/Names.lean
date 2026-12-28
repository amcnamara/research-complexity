import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Defs
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Ring

/-!
Finite sums at the two counting steps in the named-ball proof. All entries
may be real. The comparison of walks giving the incidence conditions, and
the geometric interpretation of these arrays, are external.
-/

namespace RealizeUpper

section Counts
variable {K A X : Type} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    [Fintype A] [Fintype X]

omit [LinearOrder K] [IsStrictOrderedRing K] in
/-- F is the mass read at the source after a move, G at the destination
without the move. Each interpretation of the rooted sum factors through
the same table on the two names. -/
theorem move (F G : X → K) (E : X → X → K)
    (forward : ∀ x, F x = ∑ y, E x y) (backward : ∀ y, G y = ∑ x, E x y) :
    ∑ x, F x = ∑ y, G y := by
  simp only [forward, backward]
  exact Finset.sum_comm

/-- A indexes the positive square through the two axes, including zero.
At a fixed target, the backward path sees all possible matches together.
If it can have at most one, the last hypothesis gives a contradiction. -/
theorem shortRelation (P : A → X → K) (root : X → K)
    (endpoint : ∀ a, ∑ x, P a x = 1)
    (few : (∑ x, root x) < (Fintype.card A : K))
    (atMostOne : ∀ x, ∑ a, P a x ≤ root x) : False := by
  apply (not_le_of_gt few)
  calc
    (Fintype.card A : K) = ∑ a, ∑ x, P a x := by simp [endpoint]
    _ = ∑ x, ∑ a, P a x := Finset.sum_comm
    _ ≤ ∑ x, root x := Finset.sum_le_sum (fun x _ => atMostOne x)

/-- After fixing the corner, P is the mass assigned to a name and pair of
distances, Q the endpoint law of that inverse word. Saturation is per name,
even though no table of all endpoints is ever observed simultaneously. -/
theorem saturation (P Q : A → X → K) (root : X → K)
    (dom : ∀ a x, P a x ≤ Q a x)
    (endpoint : ∀ a, ∑ x, Q a x = 1)
    (assign : ∀ x, ∑ a, P a x = root x)
    (many : (Fintype.card A : K) ≤ ∑ x, root x) :
    (∑ x, root x) = (Fintype.card A : K) ∧ ∀ a x, P a x = Q a x := by
  have hP : (∑ a, ∑ x, P a x) = ∑ x, root x := by
    rw [Finset.sum_comm]
    simp only [assign]
  have hQ : (∑ a, ∑ x, Q a x) = (Fintype.card A : K) := by simp [endpoint]
  have each (a : A) : ∑ x, P a x ≤ ∑ x, Q a x :=
    Finset.sum_le_sum (fun x _ => dom a x)
  have eq := le_antisymm (Finset.sum_le_sum (s := Finset.univ) (fun a _ => each a))
    (by rw [hQ, hP]; exact many)
  refine ⟨hP.symm.trans (eq.trans hQ), ?_⟩
  intro a x
  have row := (Finset.sum_eq_sum_iff_of_le (fun a _ => each a)).mp eq a (Finset.mem_univ a)
  exact (Finset.sum_eq_sum_iff_of_le (fun x _ => dom a x)).mp row x (Finset.mem_univ x)

omit [LinearOrder K] [IsStrictOrderedRing K] in
/-- On an invariant event the sign differences telescope in both directions. -/
theorem signBalance (p p' m m' z x y : X → K)
    (hor : ∀ a, p' a - p a = z a - x a) (ver : ∀ a, m' a - m a = z a - y a)
    (hp : ∑ a, p' a = ∑ a, p a) (hm : ∑ a, m' a = ∑ a, m a) :
    (∑ a, x a) = ∑ a, z a ∧ (∑ a, y a) = ∑ a, z a := by
  have h := Finset.sum_congr (s₁ := Finset.univ) rfl (fun a _ => hor a)
  have v := Finset.sum_congr (s₁ := Finset.univ) rfl (fun a _ => ver a)
  simp only [Finset.sum_sub_distrib, hp, hm, sub_self] at h v
  exact ⟨(sub_eq_zero.mp h.symm).symm, (sub_eq_zero.mp v.symm).symm⟩

end Counts

section Multiplier
variable {K X : Type} [Field K] [Fintype X]

/-- The weighted sums on a fixed horizontally invariant multiplier word.
No list of digits around a closed horizontal orbit is assumed. -/
theorem cancelCarries (p q : K) (D D' A B : X → K)
    (step : ∀ x, p * D x - q * D' x = B x - A x)
    (same : ∑ x, B x = ∑ x, A x) :
    p * (∑ x, D x) = q * ∑ x, D' x := by
  apply sub_eq_zero.mp
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
  simp only [step, Finset.sum_sub_distrib, same, sub_self]

private theorem scale (s : ℕ → K) (n : ℕ)
    (step : ∀ i < n, s (i+1) = 2 * s i ∨ s i = 3 * s (i+1)) :
    ∃ a b : ℕ, n = a + b ∧ (3:K)^b * s n = 2^a * s 0 := by
  induction n with
  | zero => exact ⟨0,0,rfl,by simp⟩
  | succ n ih =>
    obtain ⟨a,b,size,eq⟩ := ih (fun i hi => step i (by omega))
    rcases step n (by omega) with h | h
    · refine ⟨a+1,b,by omega,?_⟩
      rw [h, mul_left_comm, eq, pow_succ, mul_comm (2^a) 2, mul_assoc]
    · refine ⟨a,b+1,by omega,?_⟩
      rw [pow_succ, mul_assoc, ← h, eq]

private theorem oddThree (j : ℕ) : 3^j % 2 = 1 := by
  induction j with
  | zero => rfl
  | succ j ih => rw [Nat.pow_succ]; omega

/-- The terminal sum can be identified with the initial one by a shift
instead of pointwise equality of its individual digit terms. -/
theorem noSkew [CharZero K] (s : ℕ → K) (n : ℕ)
    (step : ∀ i < n, s (i+1) = 2 * s i ∨ s i = 3 * s (i+1))
    (nz : s 0 ≠ 0) (closed : s n = s 0) : n = 0 := by
  obtain ⟨a,b,size,h⟩ := scale s n step
  rw [closed] at h
  have eq : (3:ℕ)^b = 2^a := by
    apply (Nat.cast_inj (R := K)).mp
    simp only [Nat.cast_pow, Nat.cast_ofNat]
    exact mul_right_cancel₀ nz h
  cases a with
  | zero =>
    cases b with
    | zero => omega
    | succ b => rw [Nat.pow_succ, Nat.pow_zero] at eq; omega
  | succ a =>
    have odd := oddThree b
    rw [Nat.pow_succ] at eq
    omega

end Multiplier

#print axioms move
#print axioms shortRelation
#print axioms saturation
#print axioms signBalance
#print axioms cancelCarries
#print axioms noSkew

end RealizeUpper
