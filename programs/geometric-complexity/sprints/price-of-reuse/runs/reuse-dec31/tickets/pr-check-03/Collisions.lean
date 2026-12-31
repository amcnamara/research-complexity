import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Ring

/-! A finite collision count, with the cost of exceptional starts paid at the end mask. -/
open Finset
namespace MajorityCheck

variable {M : Type*} [Fintype M]

/-- A disjoint set of cells with no single hit on any cross, as in the
proof of Kaibel and Weltge, Theorem 1. -/
def Valid (s F : M → M → ℕ) : Prop :=
  (∀ a b, F a b ≤ 1) ∧ (∀ a b, 0 < F a b → s a b = 0) ∧
  (∀ a b v c, 0 < F a b → 0 < F v c → s a c ≠ 1)

def Rectangle (s : M → M → ℕ) : Prop :=
  ∀ F, Valid s F → (∑ a, ∑ b, F a b) ≤ Fintype.card M

def appendBit (s : M → M → ℕ) (a b : M × Bool) : ℕ :=
  s a.1 b.1 + if a.2 && b.2 then 1 else 0

theorem step (s : M → M → ℕ) (ih : Rectangle s) : Rectangle (appendBit s) := by
  intro F h
  obtain ⟨bit, disj, cross⟩ := h
  let left (a b : M) := max (F (a, false) (b, false)) (F (a, true) (b, false))
  let right (a b : M) := max (F (a, false) (b, false)) (F (a, false) (b, true))
  have lp (a b : M) (h : 0 < left a b) : ∃ i, 0 < F (a, i) (b, false) := by
    rcases lt_max_iff.mp h with h|h
    · exact ⟨false,h⟩
    · exact ⟨true,h⟩
  have rp (a b : M) (h : 0 < right a b) : ∃ i, 0 < F (a, false) (b, i) := by
    rcases lt_max_iff.mp h with h|h
    · exact ⟨false,h⟩
    · exact ⟨true,h⟩
  have hl : Valid s left := by
    refine ⟨fun a b => max_le (bit _ _) (bit _ _), ?_, ?_⟩
    · intro a b h
      obtain ⟨i,hi⟩ := lp a b h
      simpa [appendBit] using disj _ _ hi
    · intro a b v c h g
      obtain ⟨i,hi⟩ := lp a b h
      obtain ⟨j,hj⟩ := lp v c g
      simpa [appendBit] using cross _ _ _ _ hi hj
  have hr : Valid s right := by
    refine ⟨fun a b => max_le (bit _ _) (bit _ _), ?_, ?_⟩
    · intro a b h
      obtain ⟨i,hi⟩ := rp a b h
      simpa [appendBit] using disj _ _ hi
    · intro a b v c h g
      obtain ⟨i,hi⟩ := rp a b h
      obtain ⟨j,hj⟩ := rp v c g
      simpa [appendBit] using cross _ _ _ _ hi hj
  have point (a b : M) :
      F (a,true) (b,true) + F (a,true) (b,false) +
      (F (a,false) (b,true) + F (a,false) (b,false)) ≤ left a b + right a b := by
    have no : F (a,true) (b,true) = 0 := by
      by_contra! h
      have := disj _ _ (Nat.pos_of_ne_zero h)
      simp [appendBit] at this
    have ex : F (a,true) (b,false) = 0 ∨ F (a,false) (b,true) = 0 := by
      by_contra! h
      have p := Nat.pos_of_ne_zero h.1
      have q := Nat.pos_of_ne_zero h.2
      have z := disj _ _ p
      have u := cross _ _ _ _ p q
      simp [appendBit] at z
      simp [appendBit, z] at u
    unfold left right
    omega
  have add := Nat.add_le_add (ih left hl) (ih right hr)
  simp_rw [Fintype.sum_prod_type, Fintype.sum_bool]
  rw [Fintype.card_prod, Fintype.card_bool, mul_two]
  refine le_trans ?_ add
  rw [← sum_add_distrib]
  refine sum_le_sum fun a _ => ?_
  rw [← sum_add_distrib, ← sum_add_distrib]
  exact sum_le_sum fun b _ => point a b

/-- Iterate on tuples of bits, carrying the actual intersection size. -/
def cube : ℕ → Σ X : Type, Fintype X × (X → X → ℕ)
  | 0 => ⟨Unit, inferInstance, fun _ _ => 0⟩
  | d + 1 => ⟨(cube d).1 × Bool, (letI := (cube d).2.1; inferInstance), appendBit (cube d).2.2⟩

theorem rectangle (d : ℕ) : @Rectangle (cube d).1 (cube d).2.1 (cube d).2.2 := by
  induction d with
  | zero =>
    change Rectangle (fun _ _ : Unit => 0)
    intro F h
    simpa using h.1 () ()
  | succ d ih => exact @step (cube d).1 (cube d).2.1 _ ih

/-- The entry of F is one for a failed cell of a fixed color and zero otherwise. -/
def common (F : M → M → ℕ) (a v : M) := ∑ b, F a b * F v b

theorem lower (F : M → M → ℕ) :
    (∑ b, ∑ a, F a b)^2 ≤ Fintype.card M * ∑ v, ∑ a, common F a v := by
  have cs := sum_mul_sq_le_sq_mul_sq (univ : Finset M)
    (fun _ => (1 : ℕ)) (fun b => ∑ a, F a b)
  simp only [one_mul, one_pow, sum_const, card_univ, nsmul_eq_mul, mul_one] at cs
  refine cs.trans_eq ?_
  congr 1
  calc
    _ = ∑ b, ∑ v, ∑ a, F a b * F v b := by
      simp_rw [← sum_mul, ← mul_sum, sq]
    _ = _ := by
      rw [sum_comm]
      exact sum_congr rfl fun v _ => sum_comm

