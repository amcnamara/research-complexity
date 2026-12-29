import Mathlib.Analysis.SpecialFunctions.Trigonometric.Series
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

namespace OrderRim

open Real
variable {J Q : Type} [Fintype J] [Fintype Q] [DecidableEq J]

def sign (a b : Bool) : ℝ := if a = b then 1 else -1

def score (x y : J → Bool) : ℝ := ∑ i, sign (x i) (y i)

theorem exponential (y : J → Bool) (t : ℝ) :
    (∑ x : J → Bool, exp (t * score x y)) ≤
      (Fintype.card (J → Bool) : ℝ) * exp (Fintype.card J * (t^2/2)) := by
  let f (i : J) (b : Bool) := exp (t * sign b (y i))
  have one (i : J) : ∑ b, f i b = 2 * cosh t := by
    simp only [Fintype.sum_bool, f, sign, cosh_eq]
    cases y i <;> simp <;> ring
  calc
    _ = ∑ x : J → Bool, ∏ i, f i (x i) := by
      simp only [score, Finset.mul_sum, Real.exp_sum, f]
    _ = ∏ i, ∑ b, f i b := (Fintype.prod_sum f).symm
    _ = (2 * cosh t) ^ Fintype.card J := by
      simp only [one, Finset.prod_const, Finset.card_univ]
    _ ≤ (2 * exp (t^2/2)) ^ Fintype.card J := by
      exact pow_le_pow_left₀ (mul_nonneg (by norm_num) (cosh_pos t).le)
        (mul_le_mul_of_nonneg_left (cosh_le_exp_half_sq t) (by norm_num)) _
    _ = _ := by simp [Real.exp_nat_mul, mul_pow]

/-- Summed bias against all coordinate queries, with an arbitrary message.
    This uses a tangent to exp at the desired upper bound. -/
theorem bias [Nonempty Q] (send : (J → Bool) → Q) (guess : Q → J → Bool)
    (t : ℝ) (ht : 0 < t) :
    (∑ x : J → Bool, score x (guess (send x))) ≤
      (Fintype.card (J → Bool) : ℝ) * (log (Fintype.card Q) / t + Fintype.card J * t / 2) := by
  classical
  let s (x : J → Bool) := score x (guess (send x))
  let L := log (Fintype.card Q) + Fintype.card J * (t^2/2)
  let N := (Fintype.card (J → Bool) : ℝ)
  have mass : (∑ x : J → Bool, exp (t * s x)) ≤ N * exp L := by
    calc
      _ ≤ ∑ x : J → Bool, ∑ q : Q, exp (t * score x (guess q)) := by
        apply Finset.sum_le_sum
        intro x _
        exact Finset.single_le_sum (f := fun q => exp (t * score x (guess q)))
          (fun _ _ => (exp_pos _).le) (Finset.mem_univ (send x))
      _ ≤ ∑ _q : Q, N * exp (Fintype.card J * (t^2/2)) := by
        rw [Finset.sum_comm]
        exact Finset.sum_le_sum (fun q _ => exponential (guess q) t)
      _ = _ := by
        have hp : 0 < (Fintype.card Q : ℝ) := by positivity
        simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, L, exp_add, exp_log hp]
        ring
  have line (x : J → Bool) : (t * s x - L + 1) * exp L ≤ exp (t * s x) := by
    calc
      _ ≤ exp (t * s x - L) * exp L :=
        mul_le_mul_of_nonneg_right (Real.add_one_le_exp _) (exp_pos L).le
      _ = _ := by rw [← exp_add, sub_add_cancel]
  have avg := (Finset.sum_le_sum (s := Finset.univ) (fun x _ => line x)).trans mass
  rw [← Finset.sum_mul] at avg
  have h := le_of_mul_le_mul_right avg (exp_pos L)
  simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
    Finset.sum_const, Finset.card_univ, nsmul_eq_mul, mul_one] at h
  have b : t * (∑ x, s x) ≤ N * L := by unfold N at *; linarith
  apply le_of_mul_le_mul_left _ ht
  refine b.trans_eq ?_
  unfold L N
  field_simp
  ring

def accept (b : Bool) : ℝ := if b then 1 else 0

def toggle (i : J) (x : J → Bool) := Function.update x i (!x i)

omit [Fintype J] in
theorem twice (i : J) (x : J → Bool) : toggle i (toggle i x) = x := by
  simp [toggle]

def switch (i : J) : (J → Bool) ≃ (J → Bool) :=
  ⟨toggle i, toggle i, twice i, twice i⟩

/-- For a fixed suffix with a queried late one, compare forcing its early
    partner to one versus zero. Summing over both early-bit values gives
    the signed prediction score. -/
theorem force (i : J) (f : (J → Bool) → Bool) :
    (∑ x : J → Bool, (accept (f (Function.update x i true)) -
      accept (f (Function.update x i false)))) = ∑ x, sign (x i) (f x) := by
  let v (x : J → Bool) := sign (x i) (f x)
  have pair (x : J → Bool) :
      accept (f (Function.update x i true)) - accept (f (Function.update x i false)) =
        (v x + v (switch i x)) / 2 := by
    change _ = (sign (x i) (f x) + sign (toggle i x i) (f (toggle i x))) / 2
    unfold toggle
    rw [Function.update_self]
    cases h : x i
    · rw [show Function.update x i false = x by rw [← h, Function.update_eq_self]]
      simp only [Bool.not_false]
      cases f x <;> cases f (Function.update x i true) <;> norm_num [sign, accept]
    · rw [show Function.update x i true = x by rw [← h, Function.update_eq_self]]
      simp only [Bool.not_true]
      cases f x <;> cases f (Function.update x i false) <;> norm_num [sign, accept]
  simp_rw [pair]
  simp only [div_eq_mul_inv]
  rw [← Finset.sum_mul, Finset.sum_add_distrib, Equiv.sum_comp]
  change ((∑ x, v x) + ∑ x, v x) * (2:ℝ)⁻¹ = ∑ x, v x
  ring

theorem conditioned [Nonempty Q] (send : (J → Bool) → Q) (guess : Q → J → Bool)
    (t : ℝ) (ht : 0 < t) :
    (∑ i, ∑ x : J → Bool, (accept (guess (send (Function.update x i true)) i) -
      accept (guess (send (Function.update x i false)) i))) ≤
      (Fintype.card (J → Bool) : ℝ) * (log (Fintype.card Q) / t + Fintype.card J * t / 2) := by
  calc
    _ = ∑ i, ∑ x : J → Bool, sign (x i) (guess (send x) i) :=
      Finset.sum_congr rfl (fun i _ => force i (fun x => guess (send x) i))
    _ ≤ _ := by rw [Finset.sum_comm]; exact bias send guess t ht

#print axioms twice
#print axioms force
#print axioms conditioned
#print axioms exponential
#print axioms bias
end OrderRim
