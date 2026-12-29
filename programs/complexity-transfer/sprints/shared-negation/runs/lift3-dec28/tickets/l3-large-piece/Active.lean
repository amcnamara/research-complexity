import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.Ring.Pow
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/-!
An inactive tuple contributes only at a special cell.  Agreement on the
other cells transports the sum of active coefficients along every edge.
The last lemma checks a numerical change in the row sampler, independently
of the external lifting code.  No external declarations are imported.
-/
namespace LargePiece
open Finset

abbrev Bit := ZMod 2

variable {A T : Type} [DecidableEq A] [Fintype T]

def part (label : T → A) (w : T → Bit) (a : A) : Bit :=
  ∑ z, if label z = a then w z else 0

theorem active_part (p : T → A) (w : Option T → Bit) (a : A) :
    part (Option.map p) w (some a) = part p (fun z => w (some z)) a := by
  unfold part
  rw [Fintype.sum_option]
  simp

theorem total [Fintype A] (p : T → A) (w : T → Bit) :
    ∑ a, part p w a = ∑ z, w z := by
  unfold part
  rw [Finset.sum_comm]
  simp

section
variable {V : Type} {S : V → Type} [∀ v, Fintype (S v)]
variable [Fintype A]

/-- The vertex tuple types may vary, including with the degrees. -/
theorem active_everywhere (edge : V → V → Prop) (root : V)
    (connected : ∀ v, Relation.ReflTransGen edge root v)
    (p : ∀ u (_v : V), S u → A)
    (w : ∀ u, Option (S u) → Bit)
    (matchCells : ∀ u v, edge u v → ∀ a,
      part (Option.map (p u v)) (w u) (some a) =
      part (Option.map (p v u)) (w v) (some a))
    (forced : ∑ z, w root (some z) = 1) :
    ∀ v, ∑ z, w v (some z) = 1 := by
  intro v
  have path := connected v
  induction path with
  | refl => exact forced
  | @tail u v _ huv ih =>
    calc
      _ = ∑ a, part (p v u) (fun z => w v (some z)) a := (total _ _).symm
      _ = ∑ a, part (p u v) (fun z => w u (some z)) a :=
        sum_congr rfl fun a _ => by simpa only [active_part] using (matchCells u v huv a).symm
      _ = _ := (total _ _).trans ih

end

/-- Every right letter of the crossed gadget gives a surjective table. -/
def cross {I : Type} (x y : Bool × I × (I → Bool)) : Bool :=
  if x.1 = y.1 then x.2.2 y.2.1 else y.2.2 x.2.1

theorem both_values {I : Type} (y : Bool × I × (I → Bool)) :
    Function.Surjective (fun x => cross x y) := by
  intro b
  exact ⟨(y.1, y.2.1, fun _ => b), by simp [cross]⟩

/-- Four equal groups give slack in the sufficient miss bound. -/
theorem small_miss (x : ℝ) (n : ℕ) (hx : 0 ≤ x) (hu : x ≤ 1)
    (hn : 5 / 8 ≤ n * x) : (1 - x)^(n * 4) ≤ 1 / 6 := by
  have hpos := sub_nonneg.mpr hu
  have growth : (13 : ℝ) / 8 ≤ (1 + x)^n :=
    le_trans (by linarith only [hn]) (one_add_mul_le_pow (by linarith only [hx]) n)
  have prod_le : (1 + x)^n * (1 - x)^n ≤ 1 := by
    rw [← mul_pow]
    exact pow_le_one₀ (by positivity) (by nlinarith [sq_nonneg x])
  have bound : (1 - x)^n ≤ 8 / 13 := by
    linarith only [prod_le, mul_le_mul_of_nonneg_right growth (pow_nonneg hpos n)]
  rw [pow_mul]
  exact (pow_le_pow_left₀ (pow_nonneg hpos n) bound 4).trans (by norm_num)

theorem sampler_miss : (1 - (1 / 4096 : ℝ) / 3)^30720 ≤ 1 / 6 :=
  small_miss _ 7680 (by norm_num) (by norm_num) (by norm_num)

#print axioms active_part
#print axioms active_everywhere
#print axioms both_values
#print axioms sampler_miss
end LargePiece
