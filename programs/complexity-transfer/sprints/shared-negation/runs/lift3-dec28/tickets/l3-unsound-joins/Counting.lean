import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Ring

/- Finite correlation accounting, in unnormalized units. -/
namespace MovingCuts

open Finset

variable {X I : Type} [Fintype X] [Fintype I]

def cost (R : I → X → ℚ) (x : X) : ℚ := ∑ i, R i x

def poly : List ℚ → ℚ → ℚ
  | [], _ => 1
  | a :: l, x => (1 - a * x) * poly l x

/-- The empty product and all products with at most d factors
    have absolute signed sum at most delta. -/
def Small (R : I → X → ℚ) (delta : ℚ) : ℕ → (X → ℚ) → Prop
  | 0, w => |∑ x, w x| ≤ delta
  | d+1, w => Small R delta d w ∧ ∀ i, Small R delta d (fun x => w x * R i x)

theorem expansion (R : I → X → ℚ) (w : X → ℚ) (delta : ℚ) (l : List ℚ)
    (ha : ∀ a ∈ l, |a| ≤ 1) (h : Small R delta l.length w) :
    |∑ x, w x * poly l (cost R x)| ≤ delta * (1 + Fintype.card I) ^ l.length := by
  induction l generalizing w with
  | nil => simpa [poly, Small] using h
  | cons a l ih =>
    rw [List.length_cons, Small] at h
    have hs : ∀ b ∈ l, |b| ≤ 1 := fun b hb => ha b (List.mem_cons_of_mem _ hb)
    let B : ℚ := delta * (1 + Fintype.card I) ^ l.length
    let F (i : I) (x : X) := w x * R i x * poly l (cost R x)
    have eq : (∑ x, w x * poly (a :: l) (cost R x)) =
        (∑ x, w x * poly l (cost R x)) - a * ∑ i, ∑ x, F i x := by
      rw [sum_comm (s := univ) (t := univ) (f := F), mul_sum, ← sum_sub_distrib]
      apply sum_congr rfl
      intro x _
      have e : (∑ i, F i x) = w x * cost R x * poly l (cost R x) := by
        unfold F cost
        rw [← sum_mul, ← mul_sum]
      rw [poly, e]
      ring
    have hF : |∑ i, ∑ x, F i x| ≤ (Fintype.card I : ℚ) * B := by
      refine (abs_sum_le_sum_abs _ _).trans ?_
      calc
        _ ≤ ∑ _i : I, B := sum_le_sum (fun i _ => ih _ hs (h.2 i))
        _ = _ := by simp [nsmul_eq_mul]
    rw [eq]
    apply (abs_sub _ _).trans
    have hA : |a * ∑ i, ∑ x, F i x| ≤ (Fintype.card I : ℚ) * B := by
      rw [abs_mul]
      exact (mul_le_of_le_one_left (abs_nonneg _) (ha a (by simp))).trans hF
    calc
      _ ≤ B + (Fintype.card I : ℚ) * B := add_le_add (ih _ hs h.1) hA
      _ = _ := by rw [List.length_cons, pow_succ]; unfold B; ring

theorem zero (l : List ℚ) : poly l 0 = 1 := by
  induction l <;> simp_all [poly]

theorem root (l : List ℚ) (u : ℚ) (p : u ≠ 0) (h : u⁻¹ ∈ l) : poly l u = 0 := by
  induction l with
  | nil => simp at h
  | cons a l ih =>
    rcases List.mem_cons.mp h with rfl | t
    · simp [poly, p]
    · simp [poly, ih t]

theorem twice (l : List ℚ) (u : ℚ) : poly (l ++ l) u = (poly l u)^2 := by
  have aux (s : List ℚ) : poly (s ++ l) u = poly s u * poly l u := by
    induction s with
    | nil => simp [poly]
    | cons a s ih => simp [poly, ih, mul_assoc]
  rw [aux, pow_two]

omit [Fintype X] in
/-- The squared polynomial may have arbitrary nonnegative values
    on the negatives that the check does not reject. -/
theorem tail (N P B T : Finset X) (hb : B ⊆ N)
    (l : List ℚ) (c : X → ℚ) (miss : ∀ x ∈ B, c x = 0)
    (tzero : ∀ x ∈ T, c x = 0)
    (hit : ∀ x ∈ P, x ∉ T → c x ≠ 0 ∧ (c x)⁻¹ ∈ l)
    (e : ℚ) (h : (∑ x ∈ N, poly (l ++ l) (c x)) -
      (∑ x ∈ P, poly (l ++ l) (c x)) ≤ e) :
    (B.card : ℚ) ≤ e + T.card := by
  classical
  let f (x : X) := poly (l ++ l) (c x)
  have hn (x) : 0 ≤ f x := by
    unfold f
    rw [twice]
    exact sq_nonneg _
  have low : (B.card : ℚ) ≤ ∑ x ∈ N, f x := by
    have eq : (∑ x ∈ B, f x) = ∑ _x ∈ B, (1 : ℚ) := by
      exact sum_congr rfl fun x hx => by simp [f, miss x hx, zero]
    have := sum_le_sum_of_subset_of_nonneg hb (fun x _ _ => hn x)
    simpa [eq] using this
  have high : (∑ x ∈ P, f x) ≤ (T.card : ℚ) := by
    have eq : (∑ x ∈ P, f x) = ∑ x ∈ P ∩ T, f x := by
      symm
      apply sum_subset inter_subset_left
      intro x hx hnot
      have hz := hit x hx (fun ht => hnot (mem_inter.mpr ⟨hx, ht⟩))
      exact (twice l (c x)).trans (by rw [root l _ hz.1 hz.2]; norm_num)
    rw [eq]
    have eq' : (∑ x ∈ T, f x) = ∑ _x ∈ T, (1 : ℚ) :=
      sum_congr rfl fun x hx => by simp [f, tzero x hx, zero]
    have res := sum_le_sum_of_subset_of_nonneg (show P ∩ T ⊆ T from inter_subset_right)
      (fun x _ _ => hn x)
    simpa [eq'] using res
  exact low.trans ((sub_le_iff_le_add.mp h).trans (add_le_add_left high _))

#print axioms expansion
#print axioms root
#print axioms twice
#print axioms tail
end MovingCuts
