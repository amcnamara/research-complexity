import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

/- The binary part of the quadratic shift. -/
namespace QuadraticTag
open Finset
abbrev F := ZMod 2
abbrev G (P C : Type) := (P → C → F) × (P → C → F)
variable {C P : Type} [LinearOrder C] [Fintype C] [DecidableEq P] [Fintype P]

omit [Fintype C] in
theorem pairs (a : Finset C) :
    (∑ i ∈ a, ∑ j ∈ a, if i < j then (1 : ℕ) else 0) = a.card.choose 2 := by
  induction a using Finset.induction_on_min with
  | h0 => simp
  | step x s less ih =>
    have hx : x ∉ s := fun h => (lt_irrefl x) (less _ h)
    rw [sum_insert hx, sum_insert hx, if_neg (lt_irrefl _), zero_add, card_insert_of_not_mem hx,
        Nat.choose_succ_succ' _ 1, Nat.choose_one_right, ← ih]
    congr 1
    · calc
        _ = ∑ _j ∈ s, (1 : ℕ) := sum_congr rfl (fun j hj => if_pos (less j hj))
        _ = _ := by simp
    · apply sum_congr rfl
      intro i hi
      rw [sum_insert hx, if_neg (not_lt.mpr (less i hi).le), zero_add]

def B (x y : C → F) : F := ∑ i, ∑ j, if i < j then x i * y j else 0
def vec (a : Finset C) : C → F := fun i => if i ∈ a then 1 else 0
def shift (p q : P) (a : Finset C) : G P C :=
  (fun i => if i = p then vec a else 0, fun j => if j = q then vec a else 0)
def S (h : G P C) (i : P × P) := B (h.1 i.1) (h.2 i.2)
def cross (h t : G P C) (i : P × P) :=
  B (h.1 i.1) (t.2 i.2) + B (t.1 i.1) (h.2 i.2)
def dot (z u : P × P → F) := ∑ i, z i * u i

theorem oddValue (a : Finset C) (k : ℕ) (ha : a.card = 4*k + 2) :
    B (vec a) (vec a) = 1 := by
  have inner (i : C) :
      (∑ j, if i < j then vec a i * vec a j else 0) =
      if i ∈ a then (∑ j ∈ a, if i < j then (1 : F) else 0) else 0 := by
    by_cases h : i ∈ a
    · rw [if_pos h]
      conv_rhs => rw [← univ_inter a, ← filter_mem_eq_inter, sum_filter]
      apply sum_congr rfl
      intro j _
      by_cases g : j ∈ a <;> simp [vec, h, g]
    · simp [vec, h]
  have c := congrArg (Nat.castRingHom F) (pairs a)
  simp only [map_sum, apply_ite (Nat.castRingHom F), map_one, map_zero] at c
  change (∑ i ∈ a, ∑ j ∈ a, if i < j then (1 : F) else 0) =
    (a.card.choose 2 : F) at c
  unfold B
  simp_rw [inner]
  rw [← sum_filter, filter_mem_eq_inter, univ_inter, c, ha, Nat.choose_two_right]
  have eq : (4*k+2) * (4*k+2-1) / 2 = (2*k+1)*(4*k+1) := by
    rw [show 4*k+2-1 = 4*k+1 by omega,
        show (4*k+2)*(4*k+1) = 2*((2*k+1)*(4*k+1)) by ring, Nat.mul_div_cancel_left _ (by decide)]
  rw [eq]
  push_cast
  have two : (2 : F) = 0 := by decide
  have four : (4 : F) = 0 := by decide
  rw [two, four]
  simp

omit [Fintype P] in
theorem unit (p q : P) (a : Finset C) (k : ℕ) (ha : a.card = 4*k + 2) (i : P × P) :
    S (shift p q a) i = if i = (p,q) then 1 else 0 := by
  rcases i with ⟨l,r⟩
  by_cases h : l = p <;> by_cases g : r = q
  · simp [S, shift, h, g, oddValue a k ha]
  all_goals simp [S, shift, h, g, B]

theorem bi (x y z : C → F) :
    B x (y+z) = B x y + B x z ∧ B (x+y) z = B x z + B y z := by
  constructor <;> unfold B <;> simp_rw [← sum_add_distrib] <;> apply sum_congr rfl <;>
    intro i _ <;> apply sum_congr rfl <;> intro j _ <;>
    by_cases h : i < j <;> simp [h, mul_add, add_mul]

omit [Fintype P] [DecidableEq P] in
theorem polar (h t : G P C) :
    S (h+t) = S h + S t + cross h t := by
  funext i
  simp only [S, Prod.fst_add, Prod.snd_add, Pi.add_apply, cross, (bi _ _ _).2, (bi _ _ _).1]
  ring

omit [DecidableEq P] in
theorem address (z : P × P → F) (h t u : G P C) :
    dot z (cross h (t+u)) = dot z (cross h t) + dot z (cross h u) := by
  rw [dot, dot, dot, ← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  simp only [cross, Prod.fst_add, Prod.snd_add, Pi.add_apply, (bi _ _ _).1, (bi _ _ _).2]
  ring

theorem cancel (z : P × P → F) (h : G P C) (p q : P) (a : Finset C)
    (k : ℕ) (ha : a.card = 4*k + 2) :
    dot z (S h) + dot z (cross h (shift p q a)) =
      dot z (S (h+shift p q a)) + z (p,q) := by
  have lin (x y : P × P → F) : dot z (x+y) = dot z x + dot z y := by
    simp [dot, mul_add, sum_add_distrib]
  have value : dot z (S (shift p q a)) = z (p,q) := by
    simp [dot, unit p q a k ha, mul_ite]
  rw [polar, lin, lin, value, add_right_comm _ _ (dot z (cross h (shift p q a)))]
  have zero : z (p,q) + z (p,q) = 0 := by
    nth_rw 1 [← ZMod.neg_eq_self_mod_two (z (p,q))]
    exact neg_add_cancel _
  rw [add_assoc, zero, add_zero]

#print axioms unit
#print axioms address
#print axioms cancel
end QuadraticTag
