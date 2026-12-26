import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith

namespace GraphMix

/-- A vertex set bigger than half meets each of its translates. -/
theorem overlap {V : Type*} [Fintype V] (s : Finset V) (large : Fintype.card V < 2*s.card)
    (f : V ≃ V) : ∃ x ∈ s, f x ∈ s := by
  classical
  by_contra! bad
  have dis : Disjoint (s.map f.toEmbedding) s := by
    rw [Finset.disjoint_left]
    intro i hi
    obtain ⟨x, hx, rfl⟩ := Finset.mem_map.mp hi
    exact bad x hx
  have bound := Finset.card_le_univ ((s.map f.toEmbedding) ∪ s)
  rw [Finset.card_union_of_disjoint dis, Finset.card_map] at bound
  omega

/-- At the fair common bias the score sum is zero. Every order-respecting
bijection now has equal means at both ends of each matched pair. -/
theorem matched {I J : Type*} [Fintype I] [Fintype J] (u : I → ℚ) (v : J → ℚ)
    (same : ∑ i, u i = ∑ j, v j) (e : I ≃ J) (le : ∀ i, u i ≤ v (e i)) (i : I) :
    u i = v (e i) := by
  rw [← e.sum_comp v] at same
  exact (Finset.sum_eq_sum_iff_of_le (fun j _ => le j)).mp same i (Finset.mem_univ _)

/-- An ordered pair with the same average and strictly positive weights
agrees pointwise. -/
theorem exactOnWords {I : Type*} [Fintype I] (u v w : I → ℚ)
    (pos : ∀ i, 0 < w i) (le : ∀ i, u i ≤ v i)
    (same : ∑ i, w i * u i = ∑ i, w i * v i) (i : I) : u i = v i := by
  have h := (Finset.sum_eq_sum_iff_of_le (fun j _ =>
    mul_le_mul_of_nonneg_left (le j) (pos j).le)).mp same i (Finset.mem_univ _)
  exact mul_left_cancel₀ (pos i).ne' h

/-- Uniqueness of orders indexed by the number of large and small slots. -/
theorem orders {d h i j s t : ℕ} (dp : 0 < d) (hp : 2 < h) (su : s ≤ 2) (tu : t ≤ 2)
    (eq : (i*h+s)*d = (j*h+t)*d) : i = j ∧ s = t := by
  have eq' := Nat.eq_of_mul_eq_mul_right dp eq
  have a : i = j := by
    rcases lt_trichotomy i j with lt | mid | gt
    · have b := Nat.mul_le_mul_right h lt
      rw [Nat.succ_mul] at b
      omega
    · exact mid
    · have b := Nat.mul_le_mul_right h gt
      rw [Nat.succ_mul] at b
      omega
  subst j
  exact ⟨rfl, by omega⟩

#print axioms overlap
#print axioms matched
#print axioms exactOnWords
#print axioms orders
end GraphMix
