import Mathlib.Data.Nat.Basic
import Mathlib.Order.Monotone.Basic
import Mathlib.Tactic.Linarith

namespace SquareClock

private theorem square_le_exp (j : ℕ) (h : 4 ≤ j) : j * j ≤ 2 ^ j := by
  induction j, h using Nat.le_induction with
  | base => decide
  | succ k hk ih =>
    rw [pow_succ]
    nlinarith

/-- The image of even one exponentially sparse infinite schedule under an
    arbitrary strictly increasing map cannot contain all multiples of n.
    The first n+5 positive multiples already suffice for a contradiction. -/
theorem missingMultiple {t F : ℕ → ℕ} (order : StrictMono t)
    (sparse : ∀ k, 2 ^ k ≤ t k) (growth : StrictMono F) (n : ℕ) (pos : 0 < n) :
    ∃ j ≤ n + 4, ∀ k, F (t k) ≠ (j+1) * n := by
  by_contra neg
  have all : ∀ j ≤ n + 4, ∃ k, F (t k) = (j+1) * n := by
    intro j hj
    by_contra no
    exact neg ⟨j, hj, fun k h => no ⟨k, h⟩⟩
  have lower : ∀ j ≤ n + 4, ∃ k, j ≤ k ∧ F (t k) = (j+1) * n := by
    intro j
    induction j with
    | zero =>
      intro hj
      obtain ⟨k, h⟩ := all 0 hj
      exact ⟨k, Nat.zero_le _, h⟩
    | succ j ih =>
      intro hj
      obtain ⟨a, ha, ea⟩ := ih (by omega)
      obtain ⟨b, eb⟩ := all (j+1) hj
      have lt : F (t a) < F (t b) := by
        rw [ea, eb]
        exact Nat.mul_lt_mul_of_pos_right (Nat.lt_succ_self _) pos
      have ab := order.lt_iff_lt.mp (growth.lt_iff_lt.mp lt)
      exact ⟨b, by omega, eb⟩
  obtain ⟨k, hk, eq⟩ := lower (n+4) le_rfl
  have gap := square_le_exp (n+4) (by omega)
  have bound : 2 ^ (n+4) ≤ (n+4+1)*n :=
    (Nat.pow_le_pow_right (by decide : 0 < 2) hk).trans
      ((sparse k).trans ((growth.id_le (t k)).trans eq.le))
  nlinarith

/-- S already includes the effective lower cutoff defining the additive tail.
    The period can be any positive member. No uniform bound on it is used. -/
theorem residue {S : ℕ → Prop} {p : ℕ} (period : S p)
    (closed : ∀ x y, S x → S y → S (x+y)) (n : ℕ) :
    S n ↔ ∃ j ≤ n, S j ∧ j % p = n % p := by
  refine ⟨fun h => ⟨n, le_rfl, h, rfl⟩, ?_⟩
  rintro ⟨j, small, yes, same⟩
  have grow (k : ℕ) : S (j + p*k) := by
    induction k with
    | zero => simpa
    | succ k ih =>
      rw [Nat.mul_succ, ← Nat.add_assoc]
      exact closed _ _ ih period
  have eq : j + p * (n / p - j / p) = n := by
    have bound := Nat.div_le_div_right (c := p) small
    have plus := congrArg (p * ·) (Nat.add_sub_of_le bound)
    dsimp only at plus
    rw [Nat.mul_add] at plus
    have a := Nat.mod_add_div j p
    have b := Nat.mod_add_div n p
    omega
  exact eq ▸ grow (n / p - j / p)

#print axioms missingMultiple
#print axioms residue
end SquareClock
