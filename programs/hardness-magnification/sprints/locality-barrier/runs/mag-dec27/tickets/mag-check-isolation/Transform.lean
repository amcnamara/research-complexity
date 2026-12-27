import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-! A finite certificate for the degree cost of isolating the origin on a Boolean
fiber. After translating the target to zero, supply the point identity as an
expansion indexed by rows and squarefree monomials. The zero factor is
1 + v i * w i, so in characteristic two it corresponds to inverse matching. -/

open Finset

namespace Isolation

variable {ι K : Type*} [Fintype ι] [DecidableEq ι] [CommSemiring K]

def weight (w : ι → K) (x : ι → Bool) : K := ∏ i, if x i then w i else 1

/-- Row of weights multiplied by the squarefree monomial on S. -/
def term (v : ι → K) (S : Finset ι) (x : ι → Bool) : K :=
  ∏ i, if x i then v i else if i ∈ S then 0 else 1

theorem factor (v w : ι → K) (S : Finset ι) :
    ∑ x, term v S x * weight w x =
      ∏ i, ((if i ∈ S then 0 else 1) + v i * w i) := by
  let f : ι → Bool → K := fun i b =>
    (if b then v i else if i ∈ S then 0 else 1) * (if b then w i else 1)
  calc
    _ = ∑ x : ι → Bool, ∏ i, f i (x i) := by
      simp only [term, weight, ← prod_mul_distrib, f]
    _ = ∏ i, ∑ b, f i b := (Fintype.prod_sum f).symm
    _ = _ := by
      refine prod_congr rfl fun i _ => ?_
      simp [Fintype.sum_bool, f, add_comm]

variable [DecidableEq K]

def hits (v w : ι → K) : Finset ι := univ.filter fun i => 1 + v i * w i = 0

theorem vanishing (v w : ι → K) (S : Finset ι) (h : S.card < (hits v w).card) :
    ∑ x, term v S x * weight w x = 0 := by
  have hn : ¬hits v w ⊆ S := fun hs => (not_le.mpr h) (card_le_card hs)
  obtain ⟨i, hi, hS⟩ := not_subset.mp hn
  rw [factor]
  apply prod_eq_zero (mem_univ i)
  rw [if_neg hS]
  exact (mem_filter.mp hi).2

variable {C J : Type*} [Nontrivial K]

/-- Each test vector has a row with at most D zero factors. -/
theorem cover (rows : Finset C) (terms : Finset J) (v : C → ι → K)
    (S : J → Finset ι) (a : C → J → K) (D : ℕ)
    (low : ∀ j ∈ terms, (S j).card ≤ D)
    (point : ∀ x : ι → Bool,
      (∑ c ∈ rows, ∑ j ∈ terms, a c j * term (v c) (S j) x) =
        if x = (fun _ => false) then 1 else 0)
    (w : ι → K) : ∃ c ∈ rows, (hits (v c) w).card ≤ D := by
  by_contra h
  have mass : (∑ x : ι → Bool,
      (∑ c ∈ rows, ∑ j ∈ terms, a c j * term (v c) (S j) x) * weight w x) = 1 := by
    simp [point, ite_mul, weight]
  apply one_ne_zero (α := K)
  rw [← mass]
  simp only [sum_mul]
  rw [sum_comm]
  refine sum_eq_zero fun c hc => ?_
  have hD : D < (hits (v c) w).card :=
    lt_of_not_ge fun hle => h ⟨c, hc, hle⟩
  rw [sum_comm]
  refine sum_eq_zero fun j hj => ?_
  simp only [mul_assoc, ← mul_sum, vanishing (v c) w (S j) (lt_of_le_of_lt (low j hj) hD),
    mul_zero]

/-- Boolean evaluation of a squarefree monomial. -/
def monomial (K : Type*) [CommSemiring K] (S : Finset ι) (x : ι → Bool) : K :=
  ∏ i, if x i then 1 else if i ∈ S then 0 else 1

