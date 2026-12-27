import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-!
Exact integer form of the tail in (4)-(5) of scatter.md, before conditioning.
An independent label for each slot (a,j) is translated by a permutation for
each z. No independence across z. A colour is one fixed physical owner.
-/

namespace Fragments
open Finset
variable {A J Z D : Type} [Fintype A] [Fintype J] [Fintype D]
  [DecidableEq A] [DecidableEq J]

def count {U : Type} [Fintype U] (f : U → Bool) (b : Bool) : ℕ :=
  ∑ i, if f i = b then 1 else 0

def weight (c b : Bool) : ℕ := if c = b then 6 else 9

private theorem one (side : D → Bool) (b : Bool) (σ : D ≃ D)
    (bal : Fintype.card D ≤ 3 * count side b) :
    ∑ x, weight (side (σ x)) b ≤ 8 * Fintype.card D := by
  rw [Equiv.sum_comp σ (fun x ↦ weight (side x) b)]
  have eq : (∑ x, weight (side x) b) + 3 * count side b = Fintype.card D * 9 := by
    unfold count
    rw [mul_sum, ← sum_add_distrib]
    calc
      _ = ∑ _ : D, (9 : ℕ) := by
        apply sum_congr rfl
        intro x _
        unfold weight
        split <;> decide
      _ = _ := by simp
  omega

private theorem score_low {U : Type} [Fintype U] (f : U → Bool)
    (g : U → Bool) (q : ℕ) (hq : q ≤ Fintype.card U)
    (few : (∑ i, if f i = g i then 1 else 0 : ℕ) ≤ q) :
    6^q * 9^(Fintype.card U-q) ≤ ∏ i, weight (f i) (g i) := by
  let P := fun i ↦ f i = g i
  let l := (univ.filter P).card
  let r := (univ.filter fun i ↦ ¬ P i).card
  have left : l ≤ q := by
    rw [sum_boole, Nat.cast_id] at few
    exact few
  have both : l + r = Fintype.card U := by
    change (univ.filter P).card + (univ.filter fun i ↦ ¬ P i).card = _
    have e : (∑ i, if P i then 1 else 0 : ℕ) +
        (∑ i, if ¬ P i then 1 else 0 : ℕ) = Fintype.card U := by
      rw [← sum_add_distrib]
      calc
        _ = ∑ _ : U, (1 : ℕ) := by
          apply sum_congr rfl
          intro i _
          by_cases h : P i <;> simp [h]
        _ = _ := by simp
    simpa only [sum_boole, Nat.cast_id] using e
  unfold weight
  rw [prod_ite, prod_const, prod_const]
  change _ ≤ 6^l * 9^r
  calc
    _ = 6^l * 6^(q-l) * 9^(Fintype.card U-q) := by
      rw [← pow_add, Nat.add_sub_of_le left]
    _ ≤ 6^l * 9^(q-l) * 9^(Fintype.card U-q) :=
      Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by decide) _))
    _ = _ := by rw [Nat.mul_assoc, ← pow_add, show q-l+(Fintype.card U-q)=r by omega]

variable (side : D → Bool) (σ : Z → (D ≃ D))

def score (x : A × J → D) (z : Z) (o : A → Bool) :=
  ∏ i : A × J, weight (side (σ z (x i))) (o i.1)

theorem moment (bal : ∀ b, Fintype.card D ≤ 3 * count side b)
    (z : Z) (o : A → Bool) :
    ∑ x : A × J → D, score side σ x z o ≤
      (8 * Fintype.card D) ^ Fintype.card (A × J) := by
  let W := fun (i : A × J) (x : D) ↦ weight (side (σ z x)) (o i.1)
  change (∑ x : A × J → D, ∏ i, W i (x i)) ≤ _
  rw [← Fintype.prod_sum W]
  calc
    _ ≤ ∏ _i : A × J, 8 * Fintype.card D :=
      prod_le_prod (fun _ _ ↦ Nat.zero_le _) (fun i _ ↦ one side (o i.1) (σ z) (bal _))
    _ = _ := by simp

end Fragments

namespace Fragments
open Finset
variable {A J Z D : Type} [Fintype A] [Fintype J] [Fintype D] [Fintype Z]
  [DecidableEq A] [DecidableEq J]
variable (side : D → Bool) (σ : Z → (D ≃ D))

