import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/- Count placements without assuming independence of the proof and its input.
   T u i is empty at present indices and off the eligibility event. -/
namespace HiddenPosition
open Finset
variable {I S : Type} [DecidableEq I]

def exchange (i : I) (p : (I → S) × S) : (I → S) × S :=
  (Function.update p.1 i p.2, p.1 i)

theorem twice (i : I) : Function.Involutive (exchange (S := S) i) := by
  rintro ⟨u, v⟩
  simp [exchange]

variable [Fintype I] [Fintype S] [DecidableEq S]

theorem one (i : I) (T : (I → S) → Finset S)
    (hidden : ∀ u b, T (Function.update u i b) = T u) :
    Fintype.card S * (∑ u, if u i ∈ T u then 1 else 0) =
      ∑ u, (T u).card := by
  let e := (twice (S := S) i).toPerm
  let f : (I → S) × S → ℕ := fun p => if p.2 ∈ T p.1 then 1 else 0
  have q := Equiv.sum_comp e f
  rw [Fintype.sum_prod_type, Fintype.sum_prod_type] at q
  have ex (u : I → S) (b : S) : f (e (u, b)) =
      if u i ∈ T u then 1 else 0 := by
    change (if u i ∈ T (Function.update u i b) then 1 else 0) = _
    rw [hidden]
  have count (u : I → S) : (∑ b, f (u, b)) = (T u).card := by
    have h : univ.filter (fun b => b ∈ T u) = T u := by ext; simp
    simp [f, ← Finset.card_filter, h]
  simp_rw [ex, count, sum_const, card_univ, nsmul_eq_mul, Nat.cast_id] at q
  simpa only [Finset.mul_sum] using q

def hits (T : (I → S) → I → Finset S) (u : I → S) : ℕ :=
  ∑ i, if u i ∈ T u i then 1 else 0

theorem total (T : (I → S) → I → Finset S)
    (hidden : ∀ u i b, T (Function.update u i b) i = T u i) :
    Fintype.card S * (∑ u, hits T u) = ∑ u, ∑ i, (T u i).card := by
  unfold hits
  rw [Finset.sum_comm, Finset.mul_sum, Finset.sum_comm (f := fun u i => (T u i).card)]
  exact sum_congr rfl (fun i _ => one i (fun u => T u i) (fun u b => hidden u i b))

omit [Fintype I] [Fintype S] [DecidableEq S] in
/-- If the requests come from just the set of present data positions, each
absent coordinate can be resampled without changing its requested set. -/
theorem invisible (x : I → Prop)
    (T : (I → S) → I → Finset S)
    (present : ∀ u i, x i → T u i = ∅)
    (same : ∀ u v, (∀ j, x j → u j = v j) → T u = T v) :
    ∀ u i b, T (Function.update u i b) i = T u i := by
  intro u i b
  by_cases hx : x i
  · rw [present _ i hx, present _ i hx]
  · have fixed : ∀ j, x j → Function.update u i b j = u j := by
      intro j hj
      exact Function.update_of_ne (show j ≠ i from fun eq => hx (eq ▸ hj)) _ _
    rw [same _ u fixed]

/-- Counting proof of the factor two in (10). Once the input is fixed,
good and out record eligibility and the OR of all paid masks. -/
theorem keep [Nonempty S] (T : (I → S) → I → Finset S)
    (hidden : ∀ u i b, T (Function.update u i b) i = T u i)
    (good out : (I → S) → ℕ) (h : ℕ)
    (small : ∀ u, 2 * (∑ i, (T u i).card) ≤ Fintype.card S * (h+1) * good u)
    (eligible : ∀ u, good u ≤ 1)
    (cover : ∀ u, hits T u ≤ h → good u ≤ out u) :
    (∑ u, good u) ≤ 2 * ∑ u, out u := by
  let B := Fintype.card S
  have hB : 0 < B := Fintype.card_pos
  have costs : 2 * (B * ∑ u, hits T u) ≤ B * (h+1) * ∑ u, good u := by
    rw [show B * (∑ u, hits T u) = _ from total T hidden, mul_sum, mul_sum]
    exact sum_le_sum (fun u _ => small u)
  have cnt : (h+1) * (∑ u, good u) ≤ (h+1) * (∑ u, out u) + ∑ u, hits T u := by
    rw [mul_sum, mul_sum, ← sum_add_distrib]
    refine sum_le_sum fun u _ => ?_
    by_cases hu : hits T u ≤ h
    · exact le_trans (Nat.mul_le_mul_left (h+1) (cover _ hu)) (Nat.le_add_right _ _)
    · have h1 := Nat.mul_le_mul_left (h+1) (eligible u)
      rw [mul_one] at h1
      omega
  have hp : 0 < B * (h+1) := Nat.mul_pos hB (Nat.succ_pos h)
  apply Nat.le_of_mul_le_mul_left _ hp
  nlinarith [Nat.mul_le_mul_left B cnt]

/-- The inner bound for a fixed input becomes an upper bound over all inputs
when *each* fixed placement pays for a circuit safe on the whole domain. -/
theorem across {X P : Type} [Fintype X] [Fintype P]
    (good out : X → P → ℕ) (a b : ℕ)
    (inner : ∀ x, (∑ p, good x p) ≤ 2 * ∑ p, out x p)
    (hard : ∀ p, b * (∑ x, out x p) ≤ a) :
    b * (∑ x, ∑ p, good x p) ≤ 2 * (Fintype.card P * a) := by
  have h := sum_le_sum (s := univ) (fun x _ => inner x)
  rw [← mul_sum, sum_comm (f := out)] at h
  have h' := sum_le_sum (s := univ) (fun p _ => hard p)
  rw [← mul_sum, sum_const, card_univ, nsmul_eq_mul, Nat.cast_id] at h'
  calc
    _ ≤ b * (2 * ∑ p, ∑ x, out x p) := Nat.mul_le_mul_left _ h
    _ = 2 * (b * (∑ p, ∑ x, out x p)) := Nat.mul_left_comm _ _ _
    _ ≤ _ := Nat.mul_le_mul_left _ h'

#print axioms twice
#print axioms one
#print axioms total
#print axioms invisible
#print axioms keep
#print axioms across
end HiddenPosition