/-- For a given target, incoming starts are either in a hit-free rectangle
or on the exception list. Charge the list at the full data-set count. -/
theorem bound (F : M → M → ℕ) (bit : ∀ a b, F a b ≤ 1)
    (safe exc : M → M → Prop) [∀ a v, Decidable (safe a v)] [∀ a v, Decidable (exc a v)]
    (direction : ∀ a v, (safe a v ∨ exc a v) ∨ (safe v a ∨ exc v a))
    (H : ℕ) (rare : ∀ v, (univ.filter fun a => exc a v).card ≤ H)
    (rect : ∀ v, (∑ a, if safe a v then common F a v else 0) ≤ Fintype.card M) :
    (∑ b, ∑ a, F a b)^2 ≤ 2 * (H+1) * (Fintype.card M)^3 := by
  let P := Fintype.card M
  let pay (a v : M) := (if safe a v then common F a v else 0) +
    (if exc a v then P else 0)
  have cap (a v : M) : common F a v ≤ P := by
    have h (b : M) : F a b * F v b ≤ 1 :=
      (Nat.mul_le_mul (bit a b) (bit v b)).trans (by decide)
    simpa [common, P] using (sum_le_sum (s := univ) fun b _ => h b)
  have charge (a v : M) (h : safe a v ∨ exc a v) : common F a v ≤ pay a v := by
    unfold pay
    rcases h with h|h
    · rw [if_pos h]
      exact Nat.le_add_right _ _
    · rw [if_pos h]
      exact (cap a v).trans (Nat.le_add_left _ _)
  have both (a v : M) : common F a v ≤ pay a v + pay v a := by
    rcases direction a v with h|h
    · exact (charge a v h).trans (Nat.le_add_right _ _)
    · have sym : common F a v = common F v a :=
        sum_congr rfl fun b _ => Nat.mul_comm _ _
      rw [sym]
      exact (charge v a h).trans (Nat.le_add_left _ _)
  have each (v : M) : ∑ a, pay a v ≤ (H+1)*P := by
    unfold pay
    rw [sum_add_distrib, ← sum_filter (fun a => exc a v), sum_const, nsmul_eq_mul, add_comm H,
      add_mul, one_mul]
    exact Nat.add_le_add (rect v) (Nat.mul_le_mul_right _ (rare v))
  have cost : (∑ v, ∑ a, pay a v) ≤ P * ((H+1)*P) := by
    simpa [P] using (sum_le_sum (s := univ) fun v _ => each v)
  have all : (∑ v, ∑ a, common F a v) ≤ 2 * (P * ((H+1)*P)) := by
    refine (sum_le_sum fun v _ => sum_le_sum fun a _ => both a v).trans ?_
    simp_rw [sum_add_distrib]
    rw [sum_comm (f := fun v a => pay v a), two_mul]
    exact Nat.add_le_add cost cost
  refine (lower F).trans ((Nat.mul_le_mul_left _ all).trans_eq ?_)
  unfold P
  ring

/-- The cells are disjoint. In a safe direction the start cannot hit any
failed data set at that end. The two marks used for this test may differ. -/
theorem failed (s : M → M → ℕ) (hr : Rectangle s)
    (F : M → M → ℕ) (bit : ∀ a b, F a b ≤ 1)
    (disj : ∀ a b, 0 < F a b → s a b = 0)
    (safe exc : M → M → Prop) [∀ a v, Decidable (safe a v)] [∀ a v, Decidable (exc a v)]
    (direction : ∀ a v, (safe a v ∨ exc a v) ∨ (safe v a ∨ exc v a))
    (H : ℕ) (rare : ∀ v, (univ.filter fun a => exc a v).card ≤ H)
    (miss : ∀ a b v c, safe a v → 0 < F a b → 0 < F v c → s a c ≠ 1) :
    (∑ b, ∑ a, F a b)^2 ≤ 2 * (H+1) * (Fintype.card M)^3 := by
  refine bound F bit safe exc direction H rare ?_
  intro v
  let G (a b : M) := if safe a v then F a b * F v b else 0
  have pos (a b : M) (h : 0 < G a b) : safe a v ∧ 0 < F a b ∧ 0 < F v b := by
    unfold G at h
    split at h
    · exact ⟨by assumption, Nat.pos_of_mul_pos_right h, Nat.pos_of_mul_pos_left h⟩
    · exact False.elim (lt_irrefl _ h)
  have valid : Valid s G := by
    refine ⟨?_, fun a b h => disj a b (pos a b h).2.1, ?_⟩
    · intro a b
      unfold G
      split
      · exact (Nat.mul_le_mul (bit a b) (bit v b)).trans (by decide)
      · decide
    · intro a b w c h t
      exact miss a b v c (pos a b h).1 (pos a b h).2.1 (pos w c t).2.2
  refine le_trans ?_ (hr G valid)
  refine sum_le_sum fun a _ => ?_
  by_cases p : safe a v <;> simp [G, p, common]

#print axioms rectangle
#print axioms lower
#print axioms bound
#print axioms failed
end MajorityCheck
