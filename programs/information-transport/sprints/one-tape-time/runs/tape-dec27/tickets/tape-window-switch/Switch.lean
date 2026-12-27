import Mathlib.Data.Nat.Choose.Factorization
import Mathlib.Data.Nat.ModEq
open Finset

/-! Arithmetic and the two orientations of a group of scans. -/
namespace WindowSwitch

theorem central (n : ℕ) : 2^n ≤ n.centralBinom := by
  induction n with
  | zero => simp
  | succ n ih =>
    apply Nat.le_of_mul_le_mul_left _ (Nat.succ_pos n)
    rw [Nat.succ_mul_centralBinom_succ, pow_succ', ← Nat.mul_assoc]
    exact Nat.mul_le_mul (by omega) ih

/-- Every candidate divides D only if the central binomial coefficient does.
The factor four is the budget of the hand argument. -/
theorem small {D K : ℕ} (pos : 0 < D) (size : D ≤ 2^K) :
    ∃ q : ℕ, 2 ≤ q ∧ q ≤ 4*(K+1) ∧ ¬q ∣ D := by
  by_contra none
  have all : ∀ q, 0 < q → q ≤ 4*(K+1) → q ∣ D := by
    intro q pq bq
    by_cases e : q = 1
    · exact e ▸ one_dvd _
    · exact Classical.byContradiction fun h => none ⟨q, by omega, bq, h⟩
  have divides : (K+1).centralBinom ∣ D := by
    apply (Nat.dvd_iff_prime_pow_dvd_dvd D _).mpr
    intro p k pp hk
    apply all _ (pow_pos pp.pos _)
    have le := (pp.pow_dvd_iff_le_factorization (Nat.centralBinom_ne_zero _)).mp hk
    have u : p ^ (K+1).centralBinom.factorization p ≤ 2*(K+1) :=
      Nat.pow_factorization_choose_le (by omega)
    exact (Nat.pow_le_pow_right pp.pos le).trans (u.trans (by omega))
  have lo := (central (K+1)).trans (Nat.le_of_dvd pos divides)
  exact Nat.not_le_of_lt (Nat.pow_lt_pow_right (by decide : 1 < 2) (Nat.lt_succ_self K))
    (lo.trans size)

def gap (x y : ℕ) := if x ≤ y then y-x else x-y

theorem collision {x y q : ℕ} (eq : y % q = x % q) : q ∣ gap x y := by
  unfold gap
  split
  · exact (Nat.modEq_iff_dvd' (by omega : x ≤ y)).mp eq.symm
  · exact (Nat.modEq_iff_dvd' (by omega : y ≤ x)).mp eq

/-- One positive Boolean result against the entire pool. W is the number
of digits in the pair. No primality, randomness or advice list of tests. -/
theorem separate {W r x : ℕ} (A : Finset ℕ) (cap : A.card ≤ r)
    (bx : x < 2^W) (ba : ∀ y ∈ A, y < 2^W) (outside : x ∉ A) :
    ∃ q v : ℕ, 2 ≤ q ∧ q ≤ 4*(W*r+1) ∧ v < q ∧
      x % q = v ∧ ∀ y ∈ A, y % q ≠ v := by
  let D := ∏ y ∈ A, gap x y
  have pos : 0 < D := by
    apply prod_pos
    intro y hy
    have ne : x ≠ y := fun e => outside (e.symm ▸ hy)
    unfold gap
    split <;> omega
  have size : D ≤ 2^(W*r) := by
    calc
      D ≤ ∏ _y ∈ A, 2^W := by
        apply prod_le_prod (fun _ _ => Nat.zero_le _)
        intro y hy
        have := ba y hy
        unfold gap
        split <;> omega
      _ = 2^(W*A.card) := by rw [prod_const, pow_mul]
      _ ≤ _ := Nat.pow_le_pow_right (by decide) (Nat.mul_le_mul_left _ cap)
  obtain ⟨q, lo, hi, avoid⟩ := small pos size
  refine ⟨q, x % q, lo, hi, Nat.mod_lt _ (by omega), rfl, ?_⟩
  intro y hy eq
  exact avoid (dvd_trans (collision eq) (dvd_prod_of_mem (gap x) hy))

/-- A chain for one tested flag. It runs across a scan for control,
or across visits to a single unchanged bit for cell transfers. The
observation at the chosen visits determines the assembled pair. -/
structure Chain (S A : Finset ℕ) (x q v : ℕ) where
  last : ℕ
  donorPair : ℕ → ℕ
  supplied : ∀ j, j ≤ last → donorPair j ∈ S
  obs : ℕ → ℕ → Bool
  reads : ∀ j, j ≤ last → obs j (donorPair j) = obs j x
  recover : ∀ y ∈ S, (∀ j, j ≤ last → obs j y = obs j x) → y = x
  switch : ∀ j, j < last → donorPair j ≠ donorPair (j+1) →
    ∃ y ∈ A, (y % q = v ↔ x % q = v)

theorem witness {S A : Finset ℕ} {W r x : ℕ} (sub : A ⊆ S) (cap : A.card ≤ r)
    (bx : x < 2^W) (ba : ∀ y ∈ A, y < 2^W)
    (tests : ∀ q v, 2 ≤ q → q ≤ 4*(W*r+1) → v < q → Chain S A x q v) :
    x ∈ S := by
  by_cases hx : x ∈ A
  · exact sub hx
  obtain ⟨q, v, lo, hi, valid, hit, miss⟩ := separate A cap bx ba hx
  let c := tests q v lo hi valid
  have fixed : ∀ j, j ≤ c.last → c.donorPair 0 = c.donorPair j := by
    intro j
    induction j with
    | zero => exact fun _ => rfl
    | succ j ih =>
      intro hj
      apply (ih (by omega)).trans
      by_contra moved
      obtain ⟨y, hy, e⟩ := c.switch j (by omega) moved
      exact miss y hy (e.mpr hit)
  have member := c.supplied 0 (Nat.zero_le _)
  have e := c.recover _ member (fun j hj => by rw [fixed j hj]; exact c.reads j hj)
  exact e ▸ member

#print axioms small
#print axioms separate
#print axioms witness

end WindowSwitch
