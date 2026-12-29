import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace SharedAmplification
variable {I V M : Type*}
open Finset

/-- A match is an asserted flag. Conflicting flags are allowed. -/
def passes (pool : Finset I) (b : ℕ) (read : I → V → Prop)
    (code : M → I → V) (m : M) :=
  ∃ t : Finset I, t ⊆ pool ∧ 15*b+1 ≤ t.card ∧ ∀ i ∈ t, read i (code m i)

variable {pool bad : Finset I} {b : ℕ} {read : I → V → Prop}
  {code : M → I → V} {truth msg : M}

theorem sound (length : pool.card = 16*b) (few : bad.card < b)
    (dist : ∀ x, x ≠ truth → ∃ d : Finset I, d ⊆ pool ∧ 2*b ≤ d.card ∧
      ∀ i ∈ d, code x i ≠ code truth i)
    (upper : ∀ i ∈ pool, i ∉ bad → ∀ v, read i v → code truth i = v)
    (vote : passes pool b read code msg) : msg = truth := by
  classical
  by_contra neq
  obtain ⟨d,dp,ds,diff⟩ := dist msg neq
  obtain ⟨t,tp,ts,yes⟩ := vote
  have common : d ∩ t ⊆ bad := by
    intro i hi
    obtain ⟨id,it⟩ := mem_inter.mp hi
    by_contra ok
    exact diff i id (upper i (tp it) ok _ (yes i it)).symm
  have ci := card_le_card common
  have cu := card_le_card (union_subset dp tp)
  have eq := card_union_add_card_inter d t
  omega

theorem complete (length : pool.card = 16*b) (few : bad.card < b)
    (lower : ∀ i ∈ pool, i ∉ bad → read i (code truth i)) :
    passes pool b read code truth := by
  classical
  refine ⟨pool \ bad,sdiff_subset,?_,?_⟩
  · have h := le_card_sdiff bad pool
    omega
  · intro i hi
    exact lower i (mem_sdiff.mp hi).1 (mem_sdiff.mp hi).2

/-- The same exceptional lines work for every coordinate of a decoded axis. -/
theorem lines {J : Type*} (L : Finset J) (errors : J → ℕ) (h : ℕ)
    (total : ∑ j ∈ L, errors j < b^(h+1)) (D : Finset J)
    (sub : D ⊆ L) (many : ∀ j ∈ D, b ≤ errors j) : D.card < b^h := by
  have sum : ∑ _j ∈ D, b ≤ ∑ j ∈ D, errors j := sum_le_sum many
  have bound := sum_le_sum_of_subset_of_nonneg sub
    (f := errors) (fun _ _ _ => Nat.zero_le _)
  rw [sum_const] at sum
  change D.card * b ≤ ∑ j ∈ D, errors j at sum
  rw [pow_succ] at total
  by_contra small
  have ge := Nat.mul_le_mul_right b (Nat.le_of_not_lt small)
  exact (Nat.not_lt_of_le (le_trans ge (le_trans sum bound))) total

/-- All encoded positions can be distributed over the versions, with
    a sublinear number of long coordinates at each version. -/
theorem price (b h n s p : ℕ) (hs : s = b^h) (hp : p = (16*b)^h)
    (fit : s^4 ≤ n) :
    (p = 16^h*s) ∧ n*s^4 ≤ n^2 := by
  constructor
  · rw [hp, hs, mul_pow]
  · rw [pow_two]
    exact Nat.mul_le_mul_left n fit

#print axioms sound
#print axioms complete
#print axioms lines
#print axioms price
end SharedAmplification
