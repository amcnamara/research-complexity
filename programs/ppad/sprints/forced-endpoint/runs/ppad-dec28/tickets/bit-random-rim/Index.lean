import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.Ring

namespace RandomRim

variable {J Q A : Type} [Fintype J] [Fintype Q] [Fintype A]

/-- Number of queries answered correctly by a fixed vector of predictions. -/
def score (x y : J → Bool) : Nat := ∑ i, if x i = y i then 1 else 0

theorem mass [DecidableEq J] (y : J → Bool) :
    (∑ x : J → Bool, (2:Nat) ^ score x y) = 3 ^ Fintype.card J := by
  classical
  let g (i : J) (b : Bool) := (2:Nat) ^ (if b = y i then 1 else 0 : Nat)
  have each (i : J) : ∑ b, g i b = 3 := by
    simp only [Fintype.sum_bool, g]
    cases y i <;> decide
  calc
    _ = ∑ x : J → Bool, ∏ i, g i (x i) := by
      simp only [g, Finset.prod_pow_eq_pow_sum, score]
    _ = ∏ i, ∑ b, g i b := (Fintype.prod_sum g).symm
    _ = _ := by simp only [each, Finset.prod_const, Finset.card_univ]

theorem tangent (u r : Nat) : 2^r * (u+1) ≤ 2^u + 2^r * r := by
  by_cases h : r ≤ u
  · obtain ⟨s, rfl⟩ := Nat.exists_eq_add_of_le h
    have bound : s+1 ≤ 2^s := by
      induction s with
      | zero => decide
      | succ j ih => rw [pow_succ]; omega
    have b := Nat.mul_le_mul_left (2^r) bound
    rw [pow_add]
    calc
      _ = 2^r * (s+1) + 2^r * r := by ring
      _ ≤ _ := Nat.add_le_add_right b _
  · exact (Nat.mul_le_mul_left (2^r) (show u+1 ≤ r by omega)).trans (Nat.le_add_left _ _)

theorem mean (s : A → Nat) (r : Nat)
    (h : Fintype.card A * r ≤ ∑ x, s x) :
    Fintype.card A * 2^r ≤ ∑ x, 2^s x := by
  have b := Finset.sum_le_sum (s := Finset.univ) (fun x _ => tangent (s x) r)
  simp only [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_const, Finset.card_univ,
    nsmul_eq_mul, Nat.cast_id, mul_one] at b
  rw [mul_add] at b
  have c := Nat.mul_le_mul_left (2^r) h
  rw [mul_comm (Fintype.card A)]
  omega

/-- Use triples to keep the mean exponent integral. -/
theorem triple (s : A → Nat) (k : Nat)
    (h : Fintype.card A * (2*k) ≤ 3 * ∑ x, s x) :
    (Fintype.card A)^3 * 2^(2*k) ≤ (∑ x, 2^s x)^3 := by
  let f (p : A × A × A) := s p.1 + s p.2.1 + s p.2.2
  have size : Fintype.card (A × A × A) = (Fintype.card A)^3 := by
    rw [Fintype.card_prod, Fintype.card_prod]
    ring
  have sum : (∑ p, f p) = (Fintype.card A)^2 * (3 * ∑ x, s x) := by
    simp only [Fintype.sum_prod_type, f, Finset.sum_add_distrib, Finset.sum_const,
      Finset.card_univ, Fintype.card_prod, nsmul_eq_mul, Nat.cast_id, ← Finset.mul_sum, ← Finset.sum_mul]
    ring
  have powers : (∑ p, 2^f p) = (∑ x, 2^s x)^3 := by
    simp only [Fintype.sum_prod_type, f, pow_add, ← Finset.mul_sum, ← Finset.sum_mul]
    ring
  rw [← powers, ← size]
  apply mean
  rw [sum, size]
  calc
    _ = (Fintype.card A)^2 * (Fintype.card A * (2*k)) := by ring
    _ ≤ _ := Nat.mul_le_mul_left _ h

