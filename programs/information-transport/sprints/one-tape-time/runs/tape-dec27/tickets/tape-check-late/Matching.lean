import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The separated edges form a matching. Fix one extension on each side
   for each projection. Its internal terms are arbitrary row or column
   signs, and the crossing terms give the matrix below. -/
namespace LateMatching
open Finset
variable {r : ℕ}
abbrev Word (r : ℕ) := Fin r → Bool

def entry (a b : Bool) : ℤ := if a && b then -1 else 1
def walsh (x y : Word r) : ℤ := ∏ i, entry (x i) (y i)
def toggle (i : Fin r) (x : Word r) := Function.update x i (!x i)

theorem twice (i : Fin r) (x : Word r) : toggle i (toggle i x) = x := by
  funext j
  by_cases h : j = i
  · subst j; simp [toggle]
  · simp [toggle,h]

theorem off (i : Fin r) (x y z : Word r) (ne : y i ≠ z i) :
    walsh x y * walsh x z + walsh (toggle i x) y * walsh (toggle i x) z = 0 := by
  let f (u : Word r) (j : Fin r) := entry (u j) (y j) * entry (u j) (z j)
  have eq : (∏ j ∈ univ.erase i, f (toggle i x) j) = ∏ j ∈ univ.erase i, f x j := by
    refine prod_congr rfl ?_
    intro j hj
    simp [f,toggle,(mem_erase.mp hj).1]
  have neg : f (toggle i x) i = - f x i := by
    simp only [f,toggle,Function.update_self]
    revert ne
    cases x i <;> cases y i <;> cases z i <;> decide
  unfold walsh
  rw [← prod_mul_distrib, ← prod_mul_distrib]
  change (∏ j, f x j) + (∏ j, f (toggle i x) j) = 0
  rw [← mul_prod_erase _ (f x) (mem_univ i), ← mul_prod_erase _ (f (toggle i x)) (mem_univ i),
    eq,neg,neg_mul,add_neg_cancel]

theorem orthogonal (y z : Word r) :
    ∑ x, walsh x y * walsh x z = if y = z then (2:ℤ)^r else 0 := by
  split
  next h =>
    subst z
    have sq (x : Word r) : walsh x y * walsh x y = 1 := by
      unfold walsh
      rw [← prod_mul_distrib]
      apply prod_eq_one
      intro i _
      cases x i <;> cases y i <;> decide
    simp [sq, Word, Fintype.card_fun]
  next h =>
    obtain ⟨i,hi⟩ := Function.ne_iff.mp h
    refine sum_involution (fun x _ => toggle i x) (fun x _ => off i x y z hi) ?_
      (fun _ _ => mem_univ _) (fun x _ => twice i x)
    intro x _ _ eq
    have bad : (!x i) = x i := by simpa [toggle] using congrFun eq i
    cases b : x i <;> simp [b] at bad

theorem energy (B : Finset (Word r)) (v : Word r → ℤ) (hv : ∀ y ∈ B, v y * v y = 1) :
    ∑ x, (∑ y ∈ B, walsh x y * v y)^2 = (2:ℤ)^r * B.card := by
  have pair (y z : Word r) :
      (∑ x, walsh x y * v y * (walsh x z * v z)) =
        (if y = z then (2:ℤ)^r else 0) * (v y * v z) := by
    rw [← orthogonal, sum_mul]
    refine sum_congr rfl ?_
    intro x _
    ring
  simp only [pow_two, sum_mul_sum]
  rw [sum_comm]
  have col (y : Word r) (hy : y ∈ B) :
      ∑ x, ∑ z ∈ B, walsh x y * v y * (walsh x z * v z) = (2:ℤ)^r := by
    rw [sum_comm, sum_eq_single_of_mem y hy]
    · simp [pair,hv y hy]
    · intro z _ ne
      simp [pair, Ne.symm ne]
  rw [sum_congr rfl col]
  simp [mul_comm]

theorem rectangle (A B : Finset (Word r)) (u v : Word r → ℤ)
    (hu : ∀ x ∈ A, u x * u x = 1) (hv : ∀ y ∈ B, v y * v y = 1)
    (factor : ∀ x ∈ A, ∀ y ∈ B, walsh x y = u x * v y) :
    A.card * B.card ≤ 2^r := by
  by_cases empty : B.card = 0
  · simp [empty]
  have pos : 0 < (B.card : ℤ) := by omega
  have row (x : Word r) (hx : x ∈ A) :
      (∑ y ∈ B, walsh x y * v y)^2 = (B.card : ℤ)^2 := by
    have red (y : Word r) (hy : y ∈ B) : walsh x y * v y = u x := by
      rw [factor x hx y hy, mul_assoc,hv y hy,mul_one]
    rw [sum_congr rfl red, sum_const, nsmul_eq_mul, mul_pow, pow_two (u x),
        hu x hx, mul_one]
  have bound : (A.card : ℤ) * B.card * B.card ≤ (2:ℤ)^r * B.card := by
    calc
      _ = ∑ x ∈ A, (∑ y ∈ B, walsh x y * v y)^2 := by
        rw [sum_congr rfl row, sum_const, nsmul_eq_mul, pow_two, mul_assoc]
      _ ≤ ∑ x, (∑ y ∈ B, walsh x y * v y)^2 :=
        sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun _ _ _ => sq_nonneg _)
      _ = _ := energy B v hv
  exact_mod_cast le_of_mul_le_mul_right bound pos

