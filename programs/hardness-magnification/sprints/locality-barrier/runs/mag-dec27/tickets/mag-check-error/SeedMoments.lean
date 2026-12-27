import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Uniform finite seeds. After fixing a distinct input the hit test can
   differ by edge, or be identical on many edges. The seed coordinates
   for the edges, the groups and the parity rows are separate. -/
namespace IndependentRows
open Finset

variable {Ω I E G : Type*} [Fintype Ω] [Fintype I] [DecidableEq I]
  [Fintype E] [DecidableEq E] [Fintype G] [DecidableEq G]

noncomputable def avg (f : Ω → ℝ) : ℝ := (∑ x, f x) / Fintype.card Ω

private lemma factor (f : I → Ω → ℝ) :
    avg (fun x : I → Ω => ∏ i, f i (x i)) = ∏ i, avg (f i) := by
  unfold avg
  rw [prod_div_distrib, Fintype.prod_sum (κ := fun _ => Ω) f,
    prod_const, card_univ, Fintype.card_fun, Nat.cast_pow]

private lemma affine_avg [Nonempty Ω] (f : Ω → ℝ) (a b : ℝ) :
    avg (fun x => a + b * f x) = a + b * avg f := by
  have h : (Fintype.card Ω : ℝ) ≠ 0 := by positivity
  unfold avg
  rw [sum_add_distrib, sum_const, card_univ, nsmul_eq_mul, ← mul_sum,
    add_div, mul_div_cancel_left₀ _ h, mul_div_assoc]

def ind (b : Bool) : ℝ := if b then 1 else 0

private lemma all_test (f : I → Ω → Bool) :
    avg (fun x : I → Ω => ind (decide (∀ i, f i (x i) = true))) =
      ∏ i, avg (fun ω => ind (f i ω)) := by
  rw [← factor (fun i ω => ind (f i ω))]
  apply congrArg avg
  funext x
  by_cases h : ∀ i, f i (x i) = true
  · simp [ind, h]
  · have h' := h
    push_neg at h'
    obtain ⟨i, hi⟩ := h'
    have zero : (∏ j, ind (f j (x j))) = 0 :=
      prod_eq_zero (mem_univ i) (by simp [ind, hi])
    rw [zero]
    simp [h, ind]

/-- A flip of one coefficient with nonzero difference bit gives the
    permutation required in this lemma, separately at every edge. -/
theorem all_zero_probability [Nonempty Ω] (pass : Ω → Bool)
    (flip : Ω ≃ Ω) (switch : ∀ ω, pass (flip ω) = !(pass ω)) :
    avg (fun x : I → Ω => ind (decide (∀ i, pass (x i) = true))) =
    (1 / 2 : ℝ) ^ Fintype.card I := by
  have fair : avg (fun x => ind (pass x)) = 1 / 2 := by
    have eq : avg (fun x => ind (pass (flip x))) = avg (fun x => ind (pass x)) :=
      congrArg (fun a : ℝ => a / Fintype.card Ω) (flip.sum_comp (fun x => ind (pass x)))
    have iden : (fun x => ind (pass (flip x))) = (fun x => 1 + (-1) * ind (pass x)) := by
      funext x
      rw [switch]
      cases pass x <;> norm_num [ind]
    rw [iden, affine_avg] at eq
    linarith
  rw [all_test (I := I) (fun _ => pass)]
  simp only [fair, prod_const, card_univ]

def hits (test : E → Ω → Bool) (x : G → E → Ω) : ℕ :=
  ∑ g, ∑ e, (test e (x g e)).toNat

def clean (test : E → Ω → Bool) (x : G → E → Ω) : ℕ :=
  ∑ g, (decide (∀ e, test e (x g e) = false)).toNat

/-- Exact moments needed for both tails. The two statistics need not
    be independent of each other. -/
theorem moments [Nonempty Ω] (test : E → Ω → Bool) (θ : ℝ)
    (p : ∀ e, avg (fun x => ind (test e x)) = θ) :
    avg (fun x : G → E → Ω => (2 : ℝ) ^ hits test x) =
      ((1 + θ) ^ Fintype.card E) ^ Fintype.card G ∧
    avg (fun x : G → E → Ω => (1/2 : ℝ) ^ clean test x) =
      (1 - (1 - θ) ^ Fintype.card E / 2) ^ Fintype.card G := by
  have h : ∀ e, avg (fun x => (2 : ℝ) ^ (test e x).toNat) = 1 + θ := by
    intro e
    have h' : (fun x => (2 : ℝ) ^ (test e x).toNat) =
        (fun x => 1 + 1 * ind (test e x)) := by
      funext x
      cases test e x <;> norm_num [ind]
    rw [h', affine_avg, one_mul, p]
  have g : ∀ e, avg (fun x => ind (!(test e x))) = 1 - θ := by
    intro e
    have g' : (fun x => ind (!(test e x))) = (fun x => 1 + (-1) * ind (test e x)) := by
      funext x
      cases test e x <;> norm_num [ind]
    rw [g', affine_avg, p]
    ring
  have q : avg (fun x : E → Ω => ind (decide (∀ e, test e (x e) = false))) =
      (1 - θ) ^ Fintype.card E := by
    have u := all_test (fun e x => !(test e x))
    simpa only [Bool.not_eq_true', g, prod_const, card_univ] using u
  constructor
  · simp only [hits, ← prod_pow_eq_pow_sum]
    rw [factor (fun (_ : G) (y : E → Ω) => ∏ e, (2 : ℝ) ^ (test e (y e)).toNat)]
    simp only [factor (fun e x => (2 : ℝ) ^ (test e x).toNat), h, prod_const, card_univ]
  · let b := fun x : E → Ω => decide (∀ e, test e (x e) = false)
    have val : avg (fun y => (1/2 : ℝ) ^ (b y).toNat) =
        1 - (1 - θ) ^ Fintype.card E / 2 := by
      have a : (fun y => (1/2 : ℝ) ^ (b y).toNat) = (fun y => 1 + (-1/2) * ind (b y)) := by
        funext y
        cases b y <;> norm_num [ind]
      rw [a, affine_avg]
      change avg (fun x => ind (b x)) = _ at q
      rw [q]
      ring
    simp only [clean, ← prod_pow_eq_pow_sum]
    rw [factor (fun (_ : G) y => (1/2 : ℝ) ^ (b y).toNat)]
    simp only [val, prod_const, card_univ]

#print axioms all_zero_probability
#print axioms moments
end IndependentRows