/-- A fixed scan after averaging, with one message for all choices of the query.
    Neither the cut state nor the decoding rule has to be linear. -/
theorem index [DecidableEq J] (enc : (J → Bool) → Q) (guess : Q → J → Bool)
    (avg : 2 ^ Fintype.card J * (2 * Fintype.card J) ≤
      3 * ∑ x, score x (guess (enc x))) :
    32 ^ Fintype.card J ≤ Fintype.card Q ^ 3 * 27 ^ Fintype.card J := by
  classical
  let s (x : J → Bool) := score x (guess (enc x))
  have upper : (∑ x, 2^s x) ≤ Fintype.card Q * 3^Fintype.card J := by
    calc
      _ ≤ ∑ x : J → Bool, ∑ q : Q, 2^score x (guess q) := by
        apply Finset.sum_le_sum
        intro x _
        exact Finset.single_le_sum (f := fun q => 2^score x (guess q))
          (fun _ _ => Nat.zero_le _) (Finset.mem_univ (enc x))
      _ = _ := by rw [Finset.sum_comm]; simp [mass]
  have size : Fintype.card (J → Bool) = 2 ^ Fintype.card J := by simp
  have h := triple s (Fintype.card J) (by rw [size]; exact avg)
  rw [size] at h
  calc
    _ = (2 ^ Fintype.card J)^3 * 2^(2*Fintype.card J) := by
      rw [← pow_mul, mul_comm (Fintype.card J), pow_mul, pow_mul, ← mul_pow]
      rfl
    _ ≤ _ := h
    _ ≤ _ := Nat.pow_le_pow_left upper 3
    _ = _ := by
      rw [mul_pow, ← pow_mul, mul_comm (Fintype.card J), pow_mul]
      rfl

/-- Public randomness may correlate all transitions. The same data and query
    domains work for every seed because the schedule is fixed first. -/
theorem coins [DecidableEq J] {R : Type} [Fintype R] [Nonempty R]
    (enc : R → (J → Bool) → Q) (guess : R → Q → J → Bool)
    (perWord : ∀ x i, Fintype.card R * 2 ≤
      3 * ∑ r, (if x i = guess r (enc r x) i then 1 else 0 : Nat)) :
    32 ^ Fintype.card J ≤ Fintype.card Q ^ 3 * 27 ^ Fintype.card J := by
  classical
  let hits (r : R) (x : J → Bool) (i : J) := if x i = guess r (enc r x) i then 1 else 0
  let N := 2 ^ Fintype.card J * (2 * Fintype.card J)
  have sumBounds : Fintype.card R * N ≤
      ∑ r, 3 * ∑ x : J → Bool, score x (guess r (enc r x)) := by
    calc
      _ = ∑ _x : J → Bool, ∑ _i : J, Fintype.card R * 2 := by
        simp [N]; ring
      _ ≤ ∑ x : J → Bool, ∑ i, 3 * ∑ r, hits r x i :=
        Finset.sum_le_sum (fun x _ => Finset.sum_le_sum (fun i _ => perWord x i))
      _ = 3 * ∑ x : J → Bool, ∑ r, ∑ i, hits r x i := by
        simp only [← Finset.mul_sum]
        exact congrArg (3 * ·) (Finset.sum_congr rfl (fun x _ => Finset.sum_comm))
      _ = _ := by rw [Finset.sum_comm, ← Finset.mul_sum]; rfl
  by_contra h
  have smaller (r : R) : 3 * (∑ x : J → Bool, score x (guess r (enc r x))) < N :=
    Nat.lt_of_not_le (fun a => h (index (enc r) (guess r) a))
  have bad := Finset.sum_lt_sum_of_nonempty (s := Finset.univ) Finset.univ_nonempty
    (fun r _ => smaller r)
  simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, Nat.cast_id] at bad
  exact (Nat.not_lt_of_le sumBounds) bad

#print axioms coins
#print axioms mass
#print axioms tangent
#print axioms mean
#print axioms triple
#print axioms index
end RandomRim