/- Witness on one shift, with no enumeration of subsets. For the application
   f s j gives the x-position matched to a marked y-position j at shift s.
   It is injective in either argument when the other is held fixed. -/
section
variable {α β γ τ : Type} [DecidableEq γ] [DecidableEq τ]

def separated (J : Finset β) (f : α → β → γ) (X : γ → τ) (Y : β → τ) (s : α) :=
  (J.filter fun j => X (f s j) ≠ Y j).card

theorem oneShift (S : Finset α) (J : Finset β) (I : Finset γ)
    (f : α → β → γ) (X : γ → τ) (Y : β → τ) (t : α → ℕ) (m R : ℕ)
    (length : 6 ≤ m) (mark : J.card + 1 = m)
    (inside : ∀ s ∈ S, ∀ j ∈ J, f s j ∈ I)
    (row : ∀ s, Function.Injective (f s)) (col : ∀ j, Function.Injective (fun s => f s j))
    (budget : 8*R*(∑ s ∈ S, t s) < m*S.card)
    (H : Finset γ)
    (heavy : ∀ i ∈ I, S.card ≤ 4*(I.filter (fun z => X z = X i)).card → i ∈ H)
    (few : 4*H.card < m) :
    ∃ s ∈ S, R*t s ≤ m ∧ m ≤ 8*separated J f X Y s := by
  let hot (s : α) (j : β) : ℕ := if f s j ∈ H then 1 else 0
  let light (s : α) (j : β) : ℕ := if X (f s j) = Y j ∧ f s j ∉ H then 1 else 0
  have hrow (s : α) : ∑ j ∈ J, hot s j ≤ H.card := by
    unfold hot
    rw [← card_filter]
    exact card_le_card_of_injOn (f s) (fun _ h => (mem_filter.mp h).2) (row s).injOn
  have hcol (j : β) (hj : j ∈ J) : 4*(∑ s ∈ S, light s j) ≤ S.card := by
    let T := I.filter fun z => X z = Y j
    by_cases full : S.card ≤ 4*T.card
    · have empty (s : α) (hs : s ∈ S) : light s j = 0 := by
        unfold light
        split
        next hit =>
          apply False.elim
          apply hit.2
          apply heavy _ (inside s hs j hj)
          rw [hit.1]
          exact full
        next => rfl
      rw [sum_eq_zero empty, mul_zero]
      exact Nat.zero_le _
    · apply le_trans _ (le_of_not_ge full)
      apply Nat.mul_le_mul_left
      unfold light
      rw [← card_filter]
      refine card_le_card_of_injOn (fun s => f s j) ?_ (col j).injOn
      intro s hs
      obtain ⟨sm,eq,_⟩ := mem_filter.mp hs
      exact mem_filter.mpr ⟨inside s sm j hj,eq⟩
  have htotal : ∑ s ∈ S, ∑ j ∈ J, hot s j ≤ S.card * H.card := by
    simpa using sum_le_sum (s := S) (fun s _ => hrow s)
  have ltotal : 4*(∑ s ∈ S, ∑ j ∈ J, light s j) ≤ J.card * S.card := by
    rw [sum_comm, mul_sum]
    simpa using sum_le_sum hcol
  have cover (s : α) :
      J.card ≤ separated J f X Y s + (∑ j ∈ J, hot s j) + ∑ j ∈ J, light s j := by
    unfold separated
    rw [card_filter, ← sum_add_distrib, ← sum_add_distrib]
    have id : J.card = ∑ _j ∈ J, (1 : ℕ) := by simp
    rw [id]
    apply sum_le_sum
    intro j _
    unfold hot light
    by_cases eq : X (f s j) = Y j <;> by_cases mem : f s j ∈ H <;> simp [eq,mem]
  have tot := sum_le_sum (s := S) (fun s _ => cover s)
  rw [sum_const, nsmul_eq_mul, Nat.cast_id, sum_add_distrib, sum_add_distrib] at tot
  have sep : 3*m*S.card ≤ 8*(∑ s ∈ S, separated J f X Y s) := by
    linarith only [tot,htotal,ltotal,Nat.mul_le_mul_left S.card few.le,
      congrArg (fun n => S.card*n) mark,Nat.mul_le_mul_left S.card length]
  by_contra bad
  have costs (s : α) (hs : s ∈ S) :
      8*separated J f X Y s ≤ m + 8*R*t s := by
    have ub : separated J f X Y s ≤ J.card := card_filter_le _ _
    have avoid : ¬ (R*t s ≤ m ∧ m ≤ 8*separated J f X Y s) := fun h => bad ⟨s,hs,h⟩
    rw [mul_assoc 8]
    omega
  have ub := sum_le_sum costs
  rw [← mul_sum, sum_add_distrib, sum_const, nsmul_eq_mul, Nat.cast_id, ← mul_sum] at ub
  linarith only [sep,ub,budget,Nat.zero_le (m*S.card)]

end
end LateMatching

#print axioms LateMatching.rectangle
#print axioms LateMatching.oneShift
