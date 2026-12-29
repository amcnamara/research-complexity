import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/- A is the class of admissible affine transcripts (indicator and mass).
   Z is the class of single zero-answer indicators.
   The assigned mass ignores ordinary decisions. -/
namespace AffinePaths
variable {X : Type}
variable (A : (X → ℤ) → ℕ → Prop) (Z : (X → ℤ) → Prop)

inductive Product : ℕ → (X → ℤ) → Prop
  | empty : Product 0 (fun _ => 1)
  | next {j p z} : Product j p → Z z → Product (j+1) (fun x => p x * z x)

inductive Reads : (X → ℤ) → ℕ → ℕ → (X → ℤ) → Prop
  | stop {h m r} (b : ℤ) : A h m → b.natAbs = 1 → Reads h m r (fun _ => b)
  | partition {h m r h₀ h₁ m₀ m₁ f₀ f₁ f} :
      m = m₀ + m₁ →
      (∀ x, h x * f x = h₀ x * f₀ x + h₁ x * f₁ x) →
      Reads h₀ m₀ r f₀ → Reads h₁ m₁ r f₁ → Reads h m r f
  | ask {h m r z f₀ f₁} :
      Z z → Reads h m r f₀ → Reads h m r f₁ →
      Reads h m (r+1) (fun x => z x * f₀ x + (1 - z x) * f₁ x)

variable [Fintype X]

def corr (s h p f : X → ℤ) : ℤ := ∑ x, s x * h x * p x * f x

/-- An ordinary question costs three terms. A partition costs its mass,
regardless of how its two subtrees choose later questions.
The normalization u,v permits rational discrepancy bounds. -/
theorem reduce (s : X → ℤ) (R u v : ℕ)
    (localBound : ∀ h m, A h m → ∀ j p, Product Z j p → j ≤ R →
      (∑ x, s x * h x * p x).natAbs * u ≤ v * m)
    {h m r f} (reader : Reads A Z h m r f) {j p}
    (hp : Product Z j p) (budget : j + r ≤ R) :
    (corr s h p f).natAbs * u ≤ 3^r * v * m := by
  induction reader generalizing j p with
  | @stop h m r b ha hb =>
    unfold corr
    rw [← Finset.sum_mul, Int.natAbs_mul, hb, mul_one]
    have h1 : 1 ≤ 3^r := Nat.one_le_pow _ _ (by decide)
    exact le_trans (localBound h m ha j p hp (by omega))
      (by rw [mul_assoc]; exact Nat.le_mul_of_pos_left _ h1)
  | @partition h m r h₀ h₁ m₀ m₁ f₀ f₁ f hm split _ _ ih₀ ih₁ =>
    have he : corr s h p f = corr s h₀ p f₀ + corr s h₁ p f₁ := by
      unfold corr
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro x _
      calc
        _ = s x * p x * (h x * f x) := by ring
        _ = _ := by rw [split x]; ring
    rw [he, hm, Nat.mul_add]
    have tri := Nat.mul_le_mul_right u (Int.natAbs_add_le (corr s h₀ p f₀) (corr s h₁ p f₁))
    rw [Nat.add_mul] at tri
    exact tri.trans (Nat.add_le_add (ih₀ hp budget) (ih₁ hp budget))
  | @ask h m r z f₀ f₁ hz _ _ ih₀ ih₁ =>
    let q := fun x => p x * z x
    have hq : Product Z (j+1) q := .next hp hz
    have he : corr s h p (fun x => z x * f₀ x + (1 - z x) * f₁ x) =
        corr s h q f₀ + corr s h p f₁ - corr s h q f₁ := by
      unfold corr
      rw [← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
      apply Finset.sum_congr rfl
      intro x _
      dsimp [q]
      ring
    have a := ih₀ hq (by omega)
    have b := ih₁ hp (by omega)
    have c := ih₁ hq (by omega)
    have tri := Int.natAbs_add_le (corr s h q f₀) (corr s h p f₁)
    have sub := Int.natAbs_sub_le (corr s h q f₀ + corr s h p f₁) (corr s h q f₁)
    have hmul := Nat.mul_le_mul_right u (sub.trans (Nat.add_le_add_right tri _))
    rw [Nat.add_mul, Nat.add_mul] at hmul
    rw [he, show 3^(r+1)*v*m = 3 * (3^r*v*m) by ring]
    omega

#print axioms reduce
end AffinePaths
