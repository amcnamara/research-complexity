import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
open Finset Fintype

namespace WinnerCheck

/-- The positions in F admit a short list index. -/
def bits {p : ℕ} (m : ℕ) (F : Finset (Fin p)) (i : Fin p) :=
  if i ∈ F then m / 8 else m

/-- Allow a full side string and even p flags besides the word indices. -/
theorem budget {p m : ℕ} (hm : 128 ≤ m) (F : Finset (Fin p)) (hf : p ≤ 6 * F.card) :
    2 * p + ∑ i, bits m F i ≤ 7 * p * m / 8 := by
  have eq : (∑ i, (bits m F i + if i ∈ F then m - m / 8 else 0)) =
      ∑ _ : Fin p, m := by
    apply Finset.sum_congr rfl
    intro i _
    by_cases h : i ∈ F <;> simp [bits, h]
    omega
  rw [Finset.sum_add_distrib, Finset.sum_ite_mem, Finset.univ_inter] at eq
  rw [Finset.sum_const_nat (m := m - m / 8) (fun _ _ => rfl),
      Finset.sum_const_nat (m := m) (fun _ _ => rfl), Finset.card_univ, Fintype.card_fin] at eq
  have h₁ := Nat.mul_le_mul_right m hf
  have h₂ := Nat.mul_le_mul_left F.card (Nat.mul_div_le m 8)
  have h₃ := Nat.mul_le_mul_left p hm
  rw [Nat.mul_sub] at eq
  rw [show 6 * F.card * m = 6 * (F.card * m) by ring] at h₁
  rw [show F.card * (8 * (m / 8)) = 8 * (F.card * (m / 8)) by ring] at h₂
  rw [show 7 * p * m = 7 * (p * m) by ring]
  omega

/-- X indexes exceptional word tuples, A the realized schedules of sides and flags.
    A step can depend arbitrarily on past observations. Equal indices at equal
    histories must recover equal observations. Only the entire trace together
    with the schedule needs to determine the tuple. -/
theorem exceptionCount {p m : ℕ} (hm : 128 ≤ m)
    {X A W : Type} [Fintype X] [Fintype A]
    (small : Fintype.card A ≤ 2 ^ (2*p))
    (F : A → Finset (Fin p)) (many : ∀ a, p ≤ 6 * (F a).card)
    (schedule : X → A) (obs : X → Fin p → W) (idx : X → Fin p → ℕ)
    (bound : ∀ x i, idx x i < 2 ^ bits m (F (schedule x)) i)
    (step : ∀ x y, schedule x = schedule y → ∀ i, (∀ j < i, obs x j = obs y j) →
      idx x i = idx y i → obs x i = obs y i)
    (unique : ∀ x y, schedule x = schedule y → obs x = obs y → x = y) :
    Fintype.card X ≤ 2 ^ (7*p*m/8) := by
  classical
  let T := Σ a : A, (i : Fin p) → Fin (2 ^ bits m (F a) i)
  let pack : X → T := fun x => ⟨schedule x, fun i => ⟨idx x i, bound x i⟩⟩
  have inj : Function.Injective pack := by
    intro x y e
    have a : schedule x = schedule y := congrArg Sigma.fst e
    apply unique x y a
    funext i
    induction i using WellFoundedLT.induction with
    | ind i ih =>
      exact step x y a i ih (congrArg (fun z : T => (z.2 i).val) e)
  refine (Fintype.card_le_of_injective pack inj).trans ?_
  dsimp only [T]
  rw [Fintype.card_sigma]
  let k := 7*p*m/8 - 2*p
  have limit (a : A) :
      Fintype.card ((i : Fin p) → Fin (2 ^ bits m (F a) i)) ≤ 2 ^ k := by
    simp only [Fintype.card_pi, Fintype.card_fin, Finset.prod_pow_eq_pow_sum]
    apply Nat.pow_le_pow_right (by decide)
    have h := budget hm (F a) (many a)
    dsimp [k]
    omega
  refine (Finset.sum_le_sum (fun a _ => limit a)).trans ?_
  rw [Finset.sum_const_nat (m := 2 ^ k) (fun _ _ => rfl), Finset.card_univ]
  refine (Nat.mul_le_mul_right (2 ^ k) small).trans ?_
  rw [← pow_add]
  apply Nat.pow_le_pow_right (by decide)
  have h := Nat.mul_le_mul_left p hm
  rw [show 7*p*m = 7*(p*m) by ring]
  dsimp [k]
  rw [show 7*p*m = 7*(p*m) by ring]
  omega

#print axioms exceptionCount
end WinnerCheck
