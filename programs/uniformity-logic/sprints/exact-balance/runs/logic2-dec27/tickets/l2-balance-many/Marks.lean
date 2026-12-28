import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! In a projection with three marks available, a pair of heights would
have a dyadic member. This lemma excludes the pair for every even
exponent at least four without appealing to Fermat's Last Theorem. -/
namespace BalanceMany

private lemma four {n e : ℕ} (dvd : n ∣ 2^e) (big : 2 < n) : 4 ∣ n := by
  obtain ⟨k,_,rfl⟩ := (Nat.dvd_prime_pow Nat.prime_two).mp dvd
  have low : 2 ≤ k := by
    by_contra lt
    have : 2^k ≤ 2^1 := Nat.pow_le_pow_right (by decide) (by omega)
    omega
  exact pow_dvd_pow 2 low

private lemma wide {d x h : ℕ} (hd : 2 ≤ d) (hx : 1 ≤ x) (lt : x < h) :
    x^d + 2 < h^d := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hd
  rw [pow_add, pow_add]
  have m := Nat.mul_le_mul_left (x^2) (Nat.pow_le_pow_left (Nat.le_of_lt lt) k)
  have pos : 1 ≤ h^k := Nat.one_le_pow _ _ (by omega)
  have inc := Nat.mul_le_mul_right (h^k) (show x^2+3 ≤ h^2 by nlinarith)
  rw [add_mul] at inc
  omega

theorem noPair {d : ℕ} (hd : 2 ≤ d) (h x : ℕ) (hx : 0 < x) (e : ℕ) :
    h^(d*2) ≠ x^(d*2)+2^e := by
  induction h using Nat.strong_induction_on generalizing x e with
  | h h ih =>
    intro eq
    have lt : x < h := by
      have pos : 0 < 2^e := Nat.two_pow_pos e
      by_contra bad
      have := Nat.pow_le_pow_left (Nat.le_of_not_gt bad) (d*2)
      omega
    have gap := wide hd hx lt
    have prod : (h^d-x^d)*(h^d+x^d) = 2^e := by
      rw [Nat.sub_mul, mul_add, mul_add, mul_comm (x^d) (h^d),
          ← pow_two, ← pow_two]
      rw [pow_mul, pow_mul] at eq
      have pos := Nat.two_pow_pos e
      omega
    have minus := four (show h^d-x^d ∣ 2^e from ⟨_,prod.symm⟩) (by omega)
    have plus := four (show h^d+x^d ∣ 2^e from ⟨_,by rw [mul_comm]; exact prod.symm⟩) (by omega)
    obtain ⟨a,ha⟩ := Nat.prime_two.dvd_of_dvd_pow (show 2 ∣ h^d by omega)
    obtain ⟨b,hb⟩ := Nat.prime_two.dvd_of_dvd_pow (show 2 ∣ x^d by omega)
    rw [ha,hb,mul_pow,mul_pow] at eq
    have dvd : 2^(d*2) ∣ 2^e :=
      (Nat.dvd_add_right (dvd_mul_right _ (b^(d*2)))).mp (eq ▸ dvd_mul_right _ (a^(d*2)))
    obtain ⟨k,_,e'⟩ := (Nat.dvd_prime_pow Nat.prime_two).mp dvd
    have ek : d*2 = k := Nat.pow_right_injective (by decide : 2 ≤ 2) e'
    have cut : d*2 ≤ e := by omega
    obtain ⟨r,er⟩ := Nat.exists_eq_add_of_le cut
    rw [er,pow_add,← mul_add] at eq
    exact ih a (by omega) b (by omega) r (Nat.eq_of_mul_eq_mul_left (Nat.two_pow_pos _) eq)

/-- Each change in the projected sum needs a new mark. The last projection
uses at most three marks per surviving summand. -/
theorem firstBudget {t : ℕ} (ht : 1 ≤ t) (count : ℕ → ℕ)
    (step : ∀ j < 3*(t-1), count j < count (j+1))
    (last : count (3*(t-1)) ≤ 3*t) : count 0 ≤ 3 := by
  have inc (j : ℕ) (hj : j ≤ 3*(t-1)) : count 0 + j ≤ count j := by
    induction j with
    | zero => simp
    | succ i ih =>
      have := step i (by omega)
      have := ih (by omega)
      omega
  have := inc _ le_rfl
  omega

#print axioms noPair
#print axioms firstBudget
end BalanceMany