omit [DecidableEq K] [Nontrivial K] in
theorem weight_mul_monomial (v : ι → K) (S : Finset ι) (x : ι → Bool) :
    weight v x * monomial K S x = term v S x := by
  unfold weight monomial term
  rw [← prod_mul_distrib]
  refine prod_congr rfl fun i _ => ?_
  cases h : x i <;> simp

/-- It suffices to isolate on the fiber. The expansion of its indicator is
an input. No constraints on the polynomial off that fiber are used. -/
theorem fiber_cover (F : (ι → Bool) → Prop) [DecidablePred F]
    (rows : Finset C) (terms : Finset J) (v : C → ι → K)
    (S : J → Finset ι) (a : J → K) (b : C → K) (D : ℕ)
    (low : ∀ j ∈ terms, (S j).card ≤ D)
    (origin : F (fun _ => false))
    (mask : ∀ x, ∑ c ∈ rows, b c * weight (v c) x = if F x then 1 else 0)
    (iso : ∀ x, F x → (∑ j ∈ terms, a j * monomial K (S j) x) =
      if x = (fun _ => false) then 1 else 0)
    (w : ι → K) : ∃ c ∈ rows, (hits (v c) w).card ≤ D := by
  apply cover rows terms v S (fun c j => b c * a j) D low _ w
  intro x
  calc
    _ = (∑ c ∈ rows, b c * weight (v c) x) *
        (∑ j ∈ terms, a j * monomial K (S j) x) := by
      rw [sum_mul]
      refine sum_congr rfl fun c _ => ?_
      rw [mul_sum]
      refine sum_congr rfl fun j _ => ?_
      rw [mul_mul_mul_comm (b c) (weight (v c) x), weight_mul_monomial]
    _ = _ := by
      rw [mask]
      by_cases h : F x
      · rw [if_pos h, one_mul, iso x h]
      · have hn : x ≠ fun _ => false := by
          intro he
          exact h (he.symm ▸ origin)
        rw [if_neg h, zero_mul, if_neg hn]

omit [Nontrivial K] in
/-- Counting obstruction with a tilt r between zero and one. For inverse
matching in a d-element subgroup, the coordinate sum A equals d - 1 + r. -/
theorem tilt {R U : Type*} [CommSemiring R] [LinearOrder R] [IsStrictOrderedRing R]
    [Fintype U] (rows : Finset C) (v : C → ι → K) (label : U → K)
    (D : ℕ) (r A : R) (hr : 0 ≤ r) (h1 : r ≤ 1)
    (balance : ∀ c ∈ rows, ∀ i, (∑ b : U,
      if 1 + v c i * label b = 0 then r else 1) = A)
    (covered : ∀ w : ι → K, ∃ c ∈ rows, (hits (v c) w).card ≤ D) :
    (Fintype.card (ι → U) : R) * r ^ D ≤ rows.card * A ^ Fintype.card ι := by
  let f : C → ι → U → R := fun c i b =>
    if 1 + v c i * label b = 0 then r else 1
  have ht (c : C) (b : ι → U) :
      ∏ i, f c i (b i) = r ^ (hits (v c) (label ∘ b)).card := by
    simp only [f, hits, Function.comp_apply, ← prod_filter, prod_const]
  calc
    _ = ∑ _b : ι → U, r ^ D := by simp
    _ ≤ ∑ b : ι → U, ∑ c ∈ rows, ∏ i, f c i (b i) := by
      refine sum_le_sum fun b _ => ?_
      obtain ⟨c, hc, hle⟩ := covered (label ∘ b)
      simp only [ht]
      exact le_trans (pow_le_pow_of_le_one hr h1 hle)
        (single_le_sum (fun j _ => pow_nonneg hr (hits (v j) (label ∘ b)).card) hc)
    _ = ∑ c ∈ rows, A ^ Fintype.card ι := by
      rw [sum_comm]
      refine sum_congr rfl fun c hc => ?_
      rw [← Fintype.prod_sum (f c)]
      simp only [f, balance c hc, prod_const, card_univ]
    _ = _ := by simp

#print axioms Isolation.tilt
#print axioms Isolation.cover
#print axioms Isolation.fiber_cover
end Isolation