def minority (x : A × J → D) (z : Z) :=
  ∑ a : A, min (count (fun j : J ↦ side (σ z (x (a,j)))) true)
                   (count (fun j : J ↦ side (σ z (x (a,j)))) false)

omit [Fintype D] [Fintype Z] [DecidableEq A] [DecidableEq J] in
theorem orient (x : A × J → D) (z : Z) :
    ∃ o : A → Bool, (∑ i : A × J, if side (σ z (x i)) = o i.1 then 1 else 0 : ℕ)
        = minority side σ x z := by
  let f (a : A) (j : J) := side (σ z (x (a,j)))
  let o := fun a ↦ decide (count (f a) true ≤ count (f a) false)
  refine ⟨o, ?_⟩
  rw [Fintype.sum_prod_type]
  apply sum_congr rfl
  intro a _
  change count (f a) (o a) = min (count (f a) true) (count (f a) false)
  by_cases cmp : count (f a) true ≤ count (f a) false
  · simp [o, cmp, min_eq_left cmp]
  · simp [o, cmp, min_eq_right (le_of_not_ge cmp)]

def bad (x : A × J → D) : Prop :=
  4 * (∑ z, minority side σ x z) ≤ Fintype.card Z * Fintype.card (A × J)

omit [Fintype D] [DecidableEq J] in
/-- A poor overall split gives one poorly split layer and a choice of
    side for each block in that layer. -/
theorem large_score [Nonempty Z] (x : A × J → D) (hx : bad side σ x) :
    let t := Fintype.card (A × J)
    6^(t/4) * 9^(t-t/4) ≤ ∑ z, ∑ o, score side σ x z o := by
  let t := Fintype.card (A × J)
  have h : (∑ z, 4 * minority side σ x z) ≤ ∑ _z : Z, t := by
    rw [← mul_sum, sum_const, card_univ, nsmul_eq_mul, Nat.cast_id]
    exact hx
  obtain ⟨z,hz,hsmall⟩ := exists_le_of_sum_le univ_nonempty h
  obtain ⟨o,ho⟩ := orient side σ x z
  have hq : (∑ i : A × J, if side (σ z (x i)) = o i.1 then 1 else 0 : ℕ) ≤ t/4 := by
    rw [ho]
    omega
  refine le_trans ?_ (single_le_sum (f := fun z ↦ ∑ o, score side σ x z o)
    (fun _ _ ↦ Nat.zero_le _) hz)
  refine le_trans ?_ (single_le_sum (f := score side σ x z)
    (fun _ _ ↦ Nat.zero_le _) (mem_univ o))
  exact score_low (fun i ↦ side (σ z (x i))) (fun i ↦ o i.1) (t/4)
    (Nat.div_le_self _ _) hq

/-- For t a multiple of four, the exponential ratio in this integer
    bound is (8^4/(6*9^3))^(t/4). The union is over layers and
    orientations only. The same family of labels x is used on every layer. -/
theorem tail [Nonempty Z] (bal : ∀ b, Fintype.card D ≤ 3 * count side b)
    (poor : Finset (A × J → D)) (hp : ∀ x ∈ poor, bad side σ x) :
    let t := Fintype.card (A × J)
    poor.card * (6^(t/4) * 9^(t-t/4)) ≤
      Fintype.card Z * 2^Fintype.card A * (8 * Fintype.card D)^t := by
  let t := Fintype.card (A × J)
  let cap := (8 * Fintype.card D)^t
  calc
    _ = ∑ _x ∈ poor, 6^(t/4) * 9^(t-t/4) := by simp [t]
    _ ≤ ∑ x ∈ poor, ∑ z, ∑ o, score side σ x z o :=
      sum_le_sum (fun x hx ↦ large_score side σ x (hp x hx))
    _ ≤ ∑ x : A × J → D, ∑ z, ∑ o, score side σ x z o :=
      sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun _ _ _ ↦ Nat.zero_le _)
    _ = ∑ z, ∑ o, ∑ x : A × J → D, score side σ x z o := by
      rw [sum_comm]
      exact sum_congr rfl (fun _ _ ↦ sum_comm)
    _ ≤ ∑ _z : Z, ∑ _o : A → Bool, cap :=
      sum_le_sum fun z _ ↦ sum_le_sum fun o _ ↦ moment side σ bal z o
    _ = _ := by simp [Fintype.card_fun, cap, t, Nat.mul_assoc]

#print axioms moment
#print axioms orient
#print axioms large_score
#print axioms tail
end Fragments
