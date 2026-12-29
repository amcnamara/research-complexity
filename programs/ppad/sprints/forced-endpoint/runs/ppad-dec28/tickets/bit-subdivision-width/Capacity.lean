import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic.Ring

namespace SubdivisionWidth
open Finset

-- Missing digits are grouped by old coordinate. Every cross-group pair
-- must occur together in a record of the other map.
theorem charge {I R Y : Type} [DecidableEq I] [DecidableEq Y]
    (miss : Finset I) (rows : Finset R) (coord : I → Y) (carry : R → Finset I)
    (d C : ℕ)
    (own : ∀ i ∈ miss, (miss.filter fun j => coord j = coord i).card ≤ d)
    (cap : ∀ r ∈ rows, (carry r).card ≤ C)
    (joint : ∀ i ∈ miss, ∀ j ∈ miss, coord j ≠ coord i →
      ∃ r ∈ rows, i ∈ carry r ∧ j ∈ carry r) :
    miss.card * miss.card ≤ miss.card * d + rows.card * (C*C) := by
  let same := fun i => ({i} : Finset I) ×ˢ (miss.filter fun j => coord j = coord i)
  let both := fun r => carry r ×ˢ carry r
  have cover : miss ×ˢ miss ⊆ miss.biUnion same ∪ rows.biUnion both := by
    rintro ⟨i,j⟩ hij
    obtain ⟨hi,hj⟩ := mem_product.mp hij
    by_cases e : coord j = coord i
    · exact mem_union_left _ (mem_biUnion.mpr ⟨i,hi,
        mem_product.mpr ⟨mem_singleton_self _,mem_filter.mpr ⟨hj,e⟩⟩⟩)
    · obtain ⟨r,hr,a,b⟩ := joint i hi j hj e
      exact mem_union_right _ (mem_biUnion.mpr ⟨r,hr,mem_product.mpr ⟨a,b⟩⟩)
  rw [← card_product]
  refine (card_le_card cover).trans ((card_union_le _ _).trans (Nat.add_le_add
    (card_biUnion_le_card_mul _ _ _ ?_) (card_biUnion_le_card_mul _ _ _ ?_)))
  · intro i hi
    simpa only [same, card_product, card_singleton, one_mul] using own i hi
  · intro r hr
    simpa only [both, card_product] using Nat.mul_le_mul (cap r hr) (cap r hr)

theorem missing {h d n C s : ℕ} (pairs : h*h ≤ h*d + n*(C*C)) (root : n ≤ s*s) :
    h ≤ d+s*C := by
  by_contra bad
  have small : h*(h-d) ≤ n*(C*C) := by rw [Nat.mul_sub_left_distrib]; omega
  have large := Nat.mul_lt_mul_of_lt_of_lt (show s*C < h by omega)
    (show s*C < h-d by omega)
  apply (Nat.not_le.mpr large)
  calc
    _ ≤ _ := small
    _ ≤ s*s*(C*C) := Nat.mul_le_mul_right _ root
    _ = _ := by ring

-- The named observations at a departure determine the entire mutual edge.
theorem observations {V I : Type} [DecidableEq I] [Fintype I]
    (edges : Finset (V × V)) (F G : V → V) (read : V → (I → Bool))
    (valid : ∀ e ∈ edges, F e.1 = e.2 ∧ G e.2 = e.1)
    (dep : ∀ x y, read x = read y → F x = F y) :
    edges.card ≤ 2 ^ Fintype.card I := by
  rw [← Fintype.card_bool, ← Fintype.card_fun, ← card_univ]
  refine card_le_card_of_injOn (fun e => read e.1) (fun _ _ => mem_univ _) ?_
  intro a ha b hb he
  obtain ⟨u,v⟩ := valid a ha
  obtain ⟨w,z⟩ := valid b hb
  have t : a.2 = b.2 := u.symm.trans ((dep _ _ he).trans w)
  exact Prod.ext (v.symm.trans ((congrArg G t).trans z)) t

-- D counts free digits that reach names, E covers every other free digit.
-- A is the additive overhead in the hitting estimate multiplied by w.
theorem budget {w k m J K n r D E A : ℕ}
    (printed : 2*K*m*k ≤ D + E)
    (image : m ≤ r + 1)
    (hit : r*w + D ≤ J*n*w + A) :
    (2*K+1)*m*w ≤ J*n*w + A + E + w + 2*K*m*(w-k) := by
  have p := Nat.mul_le_mul_left (2*K*m) (show w ≤ k+(w-k) by omega)
  rw [Nat.mul_add] at p
  have q := Nat.mul_le_mul_right w image
  rw [Nat.add_mul, Nat.one_mul] at q
  rw [Nat.add_mul, Nat.one_mul, Nat.add_mul]
  omega

#print axioms charge
#print axioms missing
#print axioms observations
#print axioms budget
end SubdivisionWidth
